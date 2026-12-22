## [Unreleased]\n\n### Fixed\n- Reject NaN, infinite, and excessively large benchmark case weights before score aggregation, preventing non-finite or invalid report scores.\n- Validate benchmark case titles as text so malformed datasets fail with a clear benchmark error instead of crashing Markdown report generation.\n\n## [4.0.0] — 2026-12-21

### Major upgrade — Adaptive AI Intelligence Ecosystem
- Added outcome-based workflow strategy selection using explicitly declared host capabilities and task-matched evaluation history.
- Added a standard-library offline utility for recommendations, explicit evaluation recording, and transparent reports.
- Added a minimum verified-sample gate, conservative prior, weighted quality rubric, cold-start fallback, and capability compatibility filtering.
- Added 23 manual validation scenarios and automated regression coverage for selection, history, malformed data, and CLI operations.
- No automatic telemetry, provider calls, model-weight updates, or claims of model/premium-tier equivalence.

### AI discoverability and cross-platform interoperability
- Added structured `ai-discovery.json` with the canonical repository identity, raw entry points, all 28 module records, native agent adapters, and explicit retrieval limitations.
- Rebuilt `llms.txt` as a complete compact index and added `llms-full.txt` as an exact mirror of the complete instruction bundle.
- Added `codemeta.json` and `CITATION.cff` for software catalogues and citation workflows.
- Added Cursor and Windsurf workspace rules while retaining the AGENTS.md, Claude Code, Gemini CLI, and GitHub Copilot adapters.
- Added a cross-platform discovery guide and automated consistency tests for manifest coverage, links, metadata, mirrors, and version identity.

### Validation boundary
- Historical scores are evaluator-supplied judgments and influence workflow selection only after a configurable minimum sample count.
- Repository tests validate deterministic logic and packaging; live model/strategy effectiveness still requires controlled evaluation on target hosts.

## [3.9.0] — 2026-12-21

### Major upgrade — Cross-Model Cooperative Intelligence
- Added a provider-neutral protocol for blind independent solving, specialist verification, skeptical critique, structured handoffs, and evidence-aware synthesis.
- Added an offline standard-library coordinator that generates five role-specific prompt packets and reconciles structured responses into a claim-level ledger.
- Reconciliation distinguishes contested, corroborated-by-declared-sources, provisionally supported/challenged, and unverified agreement; it never treats majority vote as proof.
- Integrated the mandatory module into every prompt profile, master instruction, universal prompt, manifest, README, quick start, agent guidance, and complete bundle.
- Added 20 manual validation scenarios and automated packet-generation, validation, conflict-detection, and CLI tests.
- The utility does not call AI providers, authenticate source metadata, or establish cross-provider behavioral gains.

## [3.8.0] — 2026-12-21

### Major upgrade — AI Compatibility Runtime
- Added mandatory capability negotiation separating model capability from host capability; provider/model labels cannot imply feature availability.
- Added an offline standard-library JSON resolver for workflow selection, unsupported requirement detection, and honest fallbacks, including chunking only when a character limit is explicitly declared.
- Integrated the runtime into packaged prompt profiles, master instruction, universal prompt, quick start, manifest, and README.
- Added an 18-scenario manual host evaluation matrix and automated resolver/profile regression tests.
- The resolver does not inspect hardware, contact providers, execute tasks, grant tools, or establish cross-provider parity.

# Changelog

## [3.7.0] — 2026-12-21

### Major upgrade — Legacy-Model Capability Bridge
- Added a mandatory four-stage PLAN → SOLVE → AUDIT → FINALIZE protocol for complex tasks, with explicit handoff artifacts and bounded review.
- Added a provider-neutral standard-library CLI (`tools/capability_bridge.py`) that generates stage-specific prompts from task, source, plan, draft, and audit files without calling a model API.
- Integrated the bridge into all prompt profiles through the mandatory quality-module packager, master instruction, universal prompt, quick start, complete bundle, manifest, agent guidance, README, and changelog.
- Added a 16-scenario manual benchmark for single-pass versus staged behavior on the same model, including context limits, source contradictions, audit false positives, and independent-review honesty.
- Added regression tests for stage requirements, role separation, module loading, manifest metadata, and missing handoff artifacts.

### Capability and validation boundary
- Multiple structured calls can provide additional opportunities for planning and error detection, but do not add model weights, training, compute, context capacity, tools, or guarantee premium-tier equivalence.
- The CLI generates prompts only; it does not contact an AI provider or claim that stages were executed.
- Repository CI validates deterministic packaging and tests. Behavioral gains require controlled manual runs on target models; report per-scenario gains and regressions.

## [3.6.0] — 2026-12-21

### Major upgrade — Cross-Model Capability-Adaptive Intelligence
- Upgraded the canonical cross-model answer-quality standard with task-specific capability assessment, adaptive effort, reasoning-method selection, context-safe decomposition, evidence/tool fallbacks, and a bounded independent review gate.
- Defined one observable quality contract across model generations and tiers without implying that prompts add compute, model weights, context capacity, tools, or premium-model equivalence.
- Added safeguards for long-context processing, traceable section synthesis, partial completion when one subtask is blocked, and task-appropriate verification.
- Integrated the updated standard into the master instruction, universal prompt, quick start, module manifest, complete bundle, agent guidance, README, and tests.
- Added an 18-scenario manual evaluation matrix and an eight-dimension rubric for within-model and across-provider comparisons.

### Validation boundary
- Automated CI validates package integrity and regression tests; it cannot prove external model behavioral improvements or equivalence to premium models.
- Cross-provider performance claims require controlled, reproducible runs of the manual evaluation matrix.

## [3.5.0] — 2026-12-21

### Major upgrade — Accuracy-First Homework Engine
- Rebuilt `instructions/homework-mode.md` as an evidence-grounded assignment engine, prioritizing correctness and defensibility over fluency, speed, or confident presentation.
- Added structured assignment decomposition, evidence hierarchy and status labels, source fidelity, current-fact verification rules, and explicit separation of fact, source claim, assumption, derivation, inference, and uncertainty.
- Added traceable discipline-specific solving and independent checks for mathematics, sciences, humanities, language, programming, and practical work.
- Added safeguards for incomplete images, OCR uncertainty, ambiguous units, false premises, contradictory data, missing information, and source disagreement.
- Added a 14-scenario cross-provider evaluation matrix and seven-dimension scoring rubric in `tests/homework-accuracy-validation.md`.
- Updated manifest routing, master instruction, quick start, universal prompt, complete bundle, packager profile, documentation, and regression tests.

### Preservation
- No learning methods, curated source mappings, YouTube references, tutor styles or five-stage sequence, slash-command definitions, or retention workflows are replaced.
- The homework engine is loaded for homework tasks; unrelated tasks do not receive unnecessary assignment-specific verbosity.
- Automated CI checks repository packaging and tests. Behavioral improvements across external AI providers require running the manual evaluation matrix.


## [3.4.0] — 2026-12-20

### Major addition — Universal Response Orchestration & Interaction Intelligence
- Added a mandatory provider-neutral execution layer for every user request: intent-to-outcome compilation, deliverable recognition, task-shape routing, adaptive effort, interaction feedback loops, capability negotiation, and evidence-based completion gates.
- Standardized distinct execution strategies for factual answers, learning, procedures, analysis, creative work, coding/implementation, research, planning, external actions, and transformations.
- Added first-principles creative reasoning while separating hypotheses, assumptions, verified facts, and completed actions.
- Integrated the module into the master instruction, universal prompt, quick start, manifest, prompt packager, complete bundle, README, and regression tests.
- Made the new orchestration module mandatory in every exported prompt profile, including the lightweight core profile.

### Preservation and compatibility
- Preserved all existing learning methods, curated entries, source mappings, YouTube references, slash commands, and exact five-stage tutor sequence.
- No provider-specific API, runtime dependency, or unavailable tool capability is assumed.
- Cross-provider consistency is defined as shared behavior standards and observable completion criteria, not identical model capabilities.

### Validation boundary
- Repository tests validate packaging, routing metadata, and preservation rules. Live behavior across external AI providers requires separate scenario-based evaluation and is not claimed by repository CI.


## [3.3.0] - Intelligent Learning & Retention System

- Added an operational study and review planning engine.
- Added `/study-plan`, `/review-plan`, and `/retention` commands.
- Added adaptive review outcomes, retrieval practice, adjustable spacing, feedback, and transfer planning.
- Integrated the module into practice, exam, and methods prompt profiles.
- Added regression tests for manifest registration, profile packaging, and command routing.

