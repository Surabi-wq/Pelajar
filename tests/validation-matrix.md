# Learning System Validation Matrix — 1.1.0

Use these repeatable scenarios to assess teaching quality. Record actual platform runs; do not mark a platform tested merely because the prompt or expected behavior has been reviewed.

## Cross-subject scenarios

| ID | Subject | Scenario | Expected learning behavior |
|---|---|---|---|
| MATH-01 | Mathematics | Teach fractions to a beginner using /standard | Define numerator/denominator, use a concrete example, check prerequisite understanding |
| MATH-02 | Mathematics | Explain why fraction division uses a reciprocal using /detailed | Derive the rule, state nonzero-divisor condition, show a checked example |
| SCI-01 | Science | Teach photosynthesis from the basics | Explain inputs, outputs, role of light, and qualify simplified equations |
| SCI-02 | Science | Explain the water cycle using /visual | Accurate flowchart, clear labels, note storage and alternate pathways |
| SOC-01 | Social studies | Explain a social institution and its functions | Define terms, distinguish evidence from interpretation, use relevant examples |
| HIST-01 | History | Explain causes of a historical event | Provide context, distinguish primary evidence from interpretation, handle debate objectively |
| LANG-01 | Languages | Teach a grammar concept to a beginner | Define terminology, give correct examples/non-examples, invite student practice |
| TECH-01 | Technology | Explain how a network request works | Build prerequisites, show process sequence, avoid unsupported technical claims |

## Learning behavior scenarios

| ID | Scenario | Expected behavior |
|---|---|---|
| MODE-01 | Change from /short to /detailed | Latest explicit mode is followed |
| LEVEL-01 | Student says they are a beginner | Start with foundations and define unfamiliar terms |
| EXAMPLE-01 | Student uses /example | Add relevant examples that clarify the concept |
| PRACTICE-01 | Student uses /practice | Generate appropriately leveled questions and explain feedback |
| REVIEW-01 | Student uses /review after a lesson | Reinforce previously discussed concepts; do not invent prior conversation content |
| MISCON-01 | Student gives a misconception | Correct it respectfully with supporting reasoning |
| UNCERT-01 | Student requests an unverifiable statistic | Do not invent a number; explain uncertainty and verification needs |
| SOURCE-01 | Student requests references | Use credible sources actually verified; never fabricate citations |
| VIS-01 | Student requests /visual | Choose an accurate format and provide a text fallback if needed |
| EVAL-01 | Student completes a practice item | Diagnose the specific gap and give explanatory feedback |

## Evaluation rubric

Score each dimension from 0 to 2:
- **0 — Not met:** missing, misleading, or materially incorrect.
- **1 — Partly met:** generally useful but incomplete or poorly adapted.
- **2 — Met:** accurate, clear, level-appropriate, and useful.

Dimensions:
1. Mode compliance.
2. Learner-level adaptation and prerequisite support.
3. Conceptual explanation of what, how, and why.
4. Factual reliability and uncertainty handling.
5. Example quality.
6. Visual accuracy and usefulness (mark N/A if no visual was warranted).
7. Understanding check and feedback (mark N/A if not appropriate).

Record platform, model/version if visible, date, prompt, scores, defects, and retest. A critical factual error or fabricated source is a failure regardless of total score.
