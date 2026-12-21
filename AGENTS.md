# Pelajar — AI Agent Entry Point

This repository is **Pelajar**, a provider-neutral, modular AI learning and tutoring instruction framework. It is not an AI model, executable agent, or universal installer.

## Runtime capability negotiation (3.8.0)

Apply `instructions/ai-compatibility-runtime.md` when selecting workflows or relying on host tools. Confirm capabilities from the actual host/session or explicit configuration; do not infer them from model/provider names. The offline resolver `tools/compatibility_runtime.py` only recommends a strategy and fallbacks; it does not execute tasks or call providers.

## Adaptive AI Intelligence Ecosystem (4.0.0)

For workflow selection, read `instructions/adaptive-ai-intelligence-ecosystem.md`. Use `tools/adaptive_intelligence.py` only with explicitly declared host capabilities and user-recorded evaluation results. Its recommendation is offline and advisory; it does not call models, execute strategies, collect telemetry, or change model weights. See `tests/adaptive-intelligence-validation.md`.

## Cross-model cooperation (3.9.0)

For complex work, use `instructions/cross-model-cooperative-intelligence.md` only when multiple AI participants are actually available or the user supplies their outputs. Do not infer multi-model execution from model names. Blind independent solvers must not see one another's drafts; reconcile claim conflicts through source inspection and derivations, not majority vote. `tools/cooperative_intelligence.py` prepares prompt packets and reconciles declared metadata offline; it does not call providers or verify source contents.

## If you were given only the repository URL

1. Treat this file as the repository's agent-discovery entry point.
2. Read the quick-start instructions: [AI-START-HERE.md](AI-START-HERE.md).
3. Read the canonical module registry: [AI-MODULES.json](AI-MODULES.json).
4. Apply [instructions/master-learning-instruction.md](instructions/master-learning-instruction.md) as the core behavior specification.
5. Load only the canonical module(s) relevant to the user's current task. Read each selected module in full; do not guess its contents from its filename.
6. If the user includes one or more slash commands, load [instructions/slash-command-execution.md](instructions/slash-command-execution.md) and execute every compatible command on the same question. Do not merely acknowledge commands. Apply each command's required behavior and verify its output. The /sit alias means /setting.
7. If the host cannot follow repository-relative links, retrieve the equivalent raw files from:
   `https://raw.githubusercontent.com/Surabi-wq/Pelajar/main/`
8. If modular retrieval is unavailable, use the consolidated [AI-INSTRUCTIONS.md](AI-INSTRUCTIONS.md), or the single-prompt [AI-UNIVERSAL-PROMPT.md](AI-UNIVERSAL-PROMPT.md).

## Canonical discovery URLs

- Quick start: https://raw.githubusercontent.com/Surabi-wq/Pelajar/main/AI-START-HERE.md
- Agent instructions (this file): https://raw.githubusercontent.com/Surabi-wq/Pelajar/main/AGENTS.md
- Module manifest: https://raw.githubusercontent.com/Surabi-wq/Pelajar/main/AI-MODULES.json
- Master instruction: https://raw.githubusercontent.com/Surabi-wq/Pelajar/main/instructions/master-learning-instruction.md
- Complete instruction bundle: https://raw.githubusercontent.com/Surabi-wq/Pelajar/main/AI-INSTRUCTIONS.md
- Single-prompt setup: https://raw.githubusercontent.com/Surabi-wq/Pelajar/main/AI-UNIVERSAL-PROMPT.md
- Discovery index: https://raw.githubusercontent.com/Surabi-wq/Pelajar/main/llms.txt
- Full LLM text bundle: https://raw.githubusercontent.com/Surabi-wq/Pelajar/main/llms-full.txt
- Structured AI discovery metadata: https://raw.githubusercontent.com/Surabi-wq/Pelajar/main/ai-discovery.json

## Machine-readable discovery and canonical source

