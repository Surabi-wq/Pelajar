#!/usr/bin/env python3
"""Resolve a task strategy against explicitly declared host capabilities.

This tool is deterministic and offline. It never probes a provider, infers
capabilities from a model name, or executes the requested task.
"""
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path

CAPABILITY_KEYS = {"multi_turn", "browsing", "file_access", "code_execution", "image_input", "audio_input", "structured_output"}
TASK_REQUIREMENTS = CAPABILITY_KEYS
VALID_COMPLEXITY = {"simple", "moderate", "complex"}
VALID_RISK = {"low", "medium", "high"}

def load_json(path: str) -> dict:
    try:
        value = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"Cannot read valid JSON from {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise ValueError(f"{path} must contain a JSON object")
    return value

def validate_config(config: dict) -> tuple[dict, dict]:
    if config.get("schema_version") != "1.0":
        raise ValueError("schema_version must be '1.0'")
    runtime, capabilities = config.get("runtime"), config.get("capabilities")
    if not isinstance(runtime, dict) or not isinstance(capabilities, dict):
        raise ValueError("runtime and capabilities must be JSON objects")
    if not isinstance(runtime.get("name"), str) or not runtime["name"].strip():
        raise ValueError("runtime.name must be a non-empty string")
    unknown = set(capabilities) - CAPABILITY_KEYS - {"modalities", "output_formats", "max_input_chars"}
    if unknown:
        raise ValueError(f"unknown capability keys: {', '.join(sorted(unknown))}")
    for key in CAPABILITY_KEYS:
        if key in capabilities and not isinstance(capabilities[key], bool):
            raise ValueError(f"capabilities.{key} must be boolean")
    for key in ("modalities", "output_formats"):
        value = capabilities.get(key, [])
        if not isinstance(value, list) or any(not isinstance(item, str) or not item.strip() for item in value):
            raise ValueError(f"capabilities.{key} must be an array of non-empty strings")
    limit = capabilities.get("max_input_chars")
    if limit is not None and (isinstance(limit, bool) or not isinstance(limit, int) or limit < 1):
        raise ValueError("capabilities.max_input_chars must be a positive integer")
    return runtime, capabilities

def resolve(config: dict, task: dict) -> dict:
    runtime, caps = validate_config(config)
    complexity, risk = task.get("complexity", "moderate"), task.get("risk", "low")
    if not isinstance(complexity, str) or complexity not in VALID_COMPLEXITY:
        raise ValueError(f"complexity must be one of: {', '.join(sorted(VALID_COMPLEXITY))}")
    if not isinstance(risk, str) or risk not in VALID_RISK:
        raise ValueError(f"risk must be one of: {', '.join(sorted(VALID_RISK))}")
    requirements = task.get("requirements", [])
    if not isinstance(requirements, list) or any(not isinstance(item, str) or item not in TASK_REQUIREMENTS for item in requirements):
        raise ValueError("requirements must be an array of supported capability names")
    requirements = list(dict.fromkeys(requirements))
    missing = [name for name in requirements if caps.get(name) is not True]
    char_count = task.get("input_chars", 0)
    if isinstance(char_count, bool) or not isinstance(char_count, int) or char_count < 0:
        raise ValueError("input_chars must be a non-negative integer")
    limit = caps.get("max_input_chars")
    needs_chunking = limit is not None and char_count > limit
    staged = complexity == "complex" or risk == "high"
    stages = ["PLAN", "SOLVE", "AUDIT", "FINALIZE"] if staged and caps.get("multi_turn") else ["SINGLE_PASS"]
    fallback_text = {
        "browsing": "use supplied sources or stable knowledge and label freshness limits",
        "file_access": "ask for pasted excerpts or an accessible upload",
        "code_execution": "provide code plus static reasoning; do not claim it was run",
        "image_input": "request a textual description or OCR/transcription",
        "audio_input": "request a transcript or textual summary",
        "structured_output": "return a clearly labeled plain-text or Markdown equivalent",
        "multi_turn": "use a compact single-pass checklist; do not claim staged calls occurred",
    }
    fallbacks = [{"capability": name, "action": fallback_text[name]} for name in missing]
    if needs_chunking:
        fallbacks.append({"capability": "context_capacity", "action": f"split input into ordered chunks no larger than {limit} characters; preserve a shared evidence ledger"})
    if staged and not caps.get("multi_turn") and "multi_turn" not in missing:
        fallbacks.append({"capability": "multi_turn", "action": "perform one bounded self-review and disclose that separate turns were unavailable"})
    return {
        "schema_version": "1.0", "runtime": runtime["name"],
        "strategy": "staged" if stages[0] == "PLAN" else "single_pass",
        "stages": stages, "requirements": requirements,
        "unsupported_requirements": missing, "chunking_required": needs_chunking,
        "fallbacks": fallbacks,
        "execution_boundary": "Recommendation only: no model call, capability grant, or provider behavior verification."
    }

def main() -> int:
    parser = argparse.ArgumentParser(description="Resolve task strategy against declared host capabilities.")
    parser.add_argument("--config", required=True, help="JSON runtime capability descriptor")
    parser.add_argument("--task", required=True, help="JSON task descriptor")
    parser.add_argument("--output", default="-", help="JSON output path, or - for stdout")
    args = parser.parse_args()
    try:
        result = resolve(load_json(args.config), load_json(args.task))
        rendered = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
        if args.output == "-":
            sys.stdout.write(rendered)
        else:
            Path(args.output).write_text(rendered, encoding="utf-8")
            print(f"Created: {Path(args.output).resolve()}")
        return 0
    except (OSError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