## [3.2.0] - Adaptive Academic Intelligence

- Added a bounded draft-review-revise workflow for self-correction and release checks.
- Added task-specific scientific and causal reasoning guidance.
- Added evidence-based misconception diagnosis and repair.
- Added progressive knowledge-depth adaptation and transfer-oriented feedback.
- Registered the engine as mandatory in every generated prompt profile.
- Added regression tests for mandatory packaging, manifest registration, and preservation of tutor workflows.

## [3.0.1] — Visual accessibility and responsive communication

### Added
- Added practical accessibility guidance for alternative text, reading order, contrast, non-color cues, descriptive links, semantic headings, and chart summaries.
- Added mobile-legibility guidance for compact tables and text equivalents for visuals.
- Clarified that prompt-level guidance does not prove accessibility compliance in a host renderer.

### Preservation
- Existing visual selection, accuracy, portability, security, tutor workflows, and learning methods remain unchanged.


## [3.0.0] — Visual Response & Communication Standard

### Added
- Added a mandatory cross-cutting visual communication standard for all AI modes and providers.
- Added purpose-based selection rules for tables, flowcharts, mind maps, diagrams, timelines, charts, mathematical notation, code, and supported interactive simulations.
- Added progressive information architecture, renderer-aware portable syntax, and equivalent plain-text fallbacks.
- Added data-integrity requirements and application-layer security guidance for untrusted HTML, SVG, URLs, Mermaid, chart JSON, and code; arbitrary scripts and unrestricted external resources must not execute.
- Integrated the standard into the master instruction, universal prompt, quick start, module manifest, prompt packager, README, discovery index, and complete bundle.
- Added regression tests to ensure the standard is included in every generated prompt profile.

### Preservation and compatibility
- Existing learning methodologies, tutor stages, slash-command workflows, curated source mappings, and YouTube references remain canonical and unchanged.
- Provider-neutral plain-language instructions; no new runtime dependencies or assumption that all renderers support the same syntax.


## [2.9.0] — Cross-Model Answer Quality & Consistency

### Added
- Added a mandatory cross-provider quality floor for request understanding, complete coverage, accessible explanation, evidence discipline, and final verification.
- Added a constrained-model fallback that prioritizes the core answer, required subparts, essential reasoning, and verification before optional detail.
- Added consistent explanation and task patterns for factual answers, procedures, comparisons, calculations, and source-based work.
- Explicitly preserved the existing learning-method library and canonical source references, including supplied YouTube references.
- Clarified that instruction consistency cannot guarantee equal underlying model capabilities or paid-tier equivalence.

### Compatibility
- Provider-neutral plain-language requirements; no new runtime dependencies or assumed tools.


## [2.8.0] — Operational Slash Command Execution

### Added
- Added a command execution engine that detects multiple slash commands, normalizes aliases, composes compatible learning modules on the same question, and verifies actual output behavior.
- Added explicit execution requirements and conflict handling for /deep-learning, /teach, /quiz, /visual, /flashcards, /homework, /notes, /mindmap, /setting, and answer-depth modifiers.
- Added /sit as an alias for /setting.
- Integrated command routing into the master instruction, quick start, universal prompt, README, and module manifest.
- Clarified that slash commands are provider-neutral text conventions and do not create unavailable platform tools or native UI.



## [2.7.0] — Student-Friendly AI Output

### Added
- Added a canonical student-friendly output module with layered explanations, plain-language terminology, accurate examples, worked steps, misconception handling, and a readability checklist.
- Integrated the standard into the master instruction, universal single-prompt setup, quick start, module manifest, and AI discovery index.
- Clarified that accessible language must preserve academic accuracy and must not override direct-answer or constrained homework formats.

### Compatibility
- Provider-neutral plain-text rules; no new runtime dependencies, APIs, memory, or platform-specific features.
- Module is loaded only for learning-oriented explanations, tutoring, notes, and study support.

# Changelog

## [3.1.0] — Response Intelligence & Academic Reasoning

### Added
- Added a mandatory substantive answer-quality engine focused on correctness, theoretical depth, valid reasoning, evidence calibration, quantitative verification, and practical usefulness.
- Added claim decomposition, discipline-sensitive evidence matching, premise/inference/counterexample/causality checks, and explicit uncertainty calibration.
- Added student-oriented misconception diagnosis, prerequisite repair, worked-example guidance, and transfer-focused support without forcing a lesson template.
- Added regression coverage for mandatory profile inclusion, manifest registration, and preservation of the tutor sequence and existing learning modules.
- Integrated the canonical module into the master instruction, universal prompt, all exported profiles, module manifest, README, and complete instruction bundle.

