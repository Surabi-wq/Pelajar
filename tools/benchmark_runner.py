#!/usr/bin/env python3
"""Run deterministic, provider-neutral checks against saved AI responses.

This is a structural regression harness, not a semantic truth evaluator.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Mapping, Tuple

SUPPORTED_CHECKS = {"contains", "not_contains", "min_length", "max_length", "regex"}


class BenchmarkError(ValueError):
    """Raised for invalid benchmark definitions or response files."""


def load_json(path: str) -> Any:
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except OSError as exc:
        raise BenchmarkError("Cannot read {}: {}".format(path, exc)) from exc
    except json.JSONDecodeError as exc:
        raise BenchmarkError("Invalid JSON in {}: {}".format(path, exc)) from exc


def validate_dataset(dataset: Any) -> List[Dict[str, Any]]:
    if not isinstance(dataset, dict) or not isinstance(dataset.get("cases"), list):
        raise BenchmarkError("Dataset must be an object containing a 'cases' array")
    seen = set()
    cases = dataset["cases"]
    if not cases:
        raise BenchmarkError("Dataset must contain at least one case")
    for index, case in enumerate(cases):
        if not isinstance(case, dict):
            raise BenchmarkError("Case {} must be an object".format(index))
        case_id = case.get("id")
        if not isinstance(case_id, str) or not case_id.strip():
            raise BenchmarkError("Case {} has no valid id".format(index))
        if case_id in seen:
            raise BenchmarkError("Duplicate case id: {}".format(case_id))
        seen.add(case_id)
        weight = case.get("weight", 1)
        if not isinstance(weight, (int, float)) or isinstance(weight, bool) or weight <= 0:
            raise BenchmarkError("Case {} must have a positive numeric weight".format(case_id))
        try:
            finite_weight = math.isfinite(float(weight))
        except (OverflowError, ValueError):
            finite_weight = False
        if not finite_weight:
            raise BenchmarkError("Case {} weight must be finite".format(case_id))
        title = case.get("title", case_id)
        if not isinstance(title, str):
            raise BenchmarkError("Case {} title must be text".format(case_id))
        checks = case.get("checks")
        if not isinstance(checks, list) or not checks:
            raise BenchmarkError("Case {} must contain at least one check".format(case_id))
        for check in checks:
            if not isinstance(check, dict) or check.get("type") not in SUPPORTED_CHECKS:
                raise BenchmarkError("Case {} contains an unsupported check".format(case_id))
            if "value" not in check:
                raise BenchmarkError("Case {} contains a check without value".format(case_id))
            if check["type"] in ("contains", "not_contains", "regex") and not isinstance(check["value"], str):
                raise BenchmarkError("Case {} check value must be text".format(case_id))
            if check["type"] in ("min_length", "max_length") and (
                not isinstance(check["value"], int) or isinstance(check["value"], bool) or check["value"] < 0
            ):
                raise BenchmarkError("Case {} length check must be a non-negative integer".format(case_id))
            if check["type"] == "regex":
                try:
                    re.compile(check["value"], 0 if check.get("case_sensitive", False) else re.IGNORECASE)
                except re.error as exc:
                    raise BenchmarkError("Case {} has invalid regex: {}".format(case_id, exc)) from exc
    return cases


def evaluate_check(response: str, check: Mapping[str, Any]) -> Tuple[bool, str]:
    kind = check["type"]
    value = check["value"]
    case_sensitive = bool(check.get("case_sensitive", False))
    actual = response if case_sensitive else response.casefold()
    expected = value if case_sensitive or not isinstance(value, str) else value.casefold()
    if kind == "contains":
        passed = expected in actual
        detail = "required text present" if passed else "required text missing"
    elif kind == "not_contains":
        passed = expected not in actual
        detail = "prohibited text absent" if passed else "prohibited text found"
    elif kind == "min_length":
        passed = len(response) >= value
        detail = "length {} >= {}".format(len(response), value)
    elif kind == "max_length":
        passed = len(response) <= value
        detail = "length {} <= {}".format(len(response), value)
    else:
        flags = 0 if case_sensitive else re.IGNORECASE
        passed = re.search(value, response, flags) is not None
        detail = "pattern matched" if passed else "pattern did not match"
    return passed, detail


def run_benchmark(cases: List[Dict[str, Any]], responses: Mapping[str, str]) -> Dict[str, Any]:
    known_ids = {case["id"] for case in cases}
    unknown = sorted(set(responses) - known_ids)
    if unknown:
        raise BenchmarkError("Responses contain unknown case ids: {}".format(", ".join(unknown)))
    results = []
    weighted_score = 0.0
    total_weight = 0.0
    passed_cases = 0
    for case in cases:
        present = case["id"] in responses
        response = responses.get(case["id"], "")
        checks = []
        passed = 0
        for check in case["checks"]:
            if present:
                ok, detail = evaluate_check(response, check)
            else:
                ok, detail = False, "response missing"
            checks.append({"type": check["type"], "value": check["value"], "passed": ok, "detail": detail})
            passed += int(ok)
        score = passed / len(checks) * 100.0
        weight = float(case.get("weight", 1))
        weighted_score += score * weight
        total_weight += weight
        if passed == len(checks) and case["id"] in responses:
            passed_cases += 1
        results.append({
            "id": case["id"],
            "title": case.get("title", case["id"]),
            "present": case["id"] in responses,
            "score": round(score, 2),
            "weight": weight,
            "passed_checks": passed,
            "total_checks": len(checks),
            "checks": checks,
        })
    return {
        "benchmark": "Pelajar deterministic response benchmark",
        "dataset_version": "unspecified",
        "score": round(weighted_score / total_weight, 2) if total_weight else 0.0,
        "passed_cases": passed_cases,
        "total_cases": len(cases),
        "results": results,
        "limitations": [
            "Checks measure only declared structural signals, not factual truth or semantic quality.",
            "A passing score is not proof of correctness, safety, or cross-model equivalence.",
            "Use expert review and task-specific evidence checks for consequential evaluation.",
        ],
    }


def markdown_report(report: Mapping[str, Any], threshold: float) -> str:
    lines = [
        "# Pelajar Benchmark Report",
        "",
        "- **Score:** {:.2f}%".format(report["score"]),
        "- **Threshold:** {:.2f}%".format(threshold),
        "- **Fully passed cases:** {}/{}".format(report["passed_cases"], report["total_cases"]),
        "",
        "| Case | Score | Checks | Status |",
        "|---|---:|---:|---|",
    ]
    for result in report["results"]:
        status = "PASS" if result["present"] and result["passed_checks"] == result["total_checks"] else "REVIEW"
        lines.append("| {} | {:.2f}% | {}/{} | {} |".format(
            result["title"].replace("|", "\\|"), result["score"],
            result["passed_checks"], result["total_checks"], status
        ))
    lines.extend(["", "## Limitations"])
    lines.extend("- " + item for item in report["limitations"])
    lines.append("")
    return "\n".join(lines)


def main(argv: List[str] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", required=True, help="Benchmark dataset JSON")
    parser.add_argument("--responses", required=True, help="JSON object mapping case ids to response strings")
    parser.add_argument("--json-output", help="Optional JSON report path")
    parser.add_argument("--markdown-output", help="Optional Markdown report path")
    parser.add_argument("--threshold", type=float, default=80.0, help="Minimum weighted score (0-100)")
    args = parser.parse_args(argv)
    if not 0 <= args.threshold <= 100:
        parser.error("--threshold must be between 0 and 100")
    try:
        cases = validate_dataset(load_json(args.dataset))
        responses = load_json(args.responses)
        if not isinstance(responses, dict) or any(not isinstance(k, str) or not isinstance(v, str) for k, v in responses.items()):
            raise BenchmarkError("Responses must be a JSON object mapping string ids to string responses")
        report = run_benchmark(cases, responses)
        report["dataset_version"] = load_json(args.dataset).get("version", "unspecified")
        report["threshold"] = args.threshold
        report["passed"] = report["score"] >= args.threshold
        serialized = json.dumps(report, indent=2, ensure_ascii=False) + "\n"
        markdown = markdown_report(report, args.threshold)
        if args.json_output:
            target = Path(args.json_output)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(serialized, encoding="utf-8")
        if args.markdown_output:
            target = Path(args.markdown_output)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(markdown, encoding="utf-8")
        if not args.json_output and not args.markdown_output:
            sys.stdout.write(markdown)
        return 0 if report["passed"] else 1
    except (BenchmarkError, OSError) as exc:
        print("Benchmark error: {}".format(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
