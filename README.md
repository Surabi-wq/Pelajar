# Pelajar — Universal AI Student Learning

> A modular, platform-independent instruction system for clearer explanations, evidence-aware answers, and useful educational visuals.

**Repository:** [Surabi-wq/Pelajar](https://github.com/Surabi-wq/Pelajar)  
**Project name:** Universal AI Student Learning (UASL)  
**Version:** 1.0.0  
**License:** MIT

## Project goal

UASL helps students configure AI assistants as adaptive learning tutors. It is designed for ChatGPT, Google Gemini, Claude, and other platforms that accept text instructions.

## Three core systems

1. **Adaptive Explanation System** — SHORT, STRUCTURED (default), and DETAILED levels.
2. **Fact-Based Accuracy System** — evidence hierarchy, uncertainty disclosure, citation integrity, and correction of misconceptions.
3. **Student-Friendly Visual Learning System** — appropriate flowcharts, concept maps, tables, diagrams, timelines, and graphs.

## Quick start

1. Open [the master instruction](combined/MASTER_STUDENT_INSTRUCTION.md).
2. Copy the section titled **Copy-ready master instruction**.
3. Paste it into your AI assistant's custom instructions, project instructions, or the beginning of a learning chat.
4. Choose SHORT, STRUCTURED, or DETAILED in your request.

For modular use, copy any one file from [instructions/](instructions/) independently.

## Documentation

- [Getting started](guides/getting-started.md)
- [ChatGPT guide](guides/chatgpt.md)
- [Google Gemini guide](guides/gemini.md)
- [Claude guide](guides/claude.md)
- [Examples](examples/)
- [Contributing](CONTRIBUTING.md)
- [Changelog](CHANGELOG.md)

## Repository layout

```text
Pelajar/
├── README.md
├── LICENSE
├── CHANGELOG.md
├── CONTRIBUTING.md
├── instructions/
│   ├── adaptive-explanation.md
│   ├── fact-based-accuracy.md
│   └── visual-learning.md
├── combined/
│   └── MASTER_STUDENT_INSTRUCTION.md
├── guides/
│   ├── getting-started.md
│   ├── chatgpt.md
│   ├── gemini.md
│   └── claude.md
├── examples/
│   ├── short-explanation.md
│   ├── structured-explanation.md
│   └── detailed-explanation.md
└── tests/
    └── validation-matrix.md
```

## Design principles

- Accuracy before brevity or rhetorical confidence.
- Distinguish facts, interpretations, assumptions, and uncertainty.
- Use visuals only when they improve comprehension.
- Keep instructions platform-independent where possible.
- Separate copy-ready instructions from explanatory documentation.

## Validation

See [validation matrix](tests/validation-matrix.md) and [validation results](tests/validation-results.md). The documented review is an in-session content and scenario simulation, not an independent runtime benchmark across all three platforms.

## Development status

- [x] Stage 1 — Core instruction modules and integrated master instruction.
- [x] Stage 2 — Platform guides, examples, contribution guide, changelog, and license.
- [x] Stage 3 — Scenario-based content review, consistency checks, and validation report. Independent live tests on Gemini and Claude remain open.

## Limitations

Behavior depends on each AI platform's instruction capacity, model behavior, browsing access, and rendering features. These files guide an AI; they cannot guarantee factual correctness or force a platform to render Mermaid, images, charts, or interactive content. Students should verify high-stakes and time-sensitive information with authoritative sources.
