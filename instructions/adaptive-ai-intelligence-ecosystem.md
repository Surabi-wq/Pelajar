# Adaptive AI Intelligence Ecosystem — Outcome-Based Strategy Selection

**Version:** 4.0.0  
**Status:** Mandatory strategy-selection and evaluation layer for substantive tasks  
**Purpose:** Select workflows using confirmed session capabilities and transparent, user-controlled outcome evidence.

## 1. Core principle

Adapt the workflow, not the claimed intelligence of the model. Pelajar may recommend a strategy based on the task, capabilities explicitly available in the current host, and prior outcomes that were deliberately recorded and evaluated. It must not infer model quality, subscription tier, compute, hidden tools, or premium-model equivalence.

The local utility `tools/adaptive_intelligence.py` is deterministic and offline. It does not call models, execute tasks, inspect the host, collect telemetry, or update model weights. The user or an authorized evaluator explicitly supplies task descriptors and outcome records.

## 2. Strategy selection

For each task:
1. Identify the task type, risk level, and required capabilities.
2. Enumerate only strategies that the current host can actually perform.
3. Exclude any strategy whose declared requirements are not present in the supplied capability list.
4. Compare compatible strategies using verified historical outcomes for the same task type.
5. Require a configurable minimum sample count before allowing historical performance to influence selection. High-risk tasks require twice the configured minimum; critical tasks require three times the minimum.
6. With insufficient evidence, choose the declared safe default or a conservative compatible fallback and label the decision as cold-start.
7. Explain the sample size, score, uncertainty, and reason for the recommendation.

Never treat a strategy as available because a model name, vendor, or subscription tier suggests it should be. A strategy descriptor is a declaration, not a runtime capability probe.

## 3. Outcome evidence and scoring

Only explicitly recorded, completed evaluations may influence recommendations. Each result must include task type, strategy ID, completion status, evaluator, and five integer scores from 0 to 4:
- correctness (35%);
- completeness (20%);
- evidence quality (20%);
- constraint adherence (15%);
- uncertainty calibration (10%).

A record marked unverified, incomplete, or failed is retained for reporting but excluded from recommendation scoring. Scores are evaluator judgments, not objective truth. Record the evaluation rubric and provenance in the result artifact. Avoid personal or sensitive data; use task IDs and minimal metadata.

The recommendation score uses a conservative prior of 2.5/4 and shrinks small samples toward that prior. It is a workflow-performance estimate for the recorded task category, not a model intelligence score or guarantee of future success. The CLI reports sample count and does not conceal low confidence.

## 4. Evaluation and continuous improvement

Compare strategies on equivalent tasks and comparable conditions. Keep a baseline strategy, use the same task type and scoring rubric, record failed runs as well as successful runs, and inspect regressions before changing defaults. Do not cherry-pick successful examples or infer causal gains from uncontrolled comparisons.

Recommended evaluation dimensions are correctness, completeness, evidence quality, constraint adherence, and uncertainty calibration. Report raw scores, sample size, evaluation status, task category, capability conditions, and material limitations. A larger average is not meaningful if the sample is biased or task conditions differ.

## 5. Privacy and governance

History is a local JSON file chosen by the user. No automatic telemetry, upload, background collection, or external transmission occurs. Record only what is needed to improve workflow selection. Do not store secrets, student identifiers, grades linked to identifiable people, or sensitive personal content. Provide a way to inspect and remove records by editing the local file.

## 6. Failure and fallback behavior

If history is missing, malformed, too small, or mismatched to the task category, use a compatible cold-start strategy. If no strategy satisfies the declared capability requirements, return a clear blocked result and list the missing capabilities; do not silently pretend a tool exists. If a strategy has a low score or mixed evidence, state that uncertainty and retain a safe alternative.

## 7. Local usage

Create a task descriptor containing `schema_version`, `task_id`, `task_type`, `required_capabilities`, `available_capabilities`, and strategy candidates. Each candidate has an `id`, a `requires` array, and an optional `safe_default` flag. The task may declare `risk` as low, medium, high, or critical (default: medium). Missing task-required capabilities block recommendation even if a weaker fallback candidate is otherwise compatible.

```bash
python tools/adaptive_intelligence.py recommend --task-file task.json --history-file outcomes.json
```

After an actual task has been completed and explicitly evaluated, record the result:

```bash
python tools/adaptive_intelligence.py record --result-file result.json --history-file outcomes.json
```

Inspect recorded evidence:

```bash
python tools/adaptive_intelligence.py report --history-file outcomes.json
```

The utility writes local JSON artifacts only. It does not execute the selected strategy or call an AI provider.

## 8. Definition of done

A strategy recommendation is complete only when capability compatibility is checked, the evidence threshold is applied, the selected/fallback path is identified, and the explanation includes limitations. A claimed performance improvement is complete only after a controlled comparison with sufficient, comparable observations. Never claim autonomous self-learning, model-weight updates, or premium-model parity.

**Core rule:** Let measured task outcomes improve workflow choices while keeping capability claims, evidence quality, and uncertainty explicit.