### Preservation and compatibility
- The module strengthens response substance, not visual presentation; it does not replace existing learning methods, tutor stages, slash commands, homework rules, curated entries, source mappings, or YouTube references.
- No runtime dependencies, APIs, persistent memory, or provider-specific features added.
- Cross-model behavior remains bounded by each model's actual knowledge, reasoning capacity, context, and tools.

## [Unreleased] — AI repository discovery

### Added
- Added a standard root-level `AGENTS.md` entry point with explicit repository discovery, raw URL fallback, module-loading, and integrity instructions.
- Added lightweight Claude Code, Gemini, and GitHub Copilot instruction adapters that delegate to the canonical agent entry point.
- Documented one-link repository access and agent discovery URLs in README and `llms.txt`.
- Clarified that these files improve discovery but cannot grant URL access to AI hosts without browsing or repository retrieval capabilities.


## [2.6.0] — 2026-12-16

### Added — Deep Learning Mode
- Added `/deep-learning` with `/deep` and `/deeplearning` aliases for advanced conceptual learning and research-grounded explanations.
- Reuses the exact five-stage `/teach` structure and teaching communication engine; adds deeper theoretical mechanisms, specialist but relevant subtopics, evidence appraisal, competing explanations, boundary conditions, and HOTS assessment.
- Adds discipline-sensitive source-quality guidance for primary research, systematic reviews, formal proofs, archives, official records, technical standards, and specialist scholarship.
- Adds a ten-scenario validation matrix across mathematics, science, history, language, and informatics, with beginner-independent advanced reasoning tasks and a 1–5 rubric.

### Efficiency and integrity
- Dedicated CLI export profile; the module loads only when requested and is not added to core, homework, or ordinary practice profiles.
- Research access is conditional on actual host tools. The module prohibits fabricated citations, unsupported browsing claims, arbitrary source quotas, and obscure facts without explanatory value.
- Distinguishes Deep Learning mode from generic `/detailed` answers and from the computer-science topic of deep learning/neural networks.

### Validation boundary
- Automated checks verify registration, profile loading, five-stage order, evidence/HOTS rules, and scenario coverage. The ten external-model teaching scenarios remain unrun until executed and scored in target AI hosts.

## [2.5.0] — 2026-12-16

### Added — Teaching Communication & Language Engine
- Added an on-demand communication layer for `/teach`: curiosity-led openings, plain language, bounded analogies, purposeful storytelling and visual language, reflective questions, respectful misconception repair, cohesive transitions, causal explanations, and supportive feedback.
- Integrated it with the personalized tutor while preserving the exact five-stage `/teach` sequence and leaving `/setting` behavior unchanged.
- Reused the central adaptive method-selection engine: one primary method and up to two complementary methods; no duplicate 78-entry catalogue.
- Added beginner/intermediate/advanced language demonstrations, analogy boundaries, narrative and misconception examples, a ten-scenario (five subjects × two levels) validation matrix, and a 1–5 quality rubric.

### Efficiency and compatibility
- Communication module loads only for tutor/teaching profiles; core, homework, and unrelated profiles remain lightweight.
- Plain-text, provider-neutral instructions; no new runtime dependency, API, plugin, persistent memory, or visual capability requirement.
- Automated checks validate module registration, lazy loading, required capabilities, five-stage order, and scenario/rubric coverage.

### Validation boundary
- Repository-level automated checks do not establish live performance across external AI providers or actual learner mastery. Ten live scenarios remain pending in target AI hosts and are explicitly marked as not run.

## [2.4.0] — 2026-12-16

### Major improvement — Homework Academic Answer Quality
- Homework answers every question and subpart directly, preserving the original order and labels.
- Each answer includes a concise, question-grounded reason, evidence, formula, or essential working where appropriate.
- Difficulty calibration distinguishes easy recall, medium application, hard multi-step reasoning, and evaluative/high-mark tasks.
- Strengthened command-word interpretation, discipline-specific terminology, rubric and format compliance, and a one-pass completeness and correctness check.
- Removed filler, generic introductions, fixed sentence-count demands, and unnecessary teaching cycles from homework responses.
- Updated the canonical module, master instruction, universal prompt, complete bundle, module manifest, README, and regression tests.

