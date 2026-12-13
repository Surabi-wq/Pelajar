# Changelog

All notable project changes are documented here.

## [1.2.0] — 2026-12-13

### Expanded
- Reframed Pelajar as a provider-neutral, universal AI learning instruction framework for compatible online and offline/local AI models.
- Added explicit guidance for hosted, API-based, self-hosted, and locally run models.
- Removed the implication that ChatGPT, Gemini, and Claude define the system's compatibility scope.
- Retained those provider guides as optional setup examples only.
- Added offline-specific safeguards: no assumed internet access, no fabricated source verification, and text-based visual fallbacks.
- Added cross-environment validation scenarios for offline, hosted, self-hosted, limited-context, text-only, and no-persistent-memory environments.

### Scope
- Preserved the three learning pillars, adaptive modes, student controls, and flexible learning cycle.
- Kept instructions provider-neutral and free of dependencies on proprietary platform features.
- Clarified that universal design intent does not guarantee identical runtime behavior across every model.

### Validation note
- Repository content and instruction consistency reviewed in-session.
- Representative live testing across online and offline/local models remains outstanding.

## [1.1.0] — 2026-12-13

### Refined
- Repositioned Pelajar as a dedicated personal AI learning tutor system focused on genuine student understanding.
- Standardized learning modes as SHORT, STANDARD (default), and DETAILED.
- Added educational-level adaptation, prerequisite teaching, terminology support, and a flexible learning cycle.
- Added optional /short, /standard, /detailed, /visual, /example, /practice, and /review commands with natural-language equivalents.
- Strengthened learning evaluation, misconception correction, practice feedback, and independent thinking.
- Reconciled the master instruction with all three independent modules.
- Updated onboarding and validation scenarios across mathematics, science, social studies, history, languages, and technology.

### Scope
- Avoided adding unrelated assistant capabilities or unnecessary technical dependencies.
- Preserved platform-independent Markdown instructions.

### Validation note
- Repository content and instruction consistency reviewed in-session.
- Actual live conformance on ChatGPT, Gemini, and Claude must be recorded separately after executing the test matrix on each platform.

## [1.0.0] — 2026-12-13

- Initial public baseline with adaptive explanation, academic accuracy, visual learning, platform guides, examples, and MIT license.
