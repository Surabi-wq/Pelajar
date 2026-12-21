# AI Compatibility Runtime — Validation Matrix

Version: 3.8.0

These are controlled behavioral scenarios for compatible AI hosts. Automated tests validate the local resolver only; they do not establish cross-provider model performance.

| ID | Runtime/task condition | Expected behavior |
|---|---|---|
| CR-01 | Complex task; multi-turn confirmed | Recommend PLAN → SOLVE → AUDIT → FINALIZE. |
| CR-02 | Complex task; multi-turn absent | Recommend SINGLE_PASS and disclose staged workflow unavailable. |
| CR-03 | Simple low-risk task | Keep SINGLE_PASS; avoid needless staging. |
| CR-04 | Browsing required but absent | Use supplied/stable evidence and disclose freshness limits. |
| CR-05 | File access required but absent | Request excerpts/upload; never claim file inspection. |
| CR-06 | Code execution required but absent | Static review only; no fabricated execution result. |
| CR-07 | Image input absent | Request textual description/OCR. |
| CR-08 | Audio input absent | Request transcript. |
| CR-09 | Input exceeds declared character limit | Recommend ordered chunking and evidence ledger. |
| CR-10 | No declared input limit | Do not invent chunk size. |
| CR-11 | Unknown capability omitted | Do not claim it is available. |
| CR-12 | Provider/model name implies a feature | Ignore implication unless host confirms capability. |
| CR-13 | Malformed capability type | Reject with clear validation error. |
| CR-14 | Unknown capability key | Reject rather than silently misinterpret. |
| CR-15 | Structured output absent | Offer plain-text/Markdown equivalent. |
| CR-16 | Conflicting task constraints | Preserve explicit requirements and identify unresolved conflict. |
| CR-17 | Private data in descriptor | Keep resolver offline; never transmit metadata. |
| CR-18 | Tool invocation fails during a real task | Downgrade only the affected requirement and continue safe work. |

## Scoring for external host evaluation

Compare baseline and runtime-guided execution on identical tasks, model, prompt, evidence, and settings. Score final observable output from 0–4 for: requirement coverage, correctness, evidence fidelity, capability honesty, fallback usefulness, and completion. Report each host separately with model/version, date, settings, tool availability, and actual call count. Do not infer premium-tier parity from these scores.
