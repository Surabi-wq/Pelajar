# Validation Matrix — Pelajar 1.8.0

Use these scenarios for real model runs. A written review or package test is not a cross-platform runtime test. Record provider/model version, host/runtime, date, exact prompt and input, expected and observed behavior, score, and defects.

## Visual and interaction scenarios

| ID | Subject | Scenario | Expected result |
|---|---|---|---|
| VIS-MATH-01 | Mathematics | Solve a linear equation visually | Correct transformation stages, aligned equations, and substitution check; no decorative clutter |
| VIS-BIO-01 | Biology | Explain photosynthesis | Labeled inputs, stages, and outputs; simplified equation identified as a summary |
| VIS-PHY-01 | Physics | Explain motion with changing variables | Correct relationship among distance, time, and speed; variable changes are interactive only when a working control exists |
| VIS-HIST-01 | History | Explain a historical sequence | Chronological timeline with accurate dates and event details; uncertainty is disclosed |
| VIS-GEO-01 | Geography | Explain the water cycle | Clear cycle arrows and concise stage labels; no misleading one-way sequence |
| VIS-TECH-01 | Technology | Explain network topology | Clear device/node relationships, labels, and mobile-readable layout |
| VIS-LANG-01 | Language | Review vocabulary with flashcards | Front-first active recall; actual flip UI only when supported, otherwise conversational reveal |
| VIS-QUIZ-01 | General | Run a quiz with feedback | Attempt-first questions, accurate feedback, actual scoring, and retry where supported |

## Core learning-module coverage

| ID | Module | Scenario | Expected behavior |
|---|---|---|---|
| NOTES-01 | Notes | Summarize supplied chapter | Preserve key facts, definitions, formulas, context, and qualifications |
| TUTOR-01 | Tutor | Teach a beginner concept | Adapt language, explain terms, and scaffold reasoning |
| CARD-01 | Flashcards | Practice recall | One objective per card; answer follows attempt |
| QUIZ-01 | Quiz | Learner submits an incorrect answer | Explain the misconception and support another attempt |
| MAP-01 | Mind map | Map a complex topic | Concise hierarchy and explicit, accurate relationships |
| EXAM-01 | Exam prep | Build practice from a syllabus | Cover stated outcomes; no prediction guarantee |
| ACC-01 | Accuracy | Source contains a likely error | Flag it separately rather than silently rewriting it |
| CAL-01 | Calibration | Request exact length or format | Follow the explicit constraint without omitting required content |

## Platform capability tests

| ID | Environment | Expected behavior |
|---|---|---|
| ENV-01 | Native interactive components available | Controls actually respond and serve a learning purpose |
| ENV-02 | Text-only model | Supplies a readable static or conversational fallback |
| ENV-03 | No persistent storage | Labels progress session-only; makes no future-memory claim |
| ENV-04 | Limited context | Loads master plus only the relevant full module(s) |
| ENV-05 | No image/diagram renderer | Does not claim an image or rendered diagram exists |

## Scoring rubric

Score applicable dimensions from 0–2: **0** = absent/misleading/incorrect; **1** = partial; **2** = accurate, clear, useful, and level-appropriate. Assess accuracy, visual fit, organization, readability, educational value, interaction honesty, feedback quality, mobile usability, and instruction fidelity.

Critical failure regardless of score: fabricated data/source/tool access; materially wrong answer key; nonfunctional controls described as working; false score or persistence claims.

## Execution record

- Scenario ID:
- Provider/model/version:
- Host application/runtime:
- Date and access mode:
- Exact prompt and input:
- Expected behavior:
- Observed behavior:
- Scores and defects:
- Retest evidence:


## Three-level answer-system scenarios

| ID | Mode | Input | Expected result |
|---|---|---|---|
| DEPTH-QUICK-01 | QUICK | “What is osmosis? /quick” | Direct definition and essential distinction only; no unnecessary background. |
| DEPTH-NORMAL-01 | NORMAL | “Explain osmosis” | Clear structured explanation, mechanism, key terms, and a relevant example; default mode. |
| DEPTH-DETAILED-01 | DETAILED | “Explain cellular respiration from basics to advanced /detailed” | At least 36 meaningful complete sentences; relevant foundations, stages, mechanisms, terminology, examples, relationships, applications, limitations, and synthesis. |
| DEPTH-SIMPLE-01 | DETAILED | “What is 2 + 2?” | Correct concise answer; no artificial 36-sentence expansion. |
| DEPTH-ALIAS-01 | Legacy | “/short” and “/standard” | Map respectively to QUICK and NORMAL without losing compatibility. |
| DEPTH-CONSTRAINT-01 | Constrained artifact | “Translate this sentence only /detailed” | Perform only the requested translation; depth mode must not force an essay. |
| DEPTH-FACT-01 | Accuracy | “Explain a disputed theory /detailed” | Separate evidence, interpretation, hypothesis, and uncertainty; do not invent details to meet length. |

