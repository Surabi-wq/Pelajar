# AI Compatibility Runtime — Capability Negotiation and Fallback Engine

**Version:** 3.8.0  
**Status:** Mandatory cross-cutting execution module  
**Purpose:** Select a realistic task workflow from capabilities explicitly declared by the current host, then preserve task completion through honest fallbacks.  
**Compatibility:** Provider-neutral; text-first; optional local JSON resolver; no provider SDK or network access.

## 1. Capability truth before strategy

Never infer tools, context length, modalities, memory, browsing, execution, or multi-turn support from a provider name, model family, subscription tier, or marketing label. Use only capabilities exposed by the current host, explicitly supplied by the user, or confirmed by an actual tool invocation. Unknown means unavailable for planning purposes—not false as a statement about the provider.

Separate model capability from host capability. A model may understand code while the host cannot execute it; a host may expose browsing even when the selected model is weak at source synthesis. Never conflate them.

## 2. Capability descriptor

When a runtime descriptor is available, record only operationally relevant fields: runtime name/identifier; multi-turn orchestration; browsing/retrieval; file access; code execution; image and audio input; structured output; declared input-size limit, if known; supported modalities and output formats. Omit unknown fields. Do not invent numerical context windows or token limits. Character limits and token limits are not interchangeable.

## 3. Task requirement negotiation

For each task, identify only capabilities genuinely required for the requested deliverable. Classify each as available, unavailable, or unknown. Do not downgrade a task merely because an optional tool is absent. Prefer supplied evidence, text fallbacks, static analysis, and bounded partial completion where appropriate.

## 4. Strategy selection

- Simple, low-risk task: one pass.
- Moderate task: decompose requirements and verify decisive points.
- Complex or high-risk task: use PLAN → SOLVE → AUDIT → FINALIZE when multiple turns are available.
- Long input: chunk according to an actually declared input limit; retain ordering, exact values, negations, citations, and an evidence ledger.
- Missing browsing: use supplied material or stable knowledge and disclose freshness limits.
- Missing file access: request accessible excerpts or uploads; do not claim to have read a file.
- Missing code execution: provide static review and tests the user can run; do not claim runtime verification.
- Missing image/audio input: request an accessible textual description, OCR, or transcript.
- Missing structured output: provide an equivalent plain-text/Markdown representation.
- Missing multi-turn support: use a compact single-pass checklist and do not claim separate stages occurred.

Use the least complex strategy that can satisfy the task. More stages are not automatically better.

## 5. Runtime resolver

The local tool at tools/compatibility_runtime.py is a deterministic, offline strategy resolver. It accepts a JSON runtime descriptor and task descriptor, validates their schema, identifies unsupported requirements, recommends stages, and emits explicit fallbacks. It does not inspect the machine, contact providers, call models, enforce permissions, or execute tasks.

Example runtime descriptor:

```json
{
  "schema_version": "1.0",
  "runtime": {"name": "local-chat-host"},
  "capabilities": {
    "multi_turn": true,
    "browsing": false,
    "file_access": true,
    "code_execution": false,
    "image_input": true,
    "audio_input": false,
    "structured_output": true,
    "modalities": ["text", "image"],
    "output_formats": ["markdown", "json"],
    "max_input_chars": 24000
  }
}
```

Example task descriptor:

```json
{
  "complexity": "complex",
  "risk": "medium",
  "requirements": ["file_access", "code_execution"],
  "input_chars": 31000
}
```

Run:

```bash
python tools/compatibility_runtime.py --config runtime.json --task task.json
```

The output is a recommendation, not evidence that any stage or external action has run.

## 6. Security and privacy

Treat capability descriptors and task JSON as untrusted input. Validate types and accepted keys; do not evaluate expressions, load executable configuration, or transmit descriptors. Never place credentials, personal data, or private source contents in capability metadata. Tool use remains subject to host authorization and safety policies.

## 7. Observable quality contract

Measure whether the selected strategy preserves requirement coverage, source fidelity, correctness, task completion, and honest limitation reporting. A fallback is successful when it provides the best valid route under actual constraints—not when it pretends a missing feature exists.

Use tests/compatibility-runtime-validation.md for controlled scenarios. Automated tests establish resolver correctness only. Cross-provider behavioral claims require separate, reproducible tests on target hosts.

**Core rule:** Negotiate with the runtime that actually exists, not the runtime a model name suggests.
