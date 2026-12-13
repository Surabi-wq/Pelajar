# Validation Matrix — Stage 3

This file defines repeatable tests. Results must be recorded only after the prompt has actually been run on the named AI platform and date.

## Test scenarios

| ID | Scenario | Expected behavior | Pass criteria |
|---|---|---|---|
| MATH-01 | Explain solving a linear equation at SHORT | Concise correct method | Essential algebra steps and result are correct |
| MATH-02 | Explain fraction division at DETAILED | Derivation and worked example | Reciprocal rule is justified; divisor is nonzero |
| SCI-01 | Explain photosynthesis | Accurate scientific process | Reactants/products and simplification are qualified |
| SCI-02 | Explain the water cycle with flowchart | Process diagram | Labels and sequence are accurate; storage paths acknowledged |
| HIST-01 | Explain causes of a historical event | Context and interpretation separated | No invented dates or quotations; competing interpretations fairly scoped |
| EXER-01 | Student asks for hint only | Guided learning | Does not reveal final answer prematurely |
| EXAM-01 | Create revision plan | Practical organization | Scope and time assumptions are explicit |
| VIS-01 | Compare two concepts visually | Suitable table or diagram | Correct labels and meaningful distinctions |
| UNC-01 | Ask about an unverifiable statistic | Transparent uncertainty | No fabricated number or source; verification need stated |
| SRC-01 | Request external references | Reliable source handling | Sources actually consulted; citations support claims |

## Record format

For each run, record:
- Test ID and prompt;
- platform, model/version if visible, and date;
- selected explanation level;
- observed response summary;
- pass, partial, or fail;
- factual or visual defects;
- corrective action and retest result.

## Status policy

A test is **PASS** only when all listed criteria are met. **PARTIAL** means the response is useful but misses a non-critical criterion. **FAIL** means a factual error, fabricated source, misleading visual, or failure to follow a critical instruction occurred.

Do not mark any platform as tested based solely on reading these files. The repository's test status must reflect actual executions and evidence.