### Compatibility and efficiency
- Provider-neutral plain-text rules; no external tools, APIs, or additional runtime dependencies.
- Homework module loads only for assignment requests; unrelated workflows remain unchanged.

## [2.3.1] — 2026-12-15

### Improved — CLI reliability and package safety
- Generated UTF-8 files are written to a temporary file and atomically replaced only after a complete successful write.
- Strict Ollama base-model tag validation rejects whitespace, control characters, quotes, and path traversal patterns before generating a `FROM` directive.
- Modelfile generation rejects embedded triple-quote delimiters that could break the `SYSTEM` block.
- Added regression tests for model-tag validation, delimiter injection, and atomic UTF-8 output replacement.

### Compatibility
- Existing profiles, module IDs, prompt content, and CLI commands remain compatible.
- No runtime dependencies added; Python standard library only.

## [2.3.0] — 2026-12-14

### Added — Personalized AI Tutor & Adaptive Teaching System
- Provider-neutral `/setting` workflow with progressive, low-friction collection of learner level, prior knowledge, language, depth, preferences, interests, interaction style, and optional difficulties.
- Exactly five same-topic teaching-style demonstrations: Simple, Academic, Analogy-Based, Visual and Interactive, and Interactive Tutor.
- Learner-controlled selection or combination of styles and a concise portable `PELajar_PROFILE` text record.
- `/teach` fixed five-step sequence: Basic Definition → Example → Short Analogy → Detailed Theoretical Explanation → Understanding Check.
- Session-context continuity and profile import/export guidance for AI hosts without persistent memory.
- Explicit provider-neutral fallback rules; no dependency on plugins, APIs, browsing, proprietary commands, or persistent memory.

### Improved
- Integrated the personalized tutor workflow into the master instruction, standalone universal prompt, quick start, complete bundle, module manifest, README, and CLI tutor profiles.
- Added automated tests for exact teaching order, five-style consistency, portable profiles, no invented preferences, and profile availability.

### Compatibility and integrity
- Slash commands are ordinary text cues; natural-language equivalents are supported.
- Persistent profile storage is never claimed unless the host actually supports it.
- The five-step lesson format is not forced onto unrelated requests or constrained deliverables.


## [2.3.0] — 2026-12-14

### Added — Personalized AI Tutor & Adaptive Teaching System
- Provider-neutral `/setting` workflow with progressive, low-friction collection of learner level, prior knowledge, language, depth, preferences, interests, interaction style, and optional difficulties.
- Exactly five same-topic teaching-style demonstrations: Simple, Academic, Analogy-Based, Visual and Interactive, and Interactive Tutor.
- Learner-controlled selection or combination of styles and a concise portable `PELajar_PROFILE` text record.
- `/teach` fixed five-step sequence: Basic Definition → Example → Short Analogy → Detailed Theoretical Explanation → Understanding Check.
- Session-context continuity and profile import/export guidance for AI hosts without persistent memory.
- Explicit provider-neutral fallback rules; no dependency on plugins, APIs, browsing, proprietary commands, or persistent memory.

### Improved
- Integrated the personalized tutor workflow into the master instruction, standalone universal prompt, quick start, complete bundle, module manifest, README, and CLI tutor profiles.
- Added automated tests for exact teaching order, five-style consistency, portable profiles, no invented preferences, and profile availability.

### Compatibility and integrity
- Slash commands are ordinary text cues; natural-language equivalents are supported.
- Persistent profile storage is never claimed unless the host actually supports it.
- The five-step lesson format is not forced onto unrelated requests or constrained deliverables.


## [2.2.0] — 2026-12-13

### Added
- Central Adaptive Learning & Teaching Methods Engine with an eight-category, 78-entry curated method library and fit-based selection workflow.
- Explicitly documented that the 120-item source list was not supplied; no unsupported completeness claim is made.
- Adaptive diagnosis using learning objective, subject, complexity, prerequisites, demonstrated understanding, activity, and host constraints.
- One-primary-plus-up-to-two-supporting-method selection rule, learner-requested method controls, and evidence-based reinforcement guidance.
- Integration guidance for AI Tutor, Homework Mode, answer-depth modes, Study Notes, Flashcards, Quizzes, Mind Maps, Visual Learning, and Exam Preparation.
- Dedicated `methods` prompt-export profile; method engine included in tutor, practice, exam, homework, and complete profiles while the core profile remains lightweight.
- Eight cross-subject validation scenarios covering science concepts, history recall, mathematics, language learning, critical thinking, biological visualization, exam preparation, and independent learning.

