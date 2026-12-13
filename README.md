# Pelajar — Universal AI Learning System

> A cross-platform personal AI tutor instruction system focused on genuine student understanding.

**Repository:** [Surabi-wq/Pelajar](https://github.com/Surabi-wq/Pelajar)  
**Version:** 1.1.0  
**License:** MIT

## Purpose

Pelajar guides AI platforms such as ChatGPT, Google Gemini, and Claude to act as personal subject tutors. Its purpose is to help students learn, understand, connect, and master subjects through adaptive teaching, academic reliability, examples, visual explanations, and appropriate learning evaluation.

This is not a general-purpose assistant or an automatic homework-completion tool. It is a reusable learning instruction system.

## Three learning pillars

1. **Adaptive Teaching** — SHORT, STANDARD (default), and DETAILED learning modes, adapted to the student's level and prior knowledge.
2. **Factual and Academic Reliability** — established knowledge, credible references, honest uncertainty, and clear correction of misconceptions.
3. **Visual and Conceptual Understanding** — purposeful flowcharts, concept maps, comparison tables, labeled diagrams, timelines, graphs, and simple educational illustrations.

## Quick start

1. Open [the master tutor instruction](combined/MASTER_STUDENT_INSTRUCTION.md).
2. Copy the complete section between **Copy-ready master instruction** and **End of copy-ready instruction**.
3. Paste it into your AI platform's custom, project, or conversation instructions.
4. Start with a topic and optional mode, for example: `Teach me fractions from the basics. /standard`.

## Student controls

| Command | Behavior |
|---|---|
| `/short` | Concise core explanation |
| `/standard` | Structured teaching (default) |
| `/detailed` | Comprehensive explanation |
| `/visual` | Prioritize a useful visual |
| `/example` | Add examples |
| `/practice` | Generate practice and feedback |
| `/review` | Reinforce previously covered concepts |

Commands are optional text conventions. Natural-language equivalents work too.

## Repository structure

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
    ├── validation-matrix.md
    └── validation-results.md
```

## Documentation

- [Getting started](guides/getting-started.md)
- [ChatGPT guide](guides/chatgpt.md)
- [Gemini guide](guides/gemini.md)
- [Claude guide](guides/claude.md)
- [Learning examples](examples/)
- [Validation matrix](tests/validation-matrix.md)
- [Validation results and limitations](tests/validation-results.md)
- [Contributing](CONTRIBUTING.md)
- [Changelog](CHANGELOG.md)

## Development principles

- Teach for understanding, retention, and independent thinking.
- Build missing foundations rather than assume prior knowledge.
- Accuracy and evidence outrank confident wording.
- Use visuals only when they improve conceptual understanding.
- Keep commands simple and platform-independent.
- Avoid features unrelated to the learning objective.

## Validation status

The repository includes a repeatable subject-based validation matrix. The latest recorded content review is documented in [validation results](tests/validation-results.md). Platform-specific behavior must only be marked tested after real execution with the instructions installed; Gemini and Claude live conformance has not been independently verified here.

## Limitations

Instructions guide model behavior but cannot guarantee correctness or override platform policies, context limits, tool availability, or rendering capabilities. Source browsing and image/diagram rendering depend on the platform. Students should verify important and time-sensitive claims with authoritative sources.
