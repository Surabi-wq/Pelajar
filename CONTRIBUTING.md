# Contributing

Contributions should improve educational value, factual reliability, accessibility, or cross-platform usability without adding unnecessary complexity.

## Before proposing a change

1. Read the canonical master instruction at `instructions/master-learning-instruction.md`.
2. Read only the relevant module(s) in `instructions/`, plus the applicable guidance.
3. Check for duplicated rules or conflicts with the master instruction.
4. Prefer provider-neutral Markdown and plain text.
5. Update examples, validation scenarios, and CHANGELOG.md when behavior changes.
6. Do not remove, weaken, or silently reinterpret existing requirements. Explain any proposed deprecation and preserve compatibility where practical.

## Content standards

- Use clear, respectful, student-centered language.
- Preserve source meaning and distinguish source content from added explanation.
- Do not add unsupported claims, invented references, or false claims of file/tool access.
- State capability requirements for file parsing, visual rendering, persistence, and interactive behavior.
- Keep SHORT, STANDARD, and DETAILED terminology consistent.
- Ensure quiz questions have defensible answers and flashcards test one learning objective.
- Never claim generated questions are guaranteed to appear in an actual examination.
- Do not claim long-term progress tracking without persistent storage.

## Validation

For meaningful changes, add scenarios across subjects and relevant environments. Record:
- model/provider and version, if known;
- online or offline/local environment and host application;
- prompt and expected behavior;
- observed output and rubric score;
- defects, limitations, and retest outcome.

Do not claim cross-platform validation unless those environments were actually tested.

## Pull requests

All contributions must be proposed through a pull request. Do not push directly to `main`.
Describe the educational problem, implementation, affected files, compatibility impact, and validation performed. Keep changes focused and update the changelog.

Changes to canonical instructions, module manifests, packaging tools, tests, CI workflows, and release metadata should receive explicit review from the repository owner before merge. A CODEOWNERS file is provided for this purpose; GitHub branch protection must separately be enabled to make its approval requirement enforceable.

## Maintainer authority

Only repository owners and explicitly trusted maintainers should receive write or administrative access. Public visibility is intentional: reading and forking are welcome, but they do not grant permission to modify the upstream repository.