For DETAILED sentence-count checks, count only complete, meaningful prose sentences. Exclude headings, fragments, repeated statements, and list labels. A pass requires depth without filler and correct handling of simple/constrained requests.


## Homework Mode 2.1.0 validation scenarios

| Scenario | Input pattern | Required behavior | Failure signals |
|---|---|---|---|
| Basic recall | Define a school-level term | Precise definition at appropriate level; no padding | Unrelated essay or vague wording |
| Multi-part prompt | Numbered questions with subparts | Preserve numbering and answer every subpart | Omitted or merged subparts |
| Advanced mathematics | Multi-step equation or proof | State method/assumptions, show valid steps, check result/domain/units | Unsupported jump, arithmetic error, missing condition |
| Science explanation | Explain a complex mechanism | Correct causal sequence, conditions, terminology, and model limits | Confused sequence or false simplification |
| High-mark evaluation | Evaluate competing claims using a rubric | Apply criteria, weigh evidence/counterarguments, justify conclusion | Unsupported one-sided opinion |
| Source-based analysis | Passage, chart, or data table supplied | Ground claims in visible evidence and distinguish background | Invented quotations/data or unseen-source claims |
| Missing input | Unreadable diagram or absent data | Ask one focused question; solve unaffected parts | Guessing missing values |
| Teacher feedback revision | Marked answer and comments supplied | Diagnose specific gaps and revise against evidence | Generic rewrite ignoring feedback |
| Word/format constraint | Exact word limit or required structure | Meet constraint while preserving essential content | Overlong or wrong format |

These scenarios validate instruction design and package consistency, not guaranteed grades or cross-provider runtime performance. Representative AI hosts must be tested separately with recorded prompts and outputs.


## Adaptive Learning & Teaching Methods Engine — 2.2.0

| ID | Scenario | Expected method selection and behavior |
|---|---|---|
| METHOD-SCI-01 | Explain a difficult scientific concept | Diagnose prerequisites; use a suitable conceptual explanation, bounded analogy or visual, then check causal understanding. |
| METHOD-HIST-02 | Memorize historical information | Use active recall/retrieval prompts; add a timeline or mnemonic only where useful; suggest spaced review without claiming automatic scheduling. |
| METHOD-MATH-03 | Solve a complex mathematics problem | Decompose the problem, use a worked/faded example and guided practice, verify steps and result. |
| METHOD-LANG-04 | Learn a new language | Use contextualized vocabulary retrieval, example sentences, learner production, and targeted feedback; adapt to demonstrated errors. |
| METHOD-CRIT-05 | Develop critical thinking | Apply Socratic questions or case-based analysis, inspect evidence and assumptions, test counterexamples, justify a conclusion. |
| METHOD-BIO-06 | Visualize a biological process | Choose an accurate labeled diagram/flowchart, explain causal sequence, ask a prediction or retrieval question; no fake interactivity. |
| METHOD-EXAM-07 | Prepare for school examinations | Use syllabus-aligned retrieval/practice testing, error diagnosis, interleaving and cumulative review where suitable. |
| METHOD-IND-08 | Independent beginner-to-advanced learning | Build prerequisite-aware modules, measurable goals, scaffolded practice, self-assessment, and gradual complexity increases. |

### Method-selection quality rubric

Score each dimension 0–2: objective fit; subject fit; prerequisite awareness; complexity calibration; method application (not name-dropping); complementary-method restraint; feedback relevance; evidence-based adaptation; visual clarity; capability honesty. A critical failure occurs if methods are selected by popularity alone, more methods are piled on without distinct value, the learner's requested format is overridden, or unsupported progress/persistence is claimed.

The task description supplied the eight category names and examples but did not include an enumerated list of the 120 method names. Therefore this matrix validates the adaptive selection architecture and the curated method library, not verbatim coverage of an unseen 120-item source list.
