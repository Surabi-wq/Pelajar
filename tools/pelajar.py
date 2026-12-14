#!/usr/bin/env python3
"""Build portable Pelajar system prompts for hosted and local AI runtimes.

Uses only the Python standard library. Run from any working directory:
  python /path/to/Pelajar/tools/pelajar.py profiles
  python /path/to/Pelajar/tools/pelajar.py export --profile tutor --output pelajar.txt
  python /path/to/Pelajar/tools/pelajar.py ollama-modelfile --base-model llama3.2 --output Modelfile
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MASTER = ROOT / "instructions" / "master-learning-instruction.md"
ENTRYPOINTS = [ROOT / "AI-UNIVERSAL-PROMPT.md", ROOT / "AI-START-HERE.md", ROOT / "AI-MODULES.json", ROOT / "AI-INSTRUCTIONS.md", ROOT / "llms.txt"]
MODULES = {
    "notes": "study-notes.md",
    "tutor": "ai-tutor.md",
    "personalized-tutor": "personalized-tutor-profile.md",
    "flashcards": "flashcards.md",
    "quiz": "interactive-quizzes.md",
    "mindmap": "mind-maps.md",
    "exam": "exam-preparation.md",
    "visual": "visual-learning.md",
    "adaptive": "adaptive-learning.md",
    "accuracy": "factual-accuracy.md",
    "response-calibration": "response-calibration.md",
    "universal-compatibility": "universal-compatibility.md",
    "homework": "homework-mode.md",
    "methods": "learning-methods-engine.md",
}
PROFILES = {
    "core": ["response-calibration", "universal-compatibility"],
    "tutor": ["response-calibration", "universal-compatibility", "notes", "tutor", "personalized-tutor", "methods", "visual", "adaptive", "accuracy"],
    "practice": ["response-calibration", "universal-compatibility", "flashcards", "quiz", "methods", "adaptive", "accuracy"],
    "exam": ["response-calibration", "universal-compatibility", "notes", "tutor", "quiz", "exam", "methods", "visual", "accuracy"],
    "homework": ["response-calibration", "universal-compatibility", "homework", "methods", "accuracy", "adaptive", "visual"],
    "methods": ["response-calibration", "universal-compatibility", "methods", "adaptive", "accuracy"],
    "personalized-tutor": ["response-calibration", "universal-compatibility", "tutor", "personalized-tutor", "methods", "visual", "adaptive", "accuracy"],
    "complete": list(MODULES),
}


def read_prompt(profile: str, selected: list[str] | None = None) -> str:
    if not MASTER.is_file():
        raise FileNotFoundError(f"Master instruction not found: {MASTER}")
    sections = [MASTER.read_text(encoding="utf-8").strip()]
    calibration_path = ROOT / "instructions" / "response-calibration.md"
    if not calibration_path.is_file():
        raise FileNotFoundError(f"Mandatory response calibration module not found: {calibration_path}")
    sections.append("\n\n---\n\n# Mandatory module: Response Calibration\n\n" + calibration_path.read_text(encoding="utf-8").strip())
    compatibility_path = ROOT / "instructions" / "universal-compatibility.md"
    if not compatibility_path.is_file():
        raise FileNotFoundError(f"Mandatory universal compatibility module not found: {compatibility_path}")
    sections.append("\n\n---\n\n# Mandatory module: Universal AI Compatibility\n\n" + compatibility_path.read_text(encoding="utf-8").strip())
    names = PROFILES[profile] if selected is None else selected
    for name in names:
        if name in ("response-calibration", "universal-compatibility"):
            continue
        if name not in MODULES:
            raise ValueError(f"Unknown module '{name}'. Choose from: {', '.join(MODULES)}")
        path = ROOT / "instructions" / MODULES[name]
        if not path.is_file():
            raise FileNotFoundError(f"Module file missing: {path}")
        sections.append(f"\n\n---\n\n# Optional module: {name.title()}\n\n" + path.read_text(encoding="utf-8").strip())
    return "\n\n".join(sections) + "\n"


def write_output(text: str, output: str) -> None:
    if output == "-":
        sys.stdout.write(text)
        return
    target = Path(output).expanduser().resolve()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    print(f"Created: {target}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Package Pelajar instructions for an AI system prompt.")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("profiles", help="List ready-to-use prompt profiles")

    check = sub.add_parser("check", help="Check that the master and all module files exist")
    check.add_argument("--strict", action="store_true", help="Return failure if any optional module is missing")

    export = sub.add_parser("export", help="Export a portable system prompt")
    export.add_argument("--profile", choices=PROFILES, default="core")
    export.add_argument("--modules", help="Comma-separated module names; overrides --profile")
    export.add_argument("--output", default="-", help="Output path, or - for standard output")

    ollama = sub.add_parser("ollama-modelfile", help="Create an Ollama Modelfile from a selected prompt profile")
    ollama.add_argument("--base-model", required=True, help="An already available Ollama model tag, e.g. llama3.2")
    ollama.add_argument("--profile", choices=PROFILES, default="complete")
    ollama.add_argument("--modules", help="Comma-separated module names; overrides --profile")
    ollama.add_argument("--output", default="Modelfile")

    args = parser.parse_args()
    try:
        if args.command == "profiles":
            for name, modules in PROFILES.items():
                print(f"{name}: {', '.join(modules) if modules else 'master instruction only'}")
            return 0
        if args.command == "check":
            missing = []
            for path in [*ENTRYPOINTS, MASTER, *(ROOT / "instructions" / f for f in MODULES.values())]:
                status = "OK" if path.is_file() else "MISSING"
                print(f"{status}: {path.relative_to(ROOT)}")
                if not path.is_file():
                    missing.append(path)
            return 1 if missing and args.strict else 0
        selected = None
        if getattr(args, "modules", None):
            selected = [part.strip() for part in args.modules.split(",") if part.strip()]
        prompt = read_prompt(args.profile, selected)
        if args.command == "export":
            write_output(prompt, args.output)
            return 0
        safe_model = args.base_model.replace('"', "").replace("\\", "").strip()
        if not safe_model or any(ch in safe_model for ch in "\n\r"):
            raise ValueError("Invalid base model name")
        modelfile = f'FROM {safe_model}\n\nSYSTEM """\n{prompt.rstrip()}\n"""\n'
        write_output(modelfile, args.output)
        return 0
    except (OSError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
