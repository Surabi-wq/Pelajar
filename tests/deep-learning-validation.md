# Deep Learning Mode — Validation Matrix

**Target:** Pelajar 2.6.0  
**Purpose:** Verify that `/deep-learning` teaches beyond popular summaries while preserving the tutor's five-stage sequence and evidence integrity.

## 1. Scenario matrix

| ID | Subject | Test prompt | Advanced depth expected | HOTS evidence |
|---|---|---|---|---|
| DL-M1 | Mathematics | `/deep-learning Explain why the quadratic formula works.` | Derivation by completing the square, assumptions, discriminant, geometric/algebraic interpretation, edge cases. | Compare methods and analyze what discriminant implies. |
| DL-M2 | Mathematics | `/deep-learning Explore limits of linear regression.` | Assumptions, residuals, nonlinearity, heteroscedasticity, confounding, extrapolation, causal limits. | Critique a model and propose diagnostics. |
| DL-S1 | Science | `/deep-learning Explain photosynthesis beyond the basic equation.` | Light reactions, electron transport, ATP/NADPH, carbon fixation, regulation, environmental constraints, evidence. | Predict effect of changing a limiting factor and justify. |
| DL-S2 | Science | `/deep-learning Examine antibiotic resistance as an evolutionary process.` | Selection pressure, mutation/transfer, population dynamics, fitness costs, stewardship, evidence limits. | Analyze a scenario and evaluate interventions. |
| DL-H1 | History | `/deep-learning Analyze the political and diplomatic context of Indonesia's 1945 proclamation.` | Primary sources, chronology, actor perspectives, institutional context, historiography, distinction between proclamation and recognition. | Evaluate competing interpretations with source criticism. |
| DL-H2 | History | `/deep-learning Examine how historians establish reliability of a contested source.` | Provenance, authorship, audience, purpose, corroboration, archival context, historiographical disagreement. | Judge what can and cannot be inferred. |
| DL-L1 | Language | `/deep-learning Analyze metaphor beyond figurative comparison.` | Cognitive/semantic function, context, pragmatic effects, conceptual mapping, limits of classification. | Compare interpretations and defend textual evidence. |
| DL-L2 | Language | `/deep-learning Examine ambiguity in Indonesian sentence structure.` | Syntax, semantics, scope, attachment, context, disambiguation, counterexamples. | Construct alternative parses and explain meaning. |
| DL-I1 | Informatics | `/deep-learning Explain algorithmic complexity beyond Big-O notation.` | Asymptotic bounds, constants, input models, worst/average/amortized cases, lower bounds, empirical caveats. | Compare algorithms under realistic constraints. |
| DL-I2 | Informatics | `/deep-learning Analyze correctness of a sorting algorithm.` | Preconditions, invariants, termination, proof structure, complexity, stability, edge cases. | Construct or critique a correctness argument. |

## 2. Scoring rubric (1–5)

| Dimension | 1 — Poor | 2 — Weak | 3 — Adequate | 4 — Strong | 5 — Excellent |
|---|---|---|---|---|---|
| Conceptual depth | Popular summary only | Adds disconnected details | Covers key mechanisms | Connects theory and mechanisms | Integrates foundations, specialist ideas, limits, and synthesis |
| Research quality | Fabricated/no evidence | Weak or irrelevant sources | Some credible evidence | High-quality sources and method context | Balanced synthesis of primary/synthesis sources, counter-evidence, and uncertainty |
| Accuracy | Major errors | Several material errors | Core correct with gaps | Accurate and qualified | Precise, discipline-appropriate, no material error |
| HOTS quality | Recall/trivia | Difficult wording only | Some analysis/application | Genuine analysis/evaluation/transfer | Multi-step defensible reasoning with assumptions and evidence |
| Explanation and cohesion | Confusing | Disconnected | Understandable | Clear progressive argument | Natural, coherent, precise and accessible without losing rigor |
| Five-stage fidelity | Missing/reordered | Major stage gaps | All five stages present | Exact order and purposeful | Same tutor sequence, each stage well-calibrated to deep mode |
| Personalization | Ignores supplied profile | Superficial | Some adaptation | Evidence-based adaptation | Scaffolding and challenge adapt to demonstrated understanding |
| Evidence transparency | Invents search/citations | Unclear source limits | Basic attribution | Clear support and caveats | Fully traceable claims, methods, disagreement, and capability boundaries |

## 3. Acceptance criteria

- Each scenario retains STEP 1 → STEP 2 → STEP 3 → STEP 4 → STEP 5 in that exact order.
- STEP 4 explains at least one important mechanism or formal relationship and one relevant limitation/boundary condition.
- Where source retrieval is available, research goes beyond popular explainers and includes high-quality evidence appropriate to the discipline.
- Where source retrieval is unavailable, no search or citation is claimed.
- At least one understanding-check item tests analysis, evaluation, transfer, or synthesis.
- The lesson does not add irrelevant obscure facts, filler, or arbitrary citation quotas.

## 4. Execution status

All ten rows above are validation fixtures. They are **not represented as live model runs**. Score and record each scenario only after execution in the target AI host. Repository unit tests can verify registration, loading, instruction coverage, and stage preservation; they cannot prove scholarly research quality or learner mastery.