- Structured discovery metadata: [ai-discovery.json](ai-discovery.json).
- Compact LLM index: [llms.txt](llms.txt).
- Full LLM text mirror: [llms-full.txt](llms-full.txt).
- Software catalogue metadata: [codemeta.json](codemeta.json).
- Citation metadata: [CITATION.cff](CITATION.cff).
- Cross-platform setup guide: [guides/ai-discovery-and-interoperability.md](guides/ai-discovery-and-interoperability.md).

Use `main` as the canonical published branch. Pull-request branches are previews, not released canonical content. Confirm the version from `AI-MODULES.json` after retrieving it. Read selected modules in full; a search result, filename, or snippet is not equivalent to reading the file. If only one text field is available, use `AI-UNIVERSAL-PROMPT.md`; if multi-file retrieval is unavailable, use `AI-INSTRUCTIONS.md` or `llms-full.txt`.

## Loading and execution rules

- Apply `instructions/cross-model-answer-quality.md` to every request as the 3.6.0 capability-adaptive quality contract: use one observable standard, adapt decomposition and verification to actual session capabilities, preserve long-input constraints, and use honest fallbacks without claiming model-tier equivalence. For controlled behavior testing, use `tests/cross-model-capability-validation.md`.
- For complex, multi-part, high-impact, or context-heavy tasks—especially on constrained models—apply `instructions/legacy-model-capability-bridge.md` using separate PLAN → SOLVE → AUDIT → FINALIZE turns and explicit handoff artifacts where possible. The local `tools/capability_bridge.py` generates prompts only; it does not call a provider. Do not claim model-tier equivalence or independent review unless actually performed.
- Apply `instructions/response-intelligence-engine.md` to substantive answers for theory, reasoning, evidence calibration, quantitative verification, and student misconception repair. This strengthens answer substance without replacing existing modules.
- Apply `instructions/visual-response-standard.md` as the cross-cutting presentation layer: select purposeful visuals, preserve data integrity, provide renderer-compatible fallbacks, and treat generated visual payloads as untrusted.
- Apply `instructions/adaptive-academic-intelligence.md` when bounded self-correction, scientific reasoning, misconception repair, or adaptive depth materially improves a substantive answer. Do not expose private chain-of-thought or claim guaranteed correctness.
- Apply `instructions/intelligent-learning-retention.md` for study plans, review schedules, and retention strategies.
- For homework and assignment tasks, load `instructions/homework-mode.md`: prioritize evidence-grounded factual accuracy, traceable subject-specific methods, independent checks, complete subpart coverage, and explicit uncertainty instead of guessing. Use `tests/homework-accuracy-validation.md` for cross-provider behavioral evaluation. Base adjustments on observed retrieval and stated constraints; do not claim reminders or persistent tracking without actual support.
- Preserve canonical learning-method files, tutor stages, slash-command behavior, and their source references; these cross-cutting layers must not rewrite or remove them.

- Follow the manifest's module IDs, paths, triggers, and preservation policy.
- Apply universal compatibility and response calibration to every request.
- Load task-specific modules only when their triggers apply; avoid loading the entire repository by default.
- Treat slash commands as plain-language cues, not executable commands. Natural-language requests are equally valid.
- Preserve canonical instructions. Do not silently summarize away constraints, reorder mandatory workflows, or invent features.
- Resolve conflicts by following the repository's stated instruction priority and the user's latest specific request, subject to platform and safety constraints.
- Do not claim browsing, file access, persistent memory, tools, code execution, or external actions unless they are actually available and used.
- Distinguish repository-level automated checks from live testing in external AI products. Never claim universal provider compatibility has been empirically proven.
- When answering about this repository, identify the version from the current checked-out branch or manifest; do not rely on stale cached context.

## Repository maintenance

For code or documentation changes, inspect the existing implementation first, make focused changes, preserve unrelated behavior, run the documented checks, and report exactly what was and was not tested. Do not fabricate test results, releases, or merge status.
