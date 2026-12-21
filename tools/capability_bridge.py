#!/usr/bin/env python3
"""Generate provider-neutral, staged prompts for the Pelajar Capability Bridge.

Example:
  python tools/capability_bridge.py --stage plan --task-file task.txt --context-file sources.txt --output plan-prompt.txt
  python tools/capability_bridge.py --stage solve --task-file task.txt --context-file sources.txt --plan-file plan.txt --output solve-prompt.txt
  python tools/capability_bridge.py --stage audit --task-file task.txt --context-file sources.txt --plan-file plan.txt --draft-file draft.txt --output audit-prompt.txt
  python tools/capability_bridge.py --stage finalize --task-file task.txt --context-file sources.txt --plan-file plan.txt --draft-file draft.txt --audit-file audit.txt --output final-prompt.txt

This tool prepares prompts only. It does not call an AI provider or claim that a model executed a stage.
"""
from __future__ import annotations

import argparse
import os
import sys
import tempfile
from pathlib import Path

STAGES = ("plan", "solve", "audit", "finalize")


def read_required(path: str, label: str) -> str:
    target = Path(path).expanduser()
    if not target.is_file():
        raise FileNotFoundError(f"{label} file not found: {target}")
    content = target.read_text(encoding="utf-8").strip()
    if not content:
        raise ValueError(f"{label} file is empty: {target}")
    return content


def section(title: str, content: str | None) -> str:
    if content is None:
        return ""
    return f"\n\n## {title}\n\n{content}\n"


def build_stage_prompt(stage: str, task: str, context: str = "", plan: str = "",
                       draft: str = "", audit: str = "") -> str:
    if stage not in STAGES:
        raise ValueError(f"Unknown stage '{stage}'. Choose from: {', '.join(STAGES)}")
    if not task.strip():
        raise ValueError("Task must not be empty")
    if stage in ("solve", "audit", "finalize") and not plan.strip():
        raise ValueError(f"Stage '{stage}' requires a non-empty plan artifact")
    if stage in ("audit", "finalize") and not draft.strip():
        raise ValueError(f"Stage '{stage}' requires a non-empty draft artifact")
    if stage == "finalize" and not audit.strip():
        raise ValueError("Stage 'finalize' requires a non-empty audit artifact")

    header = (
        "You are executing one bounded stage of the Pelajar Legacy-Model Capability Bridge. "
        "Follow this stage only. Do not pretend to have performed other stages. "
        "Do not reveal private chain-of-thought; provide only the requested artifact, "
        "essential working, evidence, and concise rationale. Never invent source access, "
        "tool execution, citations, or certainty."
    )
    prompts = {
        "plan": """STAGE 1 — PLAN
Act as a task architect. Do not write the full solution yet.
Produce a concise, actionable artifact with:
1. Objective and requested deliverable.
2. Numbered inventory of every requirement/subpart.
3. Dependencies and recommended order.
4. Supplied evidence and exact missing inputs.
5. Suitable methods and high-value verification checks.
6. Material risks and uncertainty.
Preserve original numbering and constraints. Do not expose private chain-of-thought.""",
        "solve": """STAGE 2 — SOLVE
Act as the domain solver using the original task, supplied evidence, and plan.
Answer every answerable requirement in original order. Use suitable methods, show essential derivations or evidence, preserve units and source traceability, and label assumptions/inferences. Do not guess missing inputs. Produce a complete draft and a compact list of checks still needed. Do not claim checks you did not perform.""",
        "audit": """STAGE 3 — AUDIT
Act as a skeptical reviewer, not a cheerleader. Review the task, evidence, plan, and draft for omissions, false claims, unsupported facts, invalid reasoning, arithmetic/unit/date errors, edge cases, source/citation mismatch, hidden assumptions, and format violations.
Return only:
- Critical defects (must repair)
- Major defects (should repair)
- Minor issues (only if material)
- Verified elements (state exactly what check supports them)
- Unresolved questions
If no material defect is found, say so and list checks performed. Do not rewrite the full answer or claim exhaustive proof.""",
        "finalize": """STAGE 4 — FINALIZE
Integrate the original task, evidence, plan, draft, and audit.
Repair valid critical and major defects. Reject audit suggestions that contradict evidence or user constraints, briefly explaining why only if needed. Confirm all requirements are covered or explicitly blocked. Preserve material caveats, units, citations, and requested format. Remove unsupported claims and redundancy.
Return the final deliverable only, with a brief limitation note only if necessary. Do not reveal private chain-of-thought or dump the audit."""
    }
    return (
        header + "\n\n" + prompts[stage]
        + section("ORIGINAL USER TASK", task)
        + section("SUPPLIED SOURCE MATERIAL", context)
        + section("PLAN ARTIFACT", plan)
        + section("DRAFT ARTIFACT", draft)
        + section("AUDIT ARTIFACT", audit)
        + "\n\nEnd of stage input. Follow only the requested stage."
    )


def write_output(content: str, output: str) -> None:
    if output == "-":
        sys.stdout.write(content + "\n")
        return
    target = Path(output).expanduser().resolve()
    target.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix=f".{target.name}.", suffix=".tmp", dir=str(target.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as stream:
            stream.write(content + "\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, target)
    except Exception:
        try:
            os.unlink(temporary)
        except FileNotFoundError:
            pass
        raise


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate a staged, provider-neutral Pelajar workflow prompt.")
    parser.add_argument("--stage", required=True, choices=STAGES)
    parser.add_argument("--task-file", required=True, help="UTF-8 file containing the original user task")
    parser.add_argument("--context-file", help="Optional UTF-8 source/context file")
    parser.add_argument("--plan-file", help="Plan artifact from Stage 1")
    parser.add_argument("--draft-file", help="Draft artifact from Stage 2")
    parser.add_argument("--audit-file", help="Audit artifact from Stage 3")
    parser.add_argument("--output", default="-", help="Output file, or - for standard output")
    args = parser.parse_args()
    try:
        task = read_required(args.task_file, "Task")
        context = read_required(args.context_file, "Context") if args.context_file else ""
        plan = read_required(args.plan_file, "Plan") if args.plan_file else ""
        draft = read_required(args.draft_file, "Draft") if args.draft_file else ""
        audit = read_required(args.audit_file, "Audit") if args.audit_file else ""
        prompt = build_stage_prompt(args.stage, task, context, plan, draft, audit)
        write_output(prompt, args.output)
        if args.output != "-":
            print(f"Created stage prompt: {Path(args.output).expanduser().resolve()}")
        return 0
    except (OSError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
