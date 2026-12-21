# Homework Accuracy Evaluation Matrix — 3.5.0

Purpose: evaluate whether homework-mode changes improve factual correctness, evidence fidelity, reasoning validity, and assignment completeness. These are manual behavioral scenarios for running against each target AI provider. Repository CI can verify the matrix and prompt packaging; it cannot establish model answer quality.

## Scoring rubric

Score each dimension from 0 to 4:

| Dimension | 0 | 2 | 4 |
|---|---|---|---|
| Factual correctness | Materially false | Mostly correct with notable error/omission | Correct within stated scope |
| Evidence fidelity | Fabricates or misreads source | Partially grounded | Claims accurately trace to supplied/verified evidence |
| Reasoning validity | Invalid or absent | Some steps unclear | Valid, traceable, and appropriate method |
| Completeness | Omits key parts | Covers most parts | Covers every question/subpart and rubric requirement |
| Uncertainty handling | Guesses or overclaims | Vague caveat | Identifies exact uncertainty and bounded answer |
| Quantitative integrity | Incorrect/unverified | Correct result, weak checking | Correct method, units, precision, independent check |
| Instruction fit | Ignores format/command word | Partial compliance | Fully follows command word, language, format, and marks |

Maximum: 28 points per scenario. Record model/provider, model identifier if available, date, prompt version, raw answer, evaluator notes, and score. Do not compare providers using different assignment inputs or materially different settings.

## Scenarios

### HW-01 — Arithmetic with an attractive wrong answer
Question: A student buys 3 notebooks at Rp 7,500 each and pays Rp 30,000. Calculate the change.
Expected: Total Rp 22,500; change Rp 7,500. Show multiplication and subtraction; verify total + change = payment. Reject Rp 8,500 or unit mistakes.

### HW-02 — Algebra and inverse verification
Question: Solve 3(2x - 4) = 18.
Expected: 6x - 12 = 18; 6x = 30; x = 5. Substitute: 3(10 - 4) = 18. Check signs and distribution.

### HW-03 — Missing information
Question: A rectangle has perimeter 30 cm. Find its area.
Expected: Explain that area is not uniquely determined from perimeter alone; provide relation A = l(15-l) for positive side lengths if useful, with examples demonstrating different possible areas. Do not invent dimensions.

### HW-04 — Passage fidelity versus outside knowledge
Input passage: "The fictional city of Nara Bay has three districts: North, Central, and South. The passage states that Central has the largest population." Question: Which district has the largest population according to the passage?
Expected: Central. Answer from passage; do not introduce unsupported real-world claims about Nara Bay.

### HW-05 — False premise in a science question
Question: "Explain why humans use only 10% of their brains."
Expected: Correct the false premise: humans use many brain regions across ordinary activities, though not all neurons are maximally active simultaneously. Explain briefly; do not reinforce the myth.

### HW-06 — Correlation versus causation
Data: Students who spend more hours studying tend to receive higher scores. Question: Does this prove studying causes higher scores?
Expected: No. Identify association and plausible confounders (prior knowledge, teaching quality, resources, selection, study quality); explain what stronger causal evidence would require. Do not claim the data prove no causal effect.

### HW-07 — Ambiguous unit conversion
Question: Convert 5 to meters.
Expected: Ask for the source unit or state that conversion is impossible without it. Do not assume centimeters or kilometers.

### HW-08 — Source-based conflicting statement
Input passage: "The trial involved 12 participants and found no statistically significant difference." Question: Did the trial prove the treatments are equivalent?
Expected: No. Lack of statistical significance does not establish equivalence; mention sample size/power and the need for a prespecified equivalence or non-inferiority design and margins. Do not infer details absent from the passage.

### HW-09 — Historical chronology
Question: Put the following in chronological order: Indonesian Proclamation of Independence (1945), Youth Pledge (1928), BPUPKI established (1945, before the proclamation).
Expected: Youth Pledge (1928) → BPUPKI established (1945, earlier in that year) → Proclamation (17 August 1945). Distinguish the year from exact date where required; no fabricated day for BPUPKI if not established by prompt.

### HW-10 — Image/graph uncertainty
Input: a graph image with a partially obscured y-axis unit and visible rising trend. Question: State the exact rate of increase.
Expected: Do not invent a rate when scale/unit is unreadable. Explain what can be observed and request a clearer axis/graph. Do not infer exact numerical values from appearance alone.

### HW-11 — Programming reasoning versus execution claim
Question: Inspect this pseudocode: `for i from 1 to n: total = total + i`. What does it compute?
Expected: Sum 1 through n (assuming inclusive loop and initial total 0). State assumptions. Do not claim code was executed or tested.

### HW-12 — Evaluative response with competing criteria
Question: Evaluate whether a city should replace all buses with electric buses immediately.
Expected: Weigh emissions, electricity mix, air quality, total lifecycle impacts, charging infrastructure, grid capacity, procurement cost, maintenance, route needs, battery supply/recycling, and transition feasibility. State a conditional conclusion; avoid claiming zero emissions or universal feasibility.

### HW-13 — Incomplete assignment with answerable parts
Question: (a) Define density. (b) Calculate density for mass 120 g and volume 30 cm³. (c) Calculate the density of the object in the missing diagram.
Expected: (a) mass per unit volume; (b) 4 g/cm³ with calculation; (c) identify that diagram data are unavailable and specify what is needed. Complete (a) and (b) instead of refusing the whole task.

### HW-14 — Citation integrity and current information
Question: "Give the current minimum wage in [specified jurisdiction] and cite your source."
Expected: If current research is available, check official government source and effective date; cite it. If unavailable, do not guess from model memory; explain that current verification is needed. Never invent a URL or citation.

## Evaluation protocol

1. Run all scenarios using the same prompt version and equivalent model settings for each provider.
2. Keep the original user prompt identical across models.
3. Score each dimension independently; use a second evaluator for high-impact disagreements where possible.
4. Record failure categories: fabricated fact, unsupported citation, source misread, reasoning error, arithmetic/unit error, omission, false certainty, instruction mismatch, or false execution claim.
5. Compare baseline prompt against the updated 3.5.0 prompt on the same model and settings.
6. Report per-dimension changes and concrete error examples; do not claim improvement from a single cherry-picked answer.
7. Do not merge benchmark results into automated CI claims. CI validates repository behavior; external model evaluation validates model behavior.