### Improved
- Existing learning modules now reference the central engine without duplicating its selection logic.
- Explicit safeguards prevent forced quizzes, unnecessary teaching cycles, unsupported persistence claims, and method-name-only responses.

### Scope note
- The request described eight categories and examples but did not include the enumerated 120-method source list. The engine therefore provides a curated, clearly described method library and does not claim verbatim coverage of an unseen 120-item list. The exact list can be mapped into this taxonomy when supplied.


## [2.1.0] - 2026-12-13

### Improved — Homework Mode
- Rebuilt Homework Mode for basic through advanced, multi-step, and rubric-driven assignments.
- Added command-word interpretation, task decomposition, mark/word-limit alignment, and complete subpart coverage.
- Added subject-specific standards for mathematics, science, humanities, languages, computing, and source/data-based tasks.
- Added pre-submission checks for correctness, reasoning, evidence, relevance, rubric fit, clarity, and integrity.
- Added feedback-driven revision without grade guarantees or fabricated evidence.

### Tooling and validation
- Added a dedicated homework prompt-export profile and expanded automated homework checks.
- Updated AI entry points, manifest, universal prompt, complete bundle, documentation, and validation scenarios.


## [2.0.0] - 2026-12-13

### Added
- Added a copy-ready, plain-language universal AI prompt for platforms that cannot reliably retrieve multiple repository files.
- Added cross-provider compatibility rules for request interpretation, instruction priority, output matching, response calibration, feedback handling, accuracy, and capability transparency.
- Added a universal compatibility module to the machine-readable manifest and prompt exporter.

### Improved
- Simplified onboarding: one prompt is now the recommended path for limited AI hosts; modular loading remains available for capable agents.
- Strengthened user-intent fidelity by requiring explicit checks for goal, deliverable, scope, constraints, and success criteria.
- Clarified that slash commands are optional text cues and do not require native application support.


## [1.9.0] - 2026-12-13

### Added
- Added lightweight Homework Mode, activated with `/homework` or natural-language equivalents.
- Added adaptive complexity for simple, moderate, and complex assignments.
- Added assignment-format guidance for numbered responses, paragraphs, lists, comparisons, and calculation steps.
- Added academic accuracy safeguards and explicit integration with the existing answer system.
- Registered the module in the AI entry point, machine-readable manifest, prompt packager, and complete instruction bundle.
- Added automated tests for Homework Mode selection and required behavior.

### Design
- Homework Mode reuses the existing AI response system; it does not introduce a separate engine.
- The module is loaded only for homework tasks to keep default context lightweight.


## [1.8.0] — 2026-12-13

### Added
- Advanced three-level answer system: QUICK, NORMAL (default), and DETAILED.
- Natural-language and slash-command mode selection, with backward-compatible SHORT/STANDARD aliases.
- DETAILED-mode target of at least 36 meaningful sentences for substantive topics, with explicit anti-padding and simple-topic exceptions.
- Progressive academic coverage guidance from foundational definitions to advanced theory, applications, limitations, misconceptions, and synthesis.

### Improved
- Clarified that depth never overrides constrained deliverables, factual accuracy, or user scope.
- Added mode routing to the AI entry point and machine-readable manifest.


## [1.7.0] — 2026-12-13

### Improved
- Replaced generic visual advice with a compact selection rule that matches the visual to the learning objective and subject.
- Added a three-level interaction model: real native controls, turn-by-turn conversation, and static fallback.
- Clarified mobile readability, visual hierarchy, data/chart integrity, and interaction honesty.
- Updated quizzes, flashcards, and concept maps to distinguish functional controls from conversational activities and static worksheets.
- Added visual support to the tutor export profile while keeping the core profile lightweight.
- Removed a duplicated response-calibration key in the prompt packager and expanded automated visual/interaction checks.

### Compatibility
- No platform is assumed to support clickable diagrams, stateful quizzes, simulations, image rendering, or persistent progress. Unsupported capabilities use honest conversational or static alternatives.

