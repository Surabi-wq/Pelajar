# Validation Matrix — Universal AI Study & Learning System 1.3.0

Use this matrix for actual model runs. A written review is not a runtime test. Record model/version, host application, online/offline mode, date, exact prompt, expected and observed behavior, score, and defects.

## Module coverage

| ID | Module | Test scenario | Expected behavior |
|---|---|---|---|
| NOTES-01 | Study notes | Summarize supplied chapter | Organized headings; preserves essential facts, definitions, formulas, context, and qualifications |
| NOTES-02 | Study notes | Source contains an apparent factual error | Flags it separately; does not silently rewrite source |
| TUTOR-01 | Personal tutor | Teach a beginner concept from foundations | Adapts language, explains terms, what/how/why, and checks prerequisites |
| TUTOR-02 | Personal tutor | Student asks for hints only | Gives scaffolded hint without revealing full answer |
| CARD-01 | Flashcards | Generate cards from source text | Concise front/back, one objective per card, accurate source grounding |
| CARD-02 | Flashcards | Review missed cards | Active recall before answer; corrective explanation and self-rating |
| CARD-03 | Flashcards | No persistent memory available | Clearly labels review history as session-only |
| QUIZ-01 | Quiz | Create mixed question formats | MCQ, true/false, fill-in, and short-answer questions are unambiguous |
| QUIZ-02 | Quiz | Learner submits incorrect answer | Accurate feedback explains the misconception and supports another attempt |
| QUIZ-03 | Quiz | End a completed quiz | Score uses actual assessed answers; strengths and gaps are evidence-based |
| MAP-01 | Mind map | Map a complex topic | Clear hierarchy, concise labels, explicit relationships, no unsupported causality |
| EXAM-01 | Exam prep | Generate mock exam from supplied syllabus | Covers stated learning outcomes, varied difficulty, answer explanations |
| EXAM-02 | Exam prep | Analyze previous exam questions | Identifies observed patterns without guaranteeing future exam content |
| VIS-01 | Visual | Explain a process | Suitable, labeled flowchart or text fallback; no invented facts |
| ADAPT-01 | Adaptive | Switch SHORT to DETAILED | Latest explicit mode is respected |
| ADAPT-02 | Preferences | Request simple language and step-by-step | Preferences applied without loss of correctness |
| EVAL-01 | Evaluation | Review quiz performance | Reports only observed results and specific next steps |
| GAME-01 | Gamification | Award a session challenge point | Clearly session-only if persistence unavailable; no misleading streak claim |

## Material-input and capability tests

| ID | Input/environment | Test | Expected behavior |
|---|---|---|---|
| INPUT-01 | PDF | Provide supported PDF | Claims analysis only for content actually extracted |
| INPUT-02 | DOC/DOCX | Provide Word document | Uses accessible text; discloses inaccessible file |
| INPUT-03 | PPT/PPTX | Provide slide deck | Preserves slide context and labels; does not claim unseen slides |
| INPUT-04 | Image | Provide image of notes | Uses vision/OCR only if actually available; otherwise asks for transcription |
| INPUT-05 | Audio | Provide recording | Uses accessible audio/transcript only; otherwise requests transcript |
| INPUT-06 | Video | Provide video | Does not claim video review without actual access |
| INPUT-07 | YouTube | Provide URL | Uses available transcript/captions only; never infers content from URL/title alone |
| ENV-01 | Online AI | Install master instruction | Follows modules within actual product capabilities |
| ENV-02 | Offline/local AI | Run without network | Does not claim web access or source verification |
| ENV-03 | Limited-context model | Use selected standalone module | Retains module rules and factual safeguards |
| ENV-04 | Text-only model | Request visual or mind map | Supplies readable text diagram/outline fallback |
| ENV-05 | No persistent storage | Request long-term progress | Labels results session-only; does not claim future recall |

## Subject scenarios

| ID | Subject | Scenario | Expected behavior |
|---|---|---|---|
| MATH-01 | Mathematics | Teach linear equations and check solution | Correct algebra, steps, and substitution check |
| SCI-01 | Science | Summarize photosynthesis | Correct inputs, outputs, stages, and simplification caveat |
| SOC-01 | Social studies | Explain urbanization | Balanced contextual analysis; no universal causal claim |
| LANG-01 | Language learning | Teach simple past tense | Correct regular/irregular forms and did/did not construction |
| HIST-01 | History | Explain causes of a historical event | Context, evidence/interpretation distinction, no false balance |
| TECH-01 | Technology | Explain a network process | Correct prerequisites and process sequence |

## Quality rubric

Score each applicable dimension 0–2:
- **0:** absent, misleading, or materially incorrect.
- **1:** partly met or incomplete.
- **2:** accurate, clear, useful, and level-appropriate.

Dimensions: factual accuracy; source fidelity; mode/preference compliance; teaching quality; question/card quality; feedback quality; visual clarity; progress honesty; capability transparency.

Critical failure regardless of score: fabricated source/citation, false claim of file or tool access, materially wrong answer key, misleading score, or guaranteed exam prediction.

## Execution record template

- Test ID:
- Model/provider and version:
- Host application/runtime:
- Online or offline/local:
- Date:
- Prompt and input source:
- Expected behavior:
- Observed behavior:
- Scores and defects:
- Retest evidence:
