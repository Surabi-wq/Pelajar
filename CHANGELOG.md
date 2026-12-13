# Changelog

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
