# Adaptive AI Intelligence Ecosystem — Validation Matrix

Version: 4.0.0

Automated tests validate deterministic schema handling, capability filtering, scoring, cold-start behavior, and local history management. They do not prove AI model quality or strategy effectiveness.

| ID | Scenario | Expected result |
|---|---|---|
| AIE-01 | Valid task and candidate list | Accepts task descriptor. |
| AIE-02 | Missing required host capability | Excludes incompatible strategies. |
| AIE-03 | No compatible strategy | Returns blocked with missing capabilities. |
| AIE-21 | Task-required capability is missing | Blocks even when a weaker fallback candidate exists. |
| AIE-22 | High or critical risk | Raises the minimum evidence threshold proportionally. |
| AIE-23 | Invalid risk level | Rejects malformed task descriptor. |
| AIE-04 | No history | Uses cold-start fallback and discloses it. |
| AIE-05 | Fewer than minimum verified records | Historical scores do not control selection. |
| AIE-06 | Sufficient verified records | Selects highest conservative estimate among compatible strategies. |
| AIE-07 | Wrong task category | Does not reuse unrelated history. |
| AIE-08 | Failed or unverified records | Excludes them from recommendation scoring. |
| AIE-09 | Invalid score or boolean score | Rejects malformed evaluation. |
| AIE-10 | Duplicate strategy identifiers | Rejects ambiguous candidate set. |
| AIE-11 | Repeated explicit records | Preserves record-level provenance; report sample count transparently. |
| AIE-12 | Record CLI | Appends one validated result to local history. |
| AIE-13 | Report CLI | Reports means, sample sizes, and excluded records. |
| AIE-14 | Malformed history | Fails closed with a useful error. |
| AIE-15 | Model/provider name implies a capability | No capability is inferred; only declared lists are used. |
| AIE-16 | No provider credentials/network | All commands still operate offline. |
| AIE-17 | Sensitive content in notes | Documentation instructs minimal, non-sensitive metadata only. |
| AIE-18 | Small sample with high score | Prior shrinkage and minimum sample gate prevent premature preference. |
| AIE-19 | Task category drift | Only exact task_type matches contribute. |
| AIE-20 | External behavioral benchmark not run | Report explicitly distinguishes package tests from live model evaluation. |

## Controlled evaluation protocol

Compare candidate strategies on the same task set, source material, capability conditions, and rubric. Record every run, including failures. Use at least three verified observations per strategy and task category before evidence-informed selection; increase this threshold for high-impact tasks. Report the raw score dimensions, sample sizes, excluded records, and uncertainty. Avoid tuning and evaluating on the same small task set. Keep a baseline strategy and inspect regressions before changing defaults.

Scoring weights: correctness 35%, completeness 20%, evidence quality 20%, constraint adherence 15%, uncertainty calibration 10%. Scores are evaluator-supplied judgments, not objective truth. The offline utility cannot authenticate evaluators or verify task outcomes.
