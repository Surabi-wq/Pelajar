#!/usr/bin/env python3
"""Prepare portable multi-model task packets and reconcile declared responses.

Offline and deterministic: no provider calls, model selection, browsing, or
source verification are performed by this utility.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

SCHEMA_VERSION = "1.0"
ROLES = {
    "solver_a": (
        "Solve the task independently. Do not assume another model has answered. "
        "Show concise methods, assumptions, and evidence references."
    ),
    "solver_b": (
        "Produce an independent solution from the original task only. Do not seek "
        "agreement with another answer. Use a different valid method where practical."
    ),
    "verifier": (
        "Check supplied work or independently derive the result. Test calculations, "
        "logic, evidence, units, edge cases, and hidden assumptions. Report defects."
    ),
    "critic": (
        "Adopt a skeptical review role. Search for counterexamples, alternative "
        "interpretations, unsupported claims, missing cases, and failure modes."
    ),
    "synthesizer": (
        "Synthesize only after reviewing all collected responses. Separate agreement "
        "from verified evidence, preserve unresolved disagreements, and do not decide "
        "by majority vote alone."
    ),
}

VALID_STANCES = {"support", "refute"}
VALID_EVIDENCE_TYPES = {"primary", "secondary", "derivation", "unsupported"}


def _nonempty(value: Any, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must be a non-empty string")
    return value.strip()


def validate_task(task: dict) -> tuple[str, str]:
    if not isinstance(task, dict) or task.get("schema_version") != SCHEMA_VERSION:
        raise ValueError("task.schema_version must be '1.0'")
    task_id = _nonempty(task.get("task_id"), "task.task_id")
    task_text = _nonempty(task.get("task"), "task.task")
    return task_id, task_text


def prepare(task: dict) -> dict:
    task_id, task_text = validate_task(task)
    requested_roles = task.get("roles", list(ROLES))
    if not isinstance(requested_roles, list) or not requested_roles or any(not isinstance(role, str) or role not in ROLES for role in requested_roles):
        raise ValueError("task.roles must be a non-empty array of supported role names")
    if len(set(requested_roles)) != len(requested_roles):
        raise ValueError("task.roles must not contain duplicates")
    assignments = []
    for role in requested_roles:
        instruction = ROLES[role]
        assignments.append({
            "task_id": task_id,
            "role": role,
            "task": task_text,
            "instructions": instruction,
            "handoff_rule": (
                "Return a concise summary and structured claims. Each claim must have "
                "a stable claim_id, exact claim text, stance (support/refute), and "
                "evidence entries. Evidence entries require evidence_id, source_id, "
                "source_type (primary/secondary/derivation/unsupported), and description. "
                "Do not invent citations or imply a source was checked when it was not."
            ),
            "independence_boundary": (
                "solver_a and solver_b must receive only the original task before "
                "submitting their independent responses. Do not share their drafts "
                "with one another before both are complete. The verifier, critic, and "
                "synthesizer may receive earlier responses only in later workflow steps."
            ),
            "execution_boundary": (
                "This is a prompt packet only. A host or human must actually assign "
                "it to an AI participant; packet generation does not call any model."
            ),
        })
    return {"schema_version": SCHEMA_VERSION, "task_id": task_id, "assignments": assignments}


def _validate_evidence(item: Any, where: str) -> dict:
    if not isinstance(item, dict):
        raise ValueError(f"{where} must be an object")
    evidence_id = _nonempty(item.get("evidence_id"), f"{where}.evidence_id")
    source_id = _nonempty(item.get("source_id"), f"{where}.source_id")
    source_type = item.get("source_type")
    if not isinstance(source_type, str) or source_type not in VALID_EVIDENCE_TYPES:
        raise ValueError(f"{where}.source_type must be one of {sorted(VALID_EVIDENCE_TYPES)}")
    description = _nonempty(item.get("description"), f"{where}.description")
    return {"evidence_id": evidence_id, "source_id": source_id,
            "source_type": source_type, "description": description}


def reconcile(bundle: dict) -> dict:
    if not isinstance(bundle, dict) or bundle.get("schema_version") != SCHEMA_VERSION:
        raise ValueError("responses.schema_version must be '1.0'")
    task_id = _nonempty(bundle.get("task_id"), "responses.task_id")
    responses = bundle.get("responses")
    if not isinstance(responses, list) or not responses:
        raise ValueError("responses.responses must be a non-empty array")

    response_ids: set[str] = set()
    evidence_ids: set[str] = set()
    claims: dict[str, dict] = {}
    contributors: set[str] = set()

    for ri, response in enumerate(responses):
        where = f"responses[{ri}]"
        if not isinstance(response, dict):
            raise ValueError(f"{where} must be an object")
        response_id = _nonempty(response.get("response_id"), f"{where}.response_id")
        contributor_id = _nonempty(response.get("contributor_id"), f"{where}.contributor_id")
        _nonempty(response.get("role"), f"{where}.role")
        if response_id in response_ids:
            raise ValueError(f"duplicate response_id: {response_id}")
        response_ids.add(response_id)
        contributors.add(contributor_id)
        claim_items = response.get("claims", [])
        if not isinstance(claim_items, list):
            raise ValueError(f"{where}.claims must be an array")

        for ci, claim in enumerate(claim_items):
            cwhere = f"{where}.claims[{ci}]"
            if not isinstance(claim, dict):
                raise ValueError(f"{cwhere} must be an object")
            claim_id = _nonempty(claim.get("claim_id"), f"{cwhere}.claim_id")
            claim_text = _nonempty(claim.get("text"), f"{cwhere}.text")
            stance = claim.get("stance")
            if not isinstance(stance, str) or stance not in VALID_STANCES:
                raise ValueError(f"{cwhere}.stance must be support or refute")
            evidence = claim.get("evidence", [])
            if not isinstance(evidence, list):
                raise ValueError(f"{cwhere}.evidence must be an array")
            checked_evidence = []
            for ei, item in enumerate(evidence):
                ev = _validate_evidence(item, f"{cwhere}.evidence[{ei}]")
                if ev["evidence_id"] in evidence_ids:
                    raise ValueError(f"duplicate evidence_id: {ev['evidence_id']}")
                evidence_ids.add(ev["evidence_id"])
                checked_evidence.append(ev)
            entry = claims.setdefault(claim_id, {
                "texts": set(), "supporters": set(), "refuters": set(),
                "sources_support": {}, "sources_refute": {}, "contributors": set(),
            })
            entry["texts"].add(re.sub(r"\s+", " ", claim_text).strip())
            entry["contributors"].add(contributor_id)
            target = entry["supporters"] if stance == "support" else entry["refuters"]
            target.add(contributor_id)
            source_map = entry["sources_support"] if stance == "support" else entry["sources_refute"]
            for ev in checked_evidence:
                source_map.setdefault(ev["source_id"], set()).add(ev["source_type"])

    results = []
    for claim_id, item in sorted(claims.items()):
        supporters = sorted(item["supporters"])
        refuters = sorted(item["refuters"])
        support_sources = sorted(item["sources_support"])
        refute_sources = sorted(item["sources_refute"])
        if len(item["texts"]) > 1 or (supporters and refuters):
            status = "contested"
        elif supporters:
            status = "evidence_corroborated" if len(support_sources) >= 2 else (
                "provisionally_supported" if support_sources else "agreement_unverified"
            )
        elif refuters:
            status = "evidence_challenged" if len(refute_sources) >= 2 else (
                "provisionally_challenged" if refute_sources else "challenge_unverified"
            )
        else:
            status = "unresolved"
        results.append({
            "claim_id": claim_id,
            "claim_text_variants": sorted(item["texts"]),
            "status": status,
            "supporting_contributors": supporters,
            "refuting_contributors": refuters,
            "supporting_source_ids": support_sources,
            "refuting_source_ids": refute_sources,
            "distinct_contributor_count": len(item["contributors"]),
            "text_collision": len(item["texts"]) > 1,
            "evidence_limit": (
                "Source identifiers and evidence types are contributor-declared metadata; "
                "this offline tool does not open, authenticate, or verify sources. "
                "Evidence_corroborated means multiple distinct declared source IDs support "
                "the claim, not that the claim is proven true."
            ),
        })
    return {
        "schema_version": SCHEMA_VERSION,
        "task_id": task_id,
        "response_count": len(responses),
        "distinct_contributor_count": len(contributors),
        "claims": results,
        "synthesis_guidance": [
            "Do not select a conclusion by majority vote alone.",
            "Resolve contested claims by inspecting original sources or reproducible derivations.",
            "Treat contributor-declared source IDs and independence as unverified until checked.",
            "Preserve uncertainty and unresolved disagreements in the final answer.",
        ],
        "execution_boundary": (
            "Deterministic reconciliation of supplied metadata only; no model calls, "
            "source retrieval, source authentication, or truth verification occurred."
        ),
    }


def load_json(path: str) -> dict:
    try:
        value = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"Cannot read valid JSON from {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise ValueError(f"{path} must contain a JSON object")
    return value


def write_json(value: dict, path: str) -> None:
    rendered = json.dumps(value, ensure_ascii=False, indent=2) + "\n"
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(rendered, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Prepare and reconcile multi-model collaboration artifacts.")
    sub = parser.add_subparsers(dest="command", required=True)
    p_prepare = sub.add_parser("prepare", help="Generate role-specific prompt packets.")
    p_prepare.add_argument("--task-file", required=True)
    p_prepare.add_argument("--output", required=True, help="Assignments JSON output.")
    p_reconcile = sub.add_parser("reconcile", help="Reconcile declared model responses.")
    p_reconcile.add_argument("--responses-file", required=True)
    p_reconcile.add_argument("--output", default="-", help="JSON output path or - for stdout.")
    args = parser.parse_args()
    try:
        if args.command == "prepare":
            write_json(prepare(load_json(args.task_file)), args.output)
            print(f"Created: {Path(args.output).resolve()}")
        else:
            result = reconcile(load_json(args.responses_file))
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
