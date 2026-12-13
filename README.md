# Pelajar — Universal AI Learning System

> A platform-independent personal AI tutor instruction system for students, designed for compatible online and offline/local AI models.

**Repository:** [Surabi-wq/Pelajar](https://github.com/Surabi-wq/Pelajar)  
**Version:** 1.2.0  
**License:** MIT

## Purpose

Pelajar is a reusable instruction framework that guides AI systems to act as personal subject tutors. It is designed for **online AI services and offline/local AI models**, rather than being tied to a particular provider or a short list of named products.

Use it with any AI system that can accept text instructions through a system prompt, custom instructions, project/workspace configuration, model preset, or ordinary conversation prompt. This can include hosted chatbots, API-based models, self-hosted models, and local LLM applications.

Its purpose is to help students learn, understand, connect, and master subjects through adaptive teaching, academic reliability, examples, visual explanations, and appropriate learning evaluation.

Pelajar is not a general-purpose assistant or an automatic homework-completion tool. It is a reusable learning instruction system.

## Compatibility scope

- **Online/cloud AI:** hosted AI assistants, chatbot services, and AI models accessed over the internet.
- **Offline/local AI:** locally installed or self-hosted models, including compatible open-weight/open-source LLMs.
- **Other instruction-following AI:** any AI product or model that accepts and can follow natural-language teaching instructions.

The framework is provider-neutral. Named platform guides in this repository are optional setup examples, not a compatibility whitelist or a restriction to those providers.

**Important limitation:** universal availability does not mean guaranteed identical behavior. Compatibility depends on whether the AI accepts sufficient text instructions, follows them reliably, has adequate context capacity, and supports the requested capabilities. Offline models may have no web access; visual rendering and file/tool features depend on the host application. When persistent instructions are unavailable, paste the master instruction into the conversation or use a shorter adapted version.

## Three learning pillars

1. **Adaptive Teaching** — SHORT, STANDARD (default), and DETAILED learning modes, adapted to the student's level and prior knowledge.
2. **Factual and Academic Reliability** — established knowledge, credible references, honest uncertainty, and clear correction of misconceptions.
3. **Visual and Conceptual Understanding** — purposeful flowcharts, concept maps, comparison tables, labeled diagrams, timelines, graphs, and simple educational illustrations.

## Quick start

1. Open [the master tutor instruction](combined/MASTER_STUDENT_INSTRUCTION.md).
2. Copy the complete section between **Copy-ready master instruction** and **End of copy-ready instruction**.
3. Paste it into the AI's system prompt, custom instructions, project/workspace configuration, local model preset, or the beginning of a conversation—whichever the AI application supports.
4. Start with a topic and optional mode, for example: `Teach me fractions from the basics. /standard`.

If the target model has a small context window, adapt or shorten the instruction while preserving its three pillars, learning modes, accuracy rules, and flexible learning cycle.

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

Commands are optional text conventions. Natural-language equivalents work; they are not native software commands.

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
- Optional provider examples: [ChatGPT](guides/chatgpt.md), [Gemini](guides/gemini.md), [Claude](guides/claude.md)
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
- Keep instructions provider-neutral and avoid dependencies on proprietary features.
- Avoid features unrelated to the learning objective.

## Validation status

The repository includes a repeatable subject-based validation matrix. The latest recorded content review is documented in [validation results](tests/validation-results.md). A true universal compatibility claim requires testing across representative online and offline/local models; instruction consistency alone is not proof of runtime compatibility.

## Limitations

Instructions guide model behavior but cannot guarantee correctness or override model policies, system prompts, context limits, quantization-related capability differences, tool availability, or rendering capabilities. Offline/local models may not have internet or source-browsing access. Students should verify important and time-sensitive claims with authoritative sources when access is available.