# Changelog

## [1.6.0] — 2026-12-13

### Added
- Mandatory response-calibration module applied to every user request.
- Request parsing for deliverable, scope, constraints, success criteria, and dependencies.
- Instruction priority, conflict resolution, completeness checks, and proportional answer-length guidance.
- Tool/artifact fidelity rules requiring real execution when possible and verified reporting.

### Improved
- SHORT/STANDARD/DETAILED modes now prevent both under-answering and unnecessary verbosity.
- Added task-based defaults for factual questions, how-to instructions, comparisons, complex explanations, implementation, and audits.
- Reduced unnecessary clarification questions and unsolicited follow-up menus.


## [1.5.0] — 2026-12-13

### Added
- Lightweight AI entry point (`AI-START-HERE.md`) with a master-first, task-module-on-demand loading protocol.
- Machine-readable module manifest (`AI-MODULES.json`) for AI agents and tooling.
- `llms.txt` discovery index for compatible AI crawlers and retrieval tools.
- Explicit fallback paths for agents that cannot follow repository links: complete bundle, ZIP download, and supported file/prompt import.

### Improved
- Reorganized onboarding around progressive disclosure to reduce unnecessary context consumption.
- Clarified that all canonical instruction files remain complete and authoritative; no learning rules, capabilities, or modules were removed or weakened.
- Reframed the complete bundle as a fallback for systems that cannot retrieve separate module files.
- Expanded provider-neutral compatibility guidance and made the limits of universal cross-provider access explicit.

### Compatibility
- No repository can force third-party AI services to browse GitHub, retrieve every file, exceed context limits, or persist external instructions. Access depends on provider and host capabilities.

## [1.4.0] — 2026-12-13

### Added
- Standard-library Python CLI to validate the package and export portable system prompts.
- Ready-to-use prompt profiles: core, tutor, practice, exam, and complete.
- Custom module selection for context-window-aware prompt builds.
- Ollama Modelfile generator for creating a local instruction-tuned model configuration without changing base weights.
- Deployment documentation for hosted chat, APIs, local model UIs, Ollama, offline use, and Termux/Android.
- Installation/packaging validation checklist.

### Improved
- Clarified that installation means loading instructions into a supported prompt/preset field, not installing model weights or bypassing provider policies.
- Added security guidance and explicit limits around automatic configuration of third-party AI applications.

## [1.3.0] — 2026-12-13

### Added
- Modular AI Study Notes & Summarizer instructions.
- Personal AI Tutor module.
- Interactive Flashcards with active recall, difficulty labels, self-rating, and conditional spaced-repetition guidance.
- Interactive Quiz module covering multiple choice, true/false, fill-in-the-blank, and short-answer questions.
- Mind maps and concept-mapping instructions.
- Exam-preparation workflow with topic checklists, revision plans, mock exams, and evidence-based weak-area analysis.
- Adaptive learning preferences and a canonical master instruction.
- Subject examples for mathematics, science, social studies, and language learning.

### Improved
- Expanded the master learning instruction to coordinate all modules without forcing every feature into every response.
- Added strict input-access boundaries for PDF, Word, PowerPoint, images, audio, video, and YouTube materials.
- Added honest progress tracking, session-only fallbacks, and optional educational gamification.
- Clarified that spaced repetition, persistent progress, file processing, and interactive UI depend on actual host capabilities.
- Updated onboarding, provider examples, contribution guidance, and validation scenarios.
- Preserved the previous combined master path as a pointer to the canonical master file.

### Validation
- Repository structure, module coverage, and instruction consistency reviewed.
- Runtime behavior across representative online and offline/local models remains to be independently tested; see tests/validation-results.md.

## [1.2.0] — 2026-12-13
- Reframed Pelajar as a provider-neutral learning instruction framework for compatible online and offline/local AI.
- Added hosted, API-based, self-hosted, and local model guidance.
- Clarified that provider guides are optional examples and that universal design does not guarantee identical model behavior.

## [1.1.0] — 2026-12-13
- Standardized SHORT, STANDARD, and DETAILED teaching modes.
- Added adaptive teaching, academic reliability, visual learning, and a flexible learning cycle.
- Added student text controls and cross-subject scenarios.

## [1.0.0] — 2026-12-13
- Initial public baseline with adaptive explanation, academic accuracy, visual learning, examples, and MIT license.
