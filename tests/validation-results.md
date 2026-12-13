# Validation Results — 1.2.0

**Review date:** 2026-12-13  
**Review type:** In-session repository consistency review and illustrative scenario evaluation.

## Test boundary

This review checks the written instructions, examples, and expected behavior. It is not a benchmark produced by independently installing and running the prompt across a representative set of online and offline/local models. Do not interpret an instruction review as proof of universal runtime compatibility. Actual model/environment runs must be logged separately.

## Compatibility scope review

- The master instruction is provider-neutral and explicitly addresses online, offline/local, self-hosted, and API-based AI environments.
- It does not assume internet access, browsing, persistent memory, image generation, or external tools.
- It requires disclosure when an offline or otherwise restricted environment cannot verify external sources.
- Text-based visual fallbacks and limited-context adaptation are specified.
- The ChatGPT, Gemini, and Claude guides are identified as optional provider-specific examples, not an exhaustive list or a compatibility restriction.

## Scenario review

| ID | Subject / capability | Result | Review notes |
|---|---|---|---|
| ENV-01 | Online/cloud AI | INSTRUCTION REVIEW | Setup path and platform limits are documented; no live provider run recorded. |
| ENV-02 | Offline/local AI | INSTRUCTION REVIEW | No-network behavior and source-verification limits are explicitly covered; no local model run recorded. |
| ENV-03 | Self-hosted/API model | INSTRUCTION REVIEW | System-prompt and context constraints are covered; no API execution recorded. |
| ENV-04 | Limited-context model | INSTRUCTION REVIEW | Shortened instruction guidance is documented; empirical compression test outstanding. |
| ENV-05 | Text-only model | INSTRUCTION REVIEW | Text-based visual fallback is required. |
| ENV-06 | No persistent memory | INSTRUCTION REVIEW | Review command must not invent absent conversation history. |
| MATH-02 | Fraction division, DETAILED | PASS — content review | Example derives the reciprocal rule and states nonzero conditions. |
| SCI-01 | Photosynthesis | PASS — content review | Example identifies light, water, carbon dioxide, sugars, and oxygen; simplified summary is qualified. |
| SCI-02 | Water cycle, /visual | PASS — content review | Example uses a labeled text flowchart and notes multiple storage pathways. |
| SOC-01 | Social studies concepts | INSTRUCTION REVIEW | Requires definitions, examples, and separation of evidence from interpretation. |
| HIST-01 | Historical causes and interpretations | INSTRUCTION REVIEW | Requires contextualization and primary-source/interpretation distinction. |
| LANG-01 | Language and grammar teaching | INSTRUCTION REVIEW | Matrix tests definitions, examples, non-examples, and learner practice. |
| TECH-01 | Technology process explanation | INSTRUCTION REVIEW | Matrix tests prerequisite building and process visualization. |
| MODE-01 | Mode switching | INSTRUCTION REVIEW | Master instruction requires latest explicit mode; platform behavior not independently executed. |
| PRACTICE-01 | Practice and feedback | INSTRUCTION REVIEW | Practice command and explanatory feedback rules are specified. |
| REVIEW-01 | Review prior learning | INSTRUCTION REVIEW | Review is scoped to concepts actually present in conversation context. |
| MISCON-01 | Misconception correction | INSTRUCTION REVIEW | Requires respectful correction with reasoning. |
| UNCERT-01 | Unverifiable statistic | INSTRUCTION REVIEW | Prohibits invented figures and requires uncertainty disclosure. |
| SOURCE-01 | Academic references | INSTRUCTION REVIEW | Defines source hierarchy and prohibits fabricated or falsely verified citations. |
| VIS-01 | Visual explanation | PASS — content review | Visual module sets accuracy, labeling, level adaptation, and text fallback requirements. |

## Consistency checks

- Learning modes use SHORT, STANDARD, and DETAILED consistently; STANDARD is the default.
- The three independent modules align with the combined master instruction.
- The seven optional commands are documented as plain-text conventions, not native platform features.
- The learning sequence is explicitly flexible and must not be forced into every response.
- The repository is positioned as a provider-neutral learning tutor for compatible online and offline/local AI environments.
- Named provider guides are optional examples, not an exhaustive compatibility list.

## Remaining validation work

Run the prompts from tests/validation-matrix.md across multiple representative online and offline/local models. Record model/version, runtime environment, host application, date, prompt, observed behavior, rubric scores, failures, and retest evidence. Until those tests are completed, universal compatibility is the design target—not a proven guarantee.

## Release assessment

**Instruction design and repository consistency:** Reviewed in-session.  
**Online and offline/local runtime conformance:** Not independently verified.  
**Universal compatibility guarantee:** Not claimed; behavior depends on model and host capabilities.  
**Factual accuracy guarantee:** None; instructions encourage reliable behavior but cannot eliminate model errors.  
**Status:** Refined 1.2.0 provider-neutral instruction release, with representative runtime tests outstanding.
