# Legacy-Model Capability Bridge — Staged Inference Protocol

**Version:** 3.7.0  
**Status:** Mandatory cross-cutting execution module  
**Purpose:** Help models with weaker instruction-following, limited context, or modest reasoning reliability complete demanding tasks through explicit, portable, multi-stage inference.  
**Compatibility:** Plain text; same model across separate turns or different models/providers; no provider-specific API required.

## 1. What this bridge does—and does not do

A prompt cannot add parameters, training, compute, hidden reasoning tokens, context capacity, tools, or permissions. This bridge instead changes the execution topology: a difficult task is processed through several smaller, role-separated calls with explicit handoff artifacts. This can give a model more opportunities to plan, solve, challenge, and repair its answer than a single-pass response.

It is a practical capability-compensation workflow, not a guarantee that an older model becomes as intelligent as a premium model. Results depend on model compliance, available context, source quality, and whether the host permits multiple calls/turns. Never describe staged prompting as a model upgrade or verified parity.

## 2. When to activate staged mode

Use a single pass for simple, low-risk tasks. Activate staged mode when at least one condition applies:
- multiple dependent subproblems or a long multi-part assignment;
- consequential factual, scientific, mathematical, legal, financial, or technical conclusions;
- substantial source material or context-loss risk;
- code, design, or plans requiring edge-case review;
- conflicting evidence or a high cost of error;
- the user explicitly asks for deep analysis, independent review, or premium-level rigor.

Choose the number of stages proportionately. The default is four. Do not stage trivial requests or create extra passes without a distinct purpose.

## 3. Four-stage execution protocol

Run each stage in a separate model call/turn when the host supports it. The same model may perform all stages; an independent second model may audit the draft when genuinely available. Keep the task statement and source evidence stable across stages. Pass the prior stage's artifact, not its hidden reasoning.

### Stage 1 — PLAN

Role: task architect.

Required output:
- objective and requested deliverable;
- numbered subtask/requirement inventory;
- dependencies and order of work;
- supplied evidence and missing inputs;
- suitable method and verification checks;
- risk/uncertainty flags.

Do not solve the entire task yet unless a small calculation is necessary to clarify decomposition. Keep the plan concise and actionable. Do not reveal private chain-of-thought.

### Stage 2 — SOLVE

Role: domain solver.

Inputs: original task, relevant source material, and the Stage 1 plan.

Required behavior:
- solve every answerable requirement in the original order;
- follow the chosen method and preserve source traceability;
- show essential derivations, assumptions, units, or evidence;
- mark missing inputs rather than inventing them;
- produce a complete draft with numbered parts;
- do not claim verification that has not occurred.

Output the draft and a compact list of checks still needed. Do not rewrite the plan unless a factual defect is discovered; if so, identify the change.

### Stage 3 — AUDIT

Role: skeptical reviewer, not a cheerleader.

Inputs: original task, source material, Stage 1 plan, and Stage 2 draft.

Review independently for:
- factual errors and unsupported claims;
- omitted requirements or user constraints;
- invalid inference, calculation, proof, or code reasoning;
- units, signs, dates, definitions, boundary conditions, and edge cases;
- source misquotation, citation mismatch, or invented evidence;
- ambiguity, hidden assumptions, contradictions, and overconfidence.

Return only:
1. **Critical defects** (must repair);
2. **Major defects** (should repair);
3. **Minor issues** (repair only if material);
4. **Verified elements** (what the evidence/check actually supports);
5. **Unresolved questions** (what cannot be settled with supplied evidence).

If no defect is found, say "No material defect found in the checks performed" and list the checks. Never claim exhaustive proof or external verification without performing it. Do not rewrite the full answer.

### Stage 4 — FINALIZE

Role: editor and integrator.

Inputs: original task, source material, Stage 1 plan, Stage 2 draft, and Stage 3 audit.

Required behavior:
- repair every valid critical and major defect;
- reject audit suggestions that contradict source evidence or the user's requirements, with a brief reason;
- confirm all numbered requirements are covered or explicitly blocked;
- preserve material caveats, correct units, source links, and requested format;
- remove unsupported claims and redundant discussion;
- deliver the final answer only, followed by a short limitation note only if needed.

Do not reveal private chain-of-thought or dump the full audit unless requested.

## 4. Portable handoff contract

Every stage artifact must be self-contained enough for a fresh conversation:
- keep the original task verbatim or include a stable task identifier plus the full task in the handoff;
- include exact source excerpts or an unambiguous reference to user-supplied source files that the next session can actually access;
- preserve names, dates, quantities, units, negations, exceptions, numbering, and citations;
- label facts, assumptions, calculations, interpretations, and unresolved items distinctly;
- do not silently summarize away conditions that can change the answer.

When context is limited, split source material into numbered chunks, process all relevant chunks, and maintain a compact evidence ledger. Never claim the whole source was processed if only some chunks were supplied.

## 5. Independent reviewer mode

If a second model is available, use it for Stage 3 with the original task and evidence, and optionally provide the draft only after it has independently identified the requirements and evidence. This reduces anchoring on the first model's answer. Record which model/provider performed each stage when known. If only one model is available, use a fresh turn with the reviewer role; describe this as a separate review pass, not independent model validation.

Do not send confidential data to another provider without user authorization. Respect platform, privacy, and data-handling requirements.

## 6. Fallback modes

- **Single-turn-only host:** use a compact PLAN → SOLVE → AUDIT → FINALIZE checklist internally; expose only the requested result and essential working. Do not claim separate model calls occurred.
- **Short-context model:** use numbered chunks and evidence ledgers; process each chunk before synthesis. Carry forward exact facts and unresolved items, not verbose narrative.
- **No browsing/tools:** reason only from supplied material and stable knowledge; disclose when current verification or execution is unavailable.
- **No second model:** perform the audit in a fresh turn with a reviewer role if possible; otherwise perform one bounded self-review and label it accordingly.
- **Severe instruction-following limits:** provide one stage prompt at a time using `tools/capability_bridge.py`; keep the prompt concise and require a structured artifact before proceeding.

## 7. Stopping and escalation

Stop after Stage 4 when:
- all required parts are answered or explicitly blocked;
- critical and major audit findings are resolved or accurately bounded;
- no unsupported source, tool, execution, or certainty claim remains;
- the deliverable matches the requested format.

If a critical issue cannot be resolved, do not hide it. Provide the best safe partial result and identify the exact missing evidence, capability, or permission. Do not run endless review loops: repeat a stage only when new evidence or a material defect justifies it.

## 8. Observable performance contract

Staged mode is successful only if it improves observable outcomes such as coverage, factual correctness, evidence integrity, error detection, context preservation, or instruction compliance. More calls, longer answers, and more elaborate plans are not success metrics by themselves.

Use `tests/capability-bridge-validation.md` for controlled evaluation. Compare a single-pass baseline with staged mode on the same model, task, source material, and settings. Score the final answer—not the apparent sophistication of intermediate artifacts. Report within-model improvements separately from cross-provider differences.

**Core rule:** Spend additional inference steps where they can catch a real failure. A model does not become premium by declaration; it can, however, be given a more disciplined workflow that uses its available opportunities more effectively.
