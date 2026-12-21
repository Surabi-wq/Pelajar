#!/usr/bin/env python3
"""Offline, outcome-based workflow strategy selection for Pelajar 4.0.0.

No provider calls, telemetry, network access, or model-weight updates occur.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

SCHEMA_VERSION = "1.0"
WEIGHTS = {
    "correctness": 0.35,
    "completeness": 0.20,
    "evidence_quality": 0.20,
    "constraint_adherence": 0.15,
    "uncertainty_calibration": 0.10,
}
PRIOR_SCORE = 2.5
DEFAULT_MIN_SAMPLES = 3


def _text(value: Any, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must be a non-empty string")
    return value.strip()


def _string_list(value: Any, field: str) -> list[str]:
    if not isinstance(value, list) or any(not isinstance(x, str) or not x.strip() for x in value):
        raise ValueError(f"{field} must be an array of non-empty strings")
    if len(set(value)) != len(value):
        raise ValueError(f"{field} must not contain duplicates")
    return value


def load_json(path: str) -> dict:
    try:
        value = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"Cannot read valid JSON from {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise ValueError(f"{path} must contain a JSON object")
    return value


def validate_task(task: dict) -> dict:
    if not isinstance(task, dict) or task.get("schema_version") != SCHEMA_VERSION:
        raise ValueError("task.schema_version must be '1.0'")
    task_type = _text(task.get("task_type"), "task.task_type")
    risk = task.get("risk", "medium")
    if risk not in {"low", "medium", "high", "critical"}:
        raise ValueError("task.risk must be low, medium, high, or critical")
    _text(task.get("task_id"), "task.task_id")
    required = _string_list(task.get("required_capabilities", []), "task.required_capabilities")
    available = _string_list(task.get("available_capabilities", []), "task.available_capabilities")
    candidates = task.get("strategies")
    if not isinstance(candidates, list) or not candidates:
        raise ValueError("task.strategies must be a non-empty array")
    ids = set()
    normalized = []
    for i, candidate in enumerate(candidates):
        if not isinstance(candidate, dict):
            raise ValueError(f"task.strategies[{i}] must be an object")
        sid = _text(candidate.get("id"), f"task.strategies[{i}].id")
        if sid in ids:
            raise ValueError(f"duplicate strategy id: {sid}")
        ids.add(sid)
        requires = _string_list(candidate.get("requires", []), f"task.strategies[{i}].requires")
        safe_default = candidate.get("safe_default", False)
        if not isinstance(safe_default, bool):
            raise ValueError(f"task.strategies[{i}].safe_default must be boolean")
        normalized.append({"id": sid, "requires": requires, "safe_default": safe_default})
    missing = sorted(set(required) - set(available))
    compatible = [s for s in normalized if set(s["requires"]).issubset(available)]
    return {"task_type": task_type, "task_id": task["task_id"].strip(), "risk": risk,
            "required_capabilities": required, "available_capabilities": available,
            "missing_required_capabilities": missing, "strategies": normalized,
            "compatible": compatible}


def validate_result(result: dict) -> dict:
    if not isinstance(result, dict) or result.get("schema_version") != SCHEMA_VERSION:
        raise ValueError("result.schema_version must be '1.0'")
    task_type = _text(result.get("task_type"), "result.task_type")
    strategy_id = _text(result.get("strategy_id"), "result.strategy_id")
    evaluator = _text(result.get("evaluator"), "result.evaluator")
    status = result.get("status")
    if status not in {"verified", "unverified", "incomplete", "failed"}:
        raise ValueError("result.status must be verified, unverified, incomplete, or failed")
    scores = result.get("scores")
    if not isinstance(scores, dict) or set(scores) != set(WEIGHTS):
        raise ValueError(f"result.scores must contain exactly: {', '.join(WEIGHTS)}")
    clean_scores = {}
    for key in WEIGHTS:
        value = scores[key]
        if isinstance(value, bool) or not isinstance(value, int) or not 0 <= value <= 4:
            raise ValueError(f"result.scores.{key} must be an integer from 0 to 4")
        clean_scores[key] = value
    return {"schema_version": SCHEMA_VERSION, "task_type": task_type,
            "task_id": _text(result.get("task_id"), "result.task_id"),
            "strategy_id": strategy_id, "status": status, "evaluator": evaluator,
            "scores": clean_scores,
            "notes": result.get("notes", "") if isinstance(result.get("notes", ""), str) else ""}


def weighted_score(scores: dict) -> float:
    return sum(scores[key] * weight for key, weight in WEIGHTS.items())


def load_history(path: str) -> list[dict]:
    target = Path(path)
    if not target.exists():
        return []
    try:
        raw = json.loads(target.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"Cannot read history JSON: {exc}") from exc
    if not isinstance(raw, dict) or raw.get("schema_version") != SCHEMA_VERSION or not isinstance(raw.get("records"), list):
        raise ValueError("history must contain schema_version '1.0' and a records array")
    return [validate_result(item) for item in raw["records"]]


def recommend(task: dict, history: list[dict], min_samples: int = DEFAULT_MIN_SAMPLES) -> dict:
    parsed = validate_task(task)
    if isinstance(min_samples, bool) or not isinstance(min_samples, int) or min_samples < 1:
        raise ValueError("min_samples must be a positive integer")
    if parsed["missing_required_capabilities"] or not parsed["compatible"]:
        return {"schema_version": SCHEMA_VERSION, "task_id": parsed["task_id"],
                "status": "blocked", "recommendation": None, "missing_capabilities": sorted(
                    set(parsed["required_capabilities"]) - set(parsed["available_capabilities"])),
                "reason": ("The task requires capabilities absent from the declared host." if parsed["missing_required_capabilities"] else "No candidate strategy satisfies the declared host capabilities."),
                "execution_boundary": "Recommendation only; no strategy was executed and no provider was contacted."}
    risk_multiplier = {"low": 1, "medium": 1, "high": 2, "critical": 3}[parsed["risk"]]
    required_samples = min_samples * risk_multiplier
    estimates = []
    for strategy in parsed["compatible"]:
        records = [r for r in history if r["task_type"] == parsed["task_type"]
                   and r["strategy_id"] == strategy["id"] and r["status"] == "verified"]
        count = len(records)
        observed = sum(weighted_score(r["scores"]) for r in records)
        estimate = (observed + PRIOR_SCORE * required_samples) / (count + required_samples)
        estimates.append({"strategy_id": strategy["id"], "sample_count": count,
                          "observed_mean": round(observed / count, 3) if count else None,
                          "smoothed_score": round(estimate, 3),
                          "eligible": count >= required_samples})
    eligible = [e for e in estimates if e["eligible"]]
    if eligible:
        selected = max(eligible, key=lambda e: (e["smoothed_score"], e["sample_count"], e["strategy_id"]))
        status = "evidence_informed"
        reason = "Selected the compatible strategy with the highest conservative estimate from verified, same-task-type records."
    else:
        defaults = [s for s in parsed["compatible"] if s["safe_default"]]
        fallback = defaults[0] if defaults else parsed["compatible"][0]
        selected = next(e for e in estimates if e["strategy_id"] == fallback["id"])
        status = "cold_start"
        reason = f"Fewer than {required_samples} verified observations exist for every compatible strategy; selected a declared safe default or first compatible fallback."
    return {"schema_version": SCHEMA_VERSION, "task_id": parsed["task_id"],
            "task_type": parsed["task_type"], "status": status,
            "recommendation": selected["strategy_id"], "reason": reason,
            "risk": parsed["risk"], "minimum_samples": required_samples, "estimates": estimates,
            "capability_check": {"available": parsed["available_capabilities"],
                                 "required": parsed["required_capabilities"],
                                 "missing": parsed["missing_required_capabilities"]},
            "execution_boundary": "Recommendation only; no strategy was executed, no host capability was probed, and no AI provider was contacted."}


def report(history: list[dict]) -> dict:
    groups = {}
    for record in history:
        key = (record["task_type"], record["strategy_id"])
        item = groups.setdefault(key, {"verified": [], "excluded": 0})
        if record["status"] == "verified":
            item["verified"].append(weighted_score(record["scores"]))
        else:
            item["excluded"] += 1
    rows = []
    for (task_type, strategy_id), item in sorted(groups.items()):
        values = item["verified"]
        rows.append({"task_type": task_type, "strategy_id": strategy_id,
                     "verified_sample_count": len(values),
                     "mean_score": round(sum(values) / len(values), 3) if values else None,
                     "excluded_record_count": item["excluded"]})
    return {"schema_version": SCHEMA_VERSION, "record_count": len(history),
            "groups": rows, "execution_boundary": "Descriptive report of user-supplied records; no independent audit of evaluator claims occurred."}


def write_json(value: dict, path: str) -> None:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Select Pelajar workflows using explicit capabilities and evaluated outcomes.")
    sub = parser.add_subparsers(dest="command", required=True)
    p_rec = sub.add_parser("recommend")
    p_rec.add_argument("--task-file", required=True)
    p_rec.add_argument("--history-file", required=True)
    p_rec.add_argument("--min-samples", type=int, default=DEFAULT_MIN_SAMPLES)
    p_rec.add_argument("--output", default="-")
    p_add = sub.add_parser("record")
    p_add.add_argument("--result-file", required=True)
    p_add.add_argument("--history-file", required=True)
    p_rep = sub.add_parser("report")
    p_rep.add_argument("--history-file", required=True)
    p_rep.add_argument("--output", default="-")
    args = parser.parse_args()
    try:
        if args.command == "record":
            record = validate_result(load_json(args.result_file))
            history = load_history(args.history_file)
            history.append(record)
            write_json({"schema_version": SCHEMA_VERSION, "records": history}, args.history_file)
            print(f"Recorded one explicit evaluation; total records: {len(history)}")
            return 0
        history = load_history(args.history_file)
        if args.command == "recommend":
            result = recommend(load_json(args.task_file), history, args.min_samples)
        else:
            result = report(history)
        rendered = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
        if args.output == "-":
            sys.stdout.write(rendered)
        else:
            write_json(result, args.output)
            print(f"Created: {Path(args.output).resolve()}")
        return 0
    except (OSError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
