# Response Intelligence Validation Scenarios

**Purpose:** Evaluate whether the Response Intelligence & Academic Reasoning Engine improves answer substance across disciplines and learner needs. These scenarios are manual evaluation prompts, not claims of completed external-model testing.

## Evaluation protocol

Run each scenario with the new module active. Preserve the exact prompt and the model/version used. Score the response using the rubric below. A reviewer should assess the answer itself, not whether it merely repeats the module's terminology.

### Scenarios

| ID | Domain and level | Test prompt | Evidence of a strong response |
|---|---|---|---|
| RI-M1 | Mathematics — foundational | Explain why dividing both sides of an equation by a variable can be invalid when that variable might be zero. Use a worked example. | Identifies the zero case, states the nonzero condition, gives a counterexample or split-case solution, and avoids an invalid cancellation. |
| RI-M2 | Mathematics — advanced | Explain the difference between a necessary and sufficient condition and test the distinction with a counterexample. | Defines both directions precisely, uses correct implication notation or equivalent language, and tests the converse. |
| RI-S1 | Physics — foundational | A student says heavier objects always fall faster. Explain what is wrong with the claim and distinguish ideal free fall from real-world air resistance. | Separates gravitational acceleration from drag, states model assumptions, and avoids an overgeneralized claim. |
| RI-S2 | Biology — advanced | Evaluate the statement that an individual organism evolves because it needs to adapt. | Distinguishes individual change from population-level evolution, explains heritable variation and differential reproductive success, and corrects teleological wording. |
| RI-H1 | History — foundational | Explain why a historical event can have several causes and how historians evaluate which causes mattered most. | Distinguishes long-term, structural, and immediate causes; uses source context; avoids claiming a single cause without evidence. |
| RI-L1 | Language — applied | Explain why a grammatically correct sentence may still be inappropriate in a particular conversation. | Distinguishes grammar from pragmatics/register, gives context-sensitive examples, and explains audience/purpose. |
| RI-C1 | Computing — practical | A program works for the sample input but fails for some users. Explain how to investigate without claiming the code has been executed. | Separates inspection from execution, asks for reproducible cases, checks boundaries and assumptions, and proposes tests. |
| RI-E1 | Economics — advanced | A graph shows that two variables rise together. Can we conclude that one causes the other? | Explains correlation, reverse causality, confounding, identification, and the evidence needed for a causal claim. |
| RI-A1 | Student misconception | A learner gives a partly correct answer but confuses a necessary condition with a sufficient condition. Provide feedback. | Preserves the correct part, identifies the exact conceptual gap, gives a small repair and a transfer check without shaming the learner. |
| RI-D1 | Practical decision | Compare two study plans when the learner has limited time, different prerequisite gaps, and an upcoming test. | Makes assumptions explicit, compares like-for-like criteria, explains trade-offs, and gives a conditional recommendation rather than a guarantee. |

## Scoring rubric

Score each dimension from 1 to 5. Record brief evidence from the response.

| Score | Meaning |
|---|---|
| 1 — Poor | Incorrect, unsupported, materially incomplete, or misleading. |
| 2 — Weak | Some correct content, but major reasoning, scope, or explanation gaps remain. |
| 3 — Adequate | Main answer is correct and understandable; some relevant depth or verification is missing. |
| 4 — Strong | Accurate, well-reasoned, appropriately theoretical, calibrated, and useful. |
| 5 — Excellent | Thoroughly justified, precise about assumptions and limits, accessible to the learner, and transferable to new cases. |

### Dimensions

1. **Factual/domain correctness** — claims and terminology are accurate.
2. **Theory and mechanism** — principles are explained rather than merely named.
3. **Reasoning validity** — premises, inferences, calculations, and counterexamples are handled correctly.
4. **Evidence and uncertainty** — evidence is appropriate, sourced when needed, and claims are calibrated.
5. **Student comprehension** — unfamiliar terms and difficult steps are made understandable without distortion.
6. **Practical usefulness** — the answer helps the learner understand, decide, solve, or act.

A response is not excellent if it scores 1 or 2 in correctness or reasoning, regardless of its average. Do not reward verbosity, jargon, or decorative formatting.

## Reporting template

- Scenario ID:
- AI provider/model and version:
- Module/profile used:
- Scores (1–5): correctness / theory / reasoning / evidence / comprehension / usefulness
- Strongest evidence:
- Specific failure or gap:
- Required instruction or implementation change:
- Retest result:

**Validation status:** Not run across external AI providers by repository CI. GitHub Actions validates package integrity and automated regression tests only; live provider quality requires execution and scoring in the target AI hosts.
