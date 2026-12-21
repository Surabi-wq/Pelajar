# Pelajar — Universal AI Study & Learning System

> A modular, provider-neutral learning instruction framework for compatible online, API-based, self-hosted, and offline/local AI systems.

**Version:** 4.0.0  
**Repository:** [Surabi-wq/Pelajar](https://github.com/Surabi-wq/Pelajar)  
**License:** MIT

## Machine-readable AI discovery and interoperability

Pelajar publishes several complementary entry points so AI assistants, coding agents, search/indexing systems, and software catalogues can identify and retrieve the project:

- [`AGENTS.md`](AGENTS.md) — canonical repository-wide agent entry point.
- [`llms.txt`](llms.txt) — compact LLM-oriented project and module index.
- [`llms-full.txt`](llms-full.txt) — full-text mirror of the consolidated instructions.
- [`ai-discovery.json`](ai-discovery.json) — structured discovery metadata, adapter inventory, and raw URLs.
- [`AI-MODULES.json`](AI-MODULES.json) — authoritative registry of 28 canonical instruction modules.
- [`codemeta.json`](codemeta.json) and [`CITATION.cff`](CITATION.cff) — software catalogue and citation metadata.
- [Cross-platform interoperability guide](guides/ai-discovery-and-interoperability.md) — setup, retrieval, and verification instructions.

The repository also includes native instruction adapters for AGENTS-compatible agents, Claude Code, Gemini CLI, GitHub Copilot, Cursor, and Windsurf. These adapters point to the same canonical instructions rather than maintaining divergent copies.

For AI systems with URL access, begin with the repository URL or raw [AGENTS.md](https://raw.githubusercontent.com/Surabi-wq/Pelajar/main/AGENTS.md). For one-field systems, import [AI-UNIVERSAL-PROMPT.md](AI-UNIVERSAL-PROMPT.md). For systems unable to retrieve multiple files, use [AI-INSTRUCTIONS.md](AI-INSTRUCTIONS.md) or [llms-full.txt](llms-full.txt).

This improves machine readability and retrieval paths; it cannot force third-party providers to crawl or index the repository, nor guarantee that every model can access or follow it.

## AI-agent discovery and one-link access

**For coding agents, start with [AGENTS.md](AGENTS.md).** It is the repository-wide agent entry point and explains how to discover, retrieve, and apply Pelajar's canonical instructions. Claude Code, Gemini, and GitHub Copilot also have native adapter files in the repository.

If you are giving an AI only one URL, send the repository URL:

`https://github.com/Surabi-wq/Pelajar`

Ask the AI to read `AGENTS.md`, then follow its loading protocol. If it cannot read repository files, send this direct raw entry point instead:

`https://raw.githubusercontent.com/Surabi-wq/Pelajar/main/AGENTS.md`

The raw quick-start, module manifest, and complete bundle remain available below. This improves discovery for agents that support GitHub or URL retrieval; it cannot enable browsing in a host that has no external access.

## Capability-Adaptive Intelligence Across AI Models (3.6.0)

Pelajar 3.6.0 strengthens the existing cross-model quality standard. Every compatible model follows the same observable contract for request understanding, completeness, evidence, verification, and honest uncertainty, while adapting execution to the context, reasoning demands, source access, modalities, tools, and output capabilities actually available in its current host.

For constrained models, the standard adds practical safeguards for task decomposition, long-context section processing, preservation of exact figures and constraints, partial completion without silent omissions, task-specific verification, and bounded self-review. It does **not** claim that prompts can add compute, training data, context capacity, tools, or make older models technically equivalent to premium models.

Canonical standard: [instructions/cross-model-answer-quality.md](instructions/cross-model-answer-quality.md).  
Evaluation matrix: [tests/cross-model-capability-validation.md](tests/cross-model-capability-validation.md). Automated CI checks repository packaging; real behavioral gains require controlled tests on the target AI providers.

## Adaptive AI Intelligence Ecosystem (4.0.0)

Pelajar 4.0.0 adds outcome-based workflow strategy selection. It filters strategies against explicitly declared host capabilities, learns only from user-recorded verified evaluations, applies risk-adjusted sample thresholds and a conservative prior, and reports why a strategy was recommended. The offline utility `tools/adaptive_intelligence.py` supports `recommend`, `record`, and `report`; it does not call providers, collect telemetry, or modify model weights.

Canonical standard: [instructions/adaptive-ai-intelligence-ecosystem.md](instructions/adaptive-ai-intelligence-ecosystem.md). Validation matrix: [tests/adaptive-intelligence-validation.md](tests/adaptive-intelligence-validation.md).

## Cross-Model Cooperative Intelligence (3.9.0)

Pelajar 3.9.0 adds a provider-neutral collaboration protocol for hosts that can genuinely invoke multiple AI participants. It defines blind independent solvers, specialist verification and criticism, structured handoffs, claim-level conflict detection, and evidence-aware synthesis. The standard-library utility `tools/cooperative_intelligence.py` prepares portable role packets and reconciles declared response metadata offline; it does not invoke models, authenticate sources, or prove claims.

Canonical module: [instructions/cross-model-cooperative-intelligence.md](instructions/cross-model-cooperative-intelligence.md). Validation matrix: [tests/cooperative-intelligence-validation.md](tests/cooperative-intelligence-validation.md).

## AI Compatibility Runtime (3.8.0)

Pelajar 3.8.0 adds explicit capability negotiation. It distinguishes model capability from host capability, refuses to infer browsing, files, code execution, modalities, context limits, or multi-turn support from model/provider labels, and selects realistic workflows with honest fallbacks. The offline standard-library resolver at `tools/compatibility_runtime.py` validates runtime/task JSON and emits a machine-readable strategy recommendation. It does not probe providers, execute tasks, or upgrade model capabilities.

Canonical module: [instructions/ai-compatibility-runtime.md](instructions/ai-compatibility-runtime.md). Validation matrix: [tests/compatibility-runtime-validation.md](tests/compatibility-runtime-validation.md).

## Legacy-Model Capability Bridge (3.7.0)

Pelajar 3.7.0 adds a practical multi-stage workflow for constrained or older models. Complex tasks can be separated into PLAN, SOLVE, AUDIT, and FINALIZE calls, with explicit handoff artifacts that preserve the original request, source evidence, numbered requirements, and unresolved items. The same model can perform the stages in separate turns; a second model can provide an independent audit only when actually available and authorized.

The standard-library prompt generator `tools/capability_bridge.py` creates stage-specific prompts locally without requiring a provider SDK or API key. It does not call an AI model; users copy each generated prompt into a compatible AI and save its output for the next stage. See [the bridge protocol](instructions/legacy-model-capability-bridge.md) and [the CLI examples](#capability-bridge-cli).

This approach creates additional structured inference opportunities and may improve observable accuracy, coverage, and error detection. It does not add model weights, training, compute, context capacity, or guarantee premium-tier equivalence. Actual behavioral improvement must be measured using controlled tests.

### Capability Bridge CLI

```bash
# Stage 1: plan
python tools/capability_bridge.py --stage plan --task-file task.txt --context-file sources.txt --output plan-prompt.txt

# Stage 2: solve (save the model's Stage 1 output as plan.txt)
python tools/capability_bridge.py --stage solve --task-file task.txt --context-file sources.txt --plan-file plan.txt --output solve-prompt.txt

# Stage 3: audit (save Stage 2 output as draft.txt)
python tools/capability_bridge.py --stage audit --task-file task.txt --context-file sources.txt --plan-file plan.txt --draft-file draft.txt --output audit-prompt.txt

# Stage 4: finalize (save Stage 3 output as audit.txt)
python tools/capability_bridge.py --stage finalize --task-file task.txt --context-file sources.txt --plan-file plan.txt --draft-file draft.txt --audit-file audit.txt --output final-prompt.txt
```

The script prepares prompts only. It never claims that a model call, review, or verification has occurred.

## Response Intelligence & Academic Reasoning (3.1.0)

The new mandatory response-intelligence layer improves the substance of AI answers rather than only changing their presentation. It adds:

- Question decomposition into central claims, subquestions, assumptions, and evidence requirements.
- More rigorous theoretical explanations that connect foundations, principles, mechanisms, derivations, applications, and boundary conditions.
- Evidence calibration that distinguishes verified facts, strong general knowledge, inference, estimates, disputed findings, and unknowns.
- Reasoning checks for premises, logical validity, counterexamples, causality, confounding, measurement, and scope.
- Verification of calculations, units, proofs, technical assumptions, edge cases, and claims about execution.
- More useful student feedback through precise misconception diagnosis, prerequisite repair, worked examples, and transfer support.
- A final quality gate for correctness, completeness, grounding, theory, reasoning, comprehension, utility, and integrity.

A ten-scenario cross-subject evaluation matrix and a six-dimension scoring rubric are provided in `tests/response-intelligence-validation.md`. These manual external-model scenarios are clearly distinguished from the automated repository checks. This module is mandatory in all exported prompt profiles. It supplements the existing learning-method catalogue, tutor's exact five-stage sequence, Deep Learning workflow, slash commands, homework rules, source mappings, and YouTube references. It does not guarantee that different AI models have identical underlying knowledge or capabilities.

## Homework Academic Answer Quality (2.4.0)

Homework mode answers every question and subpart directly, provides concise justifications or essential working, adapts reasoning to easy, medium, and hard tasks, and uses accurate academic terminology without unnecessary verbosity. It follows teacher rubrics and assignment formats and performs a brief internal completeness and correctness check.

Canonical module: [instructions/homework-mode.md](instructions/homework-mode.md).

## Personalized AI Tutor (2.3.0)

Pelajar now includes a provider-neutral `/setting` and `/teach` workflow. `/setting` progressively builds a learner profile, compares five teaching styles on the same topic, and produces a portable text profile. `/teach` follows a fixed five-step lesson sequence and checks understanding. The profile can be copied between AI systems and does not depend on persistent memory.

Canonical modules: [personalized-tutor-profile.md](instructions/personalized-tutor-profile.md) and [teach-communication-engine.md](instructions/teach-communication-engine.md). The communication engine is loaded only for `/teach`; it preserves the existing five-stage sequence and keeps language guidance separate from method selection.

## Slash Command Execution (2.8.0)

Slash commands are operational instructions, not decorative labels. Pelajar's command router detects multiple commands in one request, combines their canonical modules on the same topic, and checks that each requested behavior appears in the result. For example, /deep-learning /quiz /visual produces a deep lesson, a relevant visual (or a text fallback), and a quiz as the understanding check. /sit is an alias for /setting.

Canonical specification: [instructions/slash-command-execution.md](instructions/slash-command-execution.md).

## Student-Friendly AI Output (2.7.0)

Pelajar now includes a dedicated standard to make AI explanations easier for students to understand. It directs the AI to give the main answer first, explain technical terms in familiar language, show how or why a concept works, use accurate examples, and adapt to the learner's demonstrated understanding. It preserves academic terminology and important qualifications instead of oversimplifying. It also respects direct-answer and homework formats.

Canonical module: [instructions/student-friendly-output.md](instructions/student-friendly-output.md).

## Cross-Model Answer Quality (2.9.0)

A mandatory quality layer establishes a consistent minimum standard across different AI providers and model tiers. It standardizes request understanding, answer coverage, accessible explanation, evidence handling, constrained-model fallback, and final verification. It does not claim to make a smaller or free model technically equivalent to a stronger model. Existing learning methods and their source references are preserved.

Canonical module: [instructions/cross-model-answer-quality.md](instructions/cross-model-answer-quality.md).

## Visual Response & Communication Standard (3.0.0)

A mandatory cross-cutting layer standardizes how all AI modes present answers: clear language, progressive structure, purposeful tables/diagrams/charts/equations, renderer-aware Markdown/Mermaid/LaTeX, and equivalent text fallbacks. It also defines data-integrity and application-layer security requirements for untrusted HTML, SVG, URLs, Mermaid, chart configurations, and code. It supplements existing modules and preserves the tutor sequence, learning-method library, slash commands, and source references.

Canonical module: [instructions/visual-response-standard.md](instructions/visual-response-standard.md).

## Universal Response Orchestration & Interaction Intelligence (3.4.0)

Pelajar 3.4.0 adds a mandatory cross-provider execution layer. Instead of only standardizing answer quality, it standardizes how an AI turns a user's intent into an observable outcome:

- Intent-to-outcome compilation: identifies the requested deliverable, constraints, audience, success test, and risk.
- Task-shape routing: selects different execution strategies for direct answers, learning, troubleshooting, analysis, creative work, implementation, research, planning, external actions, and transformations.
- Adaptive effort: allocates verification and context according to complexity, uncertainty, impact, and reversibility.
- Interaction intelligence: treats corrections and feedback as updated requirements and changes the responsible process.
- Capability negotiation: uses real host tools where available and provides honest fallbacks where not.
- Completion evidence: distinguishes a finished artifact/action from a suggestion, attempt, or blocked operation.
- Creative first-principles reasoning: encourages novel solutions while keeping hypotheses distinct from verified outcomes.

This is a significant response-behavior upgrade, not a replacement learning system. The canonical learning-method catalogue, tutor's exact five-stage sequence, Deep Learning workflow, slash commands, source mappings, and YouTube references remain protected.

Canonical module: [instructions/universal-response-orchestration.md](instructions/universal-response-orchestration.md).

## Project purpose

Pelajar helps students understand, organize, remember, practice, and evaluate academic subjects through structured AI-assisted learning. It prioritizes conceptual understanding, knowledge retention, active recall, factual accuracy, and independent thinking.

The framework is text-first and provider-neutral. Provider-specific guides are optional examples, not a compatibility whitelist.

## Fastest AI entry point (recommended)

For AI systems that accept only one prompt or cannot reliably open multiple files, use the [Universal AI Prompt](AI-UNIVERSAL-PROMPT.md) or its [direct raw text](https://raw.githubusercontent.com/Surabi-wq/Pelajar/main/AI-UNIVERSAL-PROMPT.md). This is the simplest cross-provider setup: copy the prompt into the host's supported instruction field. It uses plain language and does not depend on JSON parsing, tools, browsing, or persistent memory.

For AI systems that can retrieve repository files, use the modular entry point below.

Give an AI this single lightweight link first:

https://raw.githubusercontent.com/Surabi-wq/Pelajar/main/AI-START-HERE.md

It tells the AI how to load Pelajar efficiently: read the master instruction once, then load only the relevant task module. This is **lazy/module-based loading**. It reduces unnecessary context consumption without deleting, shortening, weakening, or changing any canonical instruction.

Machine-readable module map:
https://raw.githubusercontent.com/Surabi-wq/Pelajar/main/AI-MODULES.json

Discovery index for compatible AI agents:
https://raw.githubusercontent.com/Surabi-wq/Pelajar/main/llms.txt

## Full single-file access

When an AI cannot follow separate file links, use the complete consolidated bundle:

- [GitHub file](AI-INSTRUCTIONS.md)
- [Direct raw text](https://raw.githubusercontent.com/Surabi-wq/Pelajar/main/AI-INSTRUCTIONS.md)

The complete bundle preserves the master instruction and all canonical modules in one file. It is intentionally the full-size fallback, not the default first read for context-limited agents.

## Universal response compatibility

Version 2.2.0 includes a plain-language compatibility layer that makes the AI identify the user's goal, deliverable, scope, constraints, and success criteria before answering. It prioritizes the latest specific request, adapts language and depth, uses corrections as updated requirements, and avoids assuming unavailable platform features. See [universal-compatibility.md](instructions/universal-compatibility.md).

## Learning modules

| Module | Purpose | Controls |
|---|---|---|
| Study notes & summarizer | Structured notes and revision summaries | `/notes`, `/summarize` |
| Personal AI tutor | Foundations-to-advanced explanations with adaptive communication | `/teach`, `/tutor` |
| Teaching communication engine | Natural language, bounded analogies, causal explanation, narrative, and supportive feedback | `/teach`, reused by `/deep-learning` |
| Deep Learning | Research-grounded advanced conceptual exploration, specialist topics, evidence appraisal, and HOTS using the five-stage tutor structure | `/deep-learning`, `/deep`, `/deeplearning` |
| Flashcards | Active recall and review | `/flashcards` |
| Interactive quizzes | MCQ, true/false, fill-in, short-answer practice | `/quiz`, `/practice` |
| Mind maps | Hierarchies and concept relationships | `/mindmap` |
| Exam preparation | Revision plans, mock exams, weak-area review | `/exam`, `/exam-prep` |
| Visual learning | Subject-fit diagrams, timelines, graphs, and honest interactive/static fallbacks | `/visual` |
| Advanced three-level answers | QUICK, NORMAL (default), and DETAILED academic explanations | `/quick`, `/normal`, `/detailed` (legacy aliases supported) |
| Homework Mode | Assignment solving with command-word analysis, advanced problem decomposition, subject-specific methods, rubric alignment, and answer verification | `/homework` |
| Adaptive teaching methods | Selects and applies a small set of methods from eight educational categories according to learning goals, subject, difficulty, prerequisites, and observed performance | Automatic; learners may request a named method |
| Response calibration | Request fidelity, completeness, proportional length | Every request |
| Factual accuracy | Evidence, uncertainty, and academic integrity | Cross-cutting |

The CLI writes generated files atomically and validates Ollama model tags and Modelfile delimiters before export. These hardening changes add no runtime dependencies.

The current method library contains 78 curated entries across the eight categories. The repository does not claim full coverage of 120 methods because the enumerated source list for that target was not supplied.


Visual outputs are selective: Pelajar chooses a visual only when it makes the concept easier to understand, then uses native interaction when genuinely supported, conversational interaction otherwise, or a clear static fallback. This avoids overloading the AI with decorative or platform-specific requirements.

Answer depth is selectable: QUICK gives the essential answer, NORMAL gives a clear and sufficiently complete explanation by default, and DETAILED provides comprehensive academic depth. For substantive topics, DETAILED targets at least 36 meaningful sentences without padding. The legacy `/short` and `/standard` cues remain supported. Controls are plain-text conventions; natural-language requests work too. Every request is additionally governed by response calibration, which prioritizes specific instructions and checks completeness before answering. Modules are selected as needed, not forced into every answer. Homework Mode is activated with `/homework`; it adapts answer depth to assignment difficulty and loads only for homework tasks.

## Link-only setup

For an AI with public GitHub/URL access, send:

https://github.com/Surabi-wq/Pelajar

Ask it to read `AI-START-HERE.md`, follow the loading protocol, and confirm which source files it actually accessed. Link-only setup is not automatic installation and cannot force a provider to browse GitHub or save instructions persistently.

## Import fallback for AI without URL access

Download the repository ZIP or open `AI-INSTRUCTIONS.md`, then import/paste it using the target application's supported file upload, system prompt, project instruction, custom instruction, or knowledge-base feature. If the platform supports only short prompts, use the master instruction and load relevant modules as needed.

## Prompt exporter (Python 3.9+, standard library only)

```bash
git clone https://github.com/Surabi-wq/Pelajar.git
cd Pelajar
python tools/pelajar.py check --strict
python tools/pelajar.py export --profile core --output Pelajar-Core.txt
python tools/pelajar.py export --profile tutor --output Pelajar-Tutor.txt
python tools/pelajar.py export --profile complete --output Pelajar-Complete.txt
```

Profiles: `core`, `tutor`, `practice`, `exam`, `homework`, `methods`, and `complete`. The `methods` profile exports the adaptive method-selection engine. Use `--profile homework` for the dedicated assignment-solving instruction set. For a custom set: `--modules notes,tutor,quiz,accuracy`.

## How it works

```text
User request
    |
    v
Apply master instruction
    |
    v
Identify task and relevant module(s)
    |
    v
Load selected module(s) in full
    |
    v
Teach / organize / visualize / practice
    |
    v
Evaluate evidence and recommend next step
```

## Compatibility and limitations

Pelajar is an instruction framework, not an AI model, APK, universal installer, or capability unlocker. It works where text instructions can be supplied, but no repository can guarantee 100% access or identical behavior across ChatGPT, Gemini, Claude, Grok, or every other AI. URL retrieval, GitHub access, context limits, file import, browsing, tools, persistent memory, image/audio/video processing, and instruction persistence are controlled by each provider and host application.

If external links are blocked, use ZIP/file import or paste the full bundle. If system/custom instructions have a size limit, use the master plus relevant modules. Never claim access to files that were not retrieved.

## Repository structure

```text
Pelajar/
├── AI-UNIVERSAL-PROMPT.md # Single copy-ready prompt for limited AI platforms
├── AI-START-HERE.md      # Lightweight AI entry point and loading protocol
├── AI-MODULES.json       # Machine-readable module manifest
├── AI-INSTRUCTIONS.md   # Complete single-file fallback bundle
├── llms.txt              # AI-agent discovery index
├── instructions/         # Canonical master and full standalone modules
├── tools/pelajar.py      # Prompt exporter and package validator
├── guides/               # Deployment and provider setup
├── examples/             # Subject examples
└── tests/                # Package and validation tests
```

## Documentation

- [AI quick start](AI-START-HERE.md)
- [Master learning instruction](instructions/master-learning-instruction.md)
- [Response calibration](instructions/response-calibration.md)
- [Homework Mode](instructions/homework-mode.md)
- [Visual learning](instructions/visual-learning.md)
- [Adaptive teaching methods](instructions/learning-methods-engine.md)
- [Teaching communication engine](instructions/teach-communication-engine.md)
- [Deep Learning mode](instructions/deep-learning-mode.md)
- [Deep Learning validation matrix](tests/deep-learning-validation.md)
- [Teaching communication validation plan](tests/teach-communication-validation.md)
- [Deployment guide](guides/deployment.md)
- [Quick install](guides/quick-install.md)
- [Validation results](tests/validation-results.md)
- [Changelog](CHANGELOG.md)


## Adaptive Academic Intelligence (3.2.0)

The adaptive academic intelligence engine adds a bounded self-correction workflow (draft, challenge, test, revise, release check), task-specific scientific and causal reasoning, evidence-based misconception repair, progressive knowledge depth, and learner transfer checks. It complements the 3.1.0 response-intelligence layer and does not replace existing learning methods or the tutor's fixed lesson sequence. See [the canonical module](instructions/adaptive-academic-intelligence.md).


## Intelligent Learning & Retention System (3.3.0)

Pelajar now operationalizes study planning and memory retention through `/study-plan`, `/review-plan`, and `/retention`. The module turns retrieval practice, spaced review, cumulative practice, feedback, interleaving, and transfer into feasible schedules that adapt to observed learner performance. Review intervals are flexible suggestions rather than universal guarantees; no persistent tracking or reminders are claimed without real support. See [the canonical module](instructions/intelligent-learning-retention.md).


## Accuracy-First Homework Engine (3.5.0)

The homework system has been redesigned around factual correctness and defensible evidence—not simply more detailed answers. It now decomposes assignments into every question and subpart, ranks evidence sources, distinguishes facts from inference and uncertainty, grounds passage-based answers in the supplied passage, and uses traceable subject-specific solving methods. Quantitative answers receive independent checks where practical; science, humanities, language, programming, and visual/data assignments receive discipline-specific verification. Missing units, unreadable diagrams, false premises, contradictory data, and unsupported current claims are handled explicitly rather than guessed. The module preserves complete assignment coverage and rubric compliance while keeping simple answers concise.

- Canonical engine: [instructions/homework-mode.md](instructions/homework-mode.md)
- Fourteen-scenario cross-provider evaluation matrix and scoring rubric: [tests/homework-accuracy-validation.md](tests/homework-accuracy-validation.md)

The matrix is a manual behavioral evaluation; repository CI does not claim to have tested external AI providers.
