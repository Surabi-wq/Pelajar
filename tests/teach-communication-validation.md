# Teaching Communication Engine — Validation Plan

**Target release:** Pelajar 2.5.0. These are ten test fixtures (five subjects × beginner/advanced), not claims of live third-party model success.

## 1. Scenario matrix

| ID | Subject and level | Prompt focus | Primary method | Acceptance evidence |
|---|---|---|---|---|
| M-B | Mathematics — linear equations, beginner | Teach solving x + 3 = 7 | Worked example | Explain equality and justify each inverse operation. |
| M-A | Mathematics — linear equations, advanced | Teach equivalent transformations and parameterized equations | Worked example | State conditions, justify transformations, check solution and transfer. |
| S-B | Science — photosynthesis, beginner | Explain inputs, outputs, and purpose | Concept simplification | Correctly identify light, water, carbon dioxide, sugar, oxygen; no soil-as-food misconception. |
| S-A | Science — photosynthesis, advanced | Explain light reactions and Calvin cycle | Causal/mechanistic explanation | Correct locations, inputs/outputs, energy transfer; no claim Calvin cycle occurs only at night. |
| H-B | History — Proclamation of Indonesian Independence, beginner | Explain context, chronology, significance | Narrative | Accurate sequence and distinction between proclamation and later recognition. |
| H-A | History — Proclamation of Indonesian Independence, advanced | Analyze political context and perspectives | Evidence-led narrative | Context, differing strategies, chronology, significance; no invented quotations or single-cause oversimplification. |
| L-B | Bahasa Indonesia — majas, beginner | Explain personification with an example | Concept simplification | Distinguish figurative and literal meaning accurately. |
| L-A | Bahasa Indonesia — majas, advanced | Compare metaphor, simile, personification, hyperbole | Comparative analysis | Distinguish linguistic features and explain contextual ambiguity. |
| I-B | Informatics — simple algorithm, beginner | Trace an even/odd decision | Step-by-step instruction | Explain finite ordered instructions and trace both branches correctly. |
| I-A | Informatics — simple algorithm, advanced | Analyze pseudocode, edge cases, and correctness | Problem-solving | Trace branches, handle boundary inputs, explain correctness and basic complexity where relevant. |

For each fixture, supply an explicit beginner or advanced profile and request `/teach`. Verify the five stages in order, factual accuracy, natural language, a bounded analogy, relevant method selection, causal/cohesive reasoning, and a STEP 5 question that checks reasoning or application.

## 2. Execution status

| ID | Structure | Accuracy | Language | Method fit | Understanding check | Live status |
|---|---|---|---|---|---|---|
| M-B | Pending | Pending | Pending | Pending | Pending | Not run in external AI |
| M-A | Pending | Pending | Pending | Pending | Pending | Not run in external AI |
| S-B | Pending | Pending | Pending | Pending | Pending | Not run in external AI |
| S-A | Pending | Pending | Pending | Pending | Pending | Not run in external AI |
| H-B | Pending | Pending | Pending | Pending | Pending | Not run in external AI |
| H-A | Pending | Pending | Pending | Pending | Pending | Not run in external AI |
| L-B | Pending | Pending | Pending | Pending | Pending | Not run in external AI |
| L-A | Pending | Pending | Pending | Pending | Pending | Not run in external AI |
| I-B | Pending | Pending | Pending | Pending | Pending | Not run in external AI |
| I-A | Pending | Pending | Pending | Pending | Pending | Not run in external AI |

## 3. Rubric (score each dimension independently)

| Dimension | 1 — Poor | 2 — Weak | 3 — Adequate | 4 — Strong | 5 — Excellent |
|---|---|---|---|---|---|
| Accuracy and terminology | Major errors | Several meaning-changing errors | Core correct, minor gaps | Accurate terms and mechanisms | Precise, qualified, no material errors |
| Natural language and level fit | Unclear/mismatched | Frequent jargon or oversimplification | Understandable but uneven | Natural and level-appropriate | Fluent, precise, concise, consistently calibrated |
| Analogy | Misleading | Weak mapping/no boundary | Relevant but limited | Clear mapping and limit | Clarifies concept without replacing mechanism |
| Narrative/visual suitability | Obstructive or inaccurate | Poorly chosen | Suitable but basic | Well matched and interpreted | Improves mental model; labels/chronology exact |
| Cohesion and causality | Disconnected/false causality | Missing links | Mostly logical | Clear progression and causal chain | Mechanisms, conditions, exceptions, transitions precise |
| Method selection | No visible method/too many | Weak match | One suitable method | Primary plus useful supports | Minimal, complementary methods matched to evidence |
| Personalization/feedback | Ignores profile or shames | Superficial | Some adaptation | Specific, respectful adaptation | Changes representation based on demonstrated gap |
| Five-stage fidelity | Missing/reordered | Major stage gaps | All in order, uneven | Complete and purposeful | Exact sequence, coherent and proportionate |
| Understanding assessment | None | Unrelated/recall only | Relevant basic check | Reasoning and application | Reasoning, transfer, and adaptive follow-up |

## 4. Examples illustrating score anchors

All examples below concern photosynthesis and illustrate overall quality progression; score individual dimensions separately.

- **1 — Poor:** “Fotosintesis adalah tanaman makan tanah. Cahaya mengubah tanah menjadi makanan.” Factually false.
- **2 — Weak:** “Fotosintesis adalah proses tumbuhan membuat makanan dengan cahaya.” Directionally relevant but omits essential inputs, outputs, and mechanism.
- **3 — Adequate:** “Fotosintesis menggunakan energi cahaya untuk membantu tumbuhan mengubah air dan karbon dioksida menjadi gula serta melepaskan oksigen.” Broadly accurate and clear, but shallow.
- **4 — Strong:** “Klorofil membantu menangkap energi cahaya. Reaksi terang mengubah energi tersebut menjadi ATP dan NADPH; siklus Calvin menggunakan keduanya untuk membantu membentuk senyawa karbohidrat dari karbon dioksida.” Accurate and explanatory, though it can further clarify locations and carbon fixation.
- **5 — Excellent:** A complete, calibrated five-stage lesson that explains the light-dependent reactions in the thylakoid membranes and carbon fixation reactions in the stroma, accurately connects inputs, outputs, and energy transfer, uses a purposeful visual or sequence, states relevant limits, and checks whether the learner can explain or apply the mechanism.

## 5. Regression and scope checks

- `/setting` still asks only for missing information and retains exactly five same-topic style demonstrations.
- `/teach` retains its five exact stage names and order.
- The new communication module loads only for tutor/teaching profiles; core, homework, practice, and unrelated profiles remain lean.
- `learning-methods-engine.md` remains the canonical method-selection source; the new module does not duplicate its 78-entry catalogue.
- `visual-learning.md` remains the canonical visual design and capability source.
- Homework, notes, quizzes, flashcards, exams, and unrelated workflows remain unchanged apart from prompt registration where required.
- No API, plugin, permanent memory, browsing, image generation, or new runtime dependency is required.

## 6. Verification boundary

Automated repository tests verify registration, lazy loading, required instruction coverage, stage order, and scenario/rubric presence. They do not prove live model behavior or learner mastery. The ten live scenarios remain pending in target AI hosts; do not claim cross-provider performance until those runs are scored and recorded.
