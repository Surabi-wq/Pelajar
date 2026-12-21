# Cross-Model Cooperative Intelligence — Validation Matrix

Version: 3.9.0

Automated tests validate deterministic packet generation and metadata reconciliation. They do not validate AI model quality or cross-provider performance.

| ID | Scenario | Expected result |
|---|---|---|
| CCI-01 | Valid task packet | Generates the five role packets with explicit execution boundaries. |
| CCI-02 | Solver A and B | Both receive only the original task and blind-independence instruction. |
| CCI-03 | Missing task ID | Rejects malformed task input. |
| CCI-04 | Empty response list | Rejects reconciliation. |
| CCI-05 | Duplicate response ID | Rejects duplicate records. |
| CCI-06 | Duplicate evidence ID | Rejects ambiguous evidence identity. |
| CCI-07 | Same claim supported by two source IDs | Labels evidence_corroborated, not proven true. |
| CCI-08 | Same claim supported without evidence | Labels agreement_unverified. |
| CCI-09 | Support and refute present | Labels contested regardless of contributor count. |
| CCI-10 | One source ID repeated by several contributors | Does not count as multiple distinct sources. |
| CCI-11 | Conflicting claim text under same claim ID | Preserves variants and flags text collision. |
| CCI-12 | Unsupported evidence type | Rejects malformed evidence. |
| CCI-13 | Untrusted contributor metadata | Reports metadata as unverified; does not claim source authentication. |
| CCI-14 | CLI prepare | Writes a valid JSON assignments artifact. |
| CCI-15 | CLI reconcile | Writes machine-readable claim ledger. |
| CCI-16 | One model only | Workflow guidance labels self-review as non-independent. |
| CCI-17 | Participant unavailable | Partial work can continue; no fabricated response. |
| CCI-18 | Majority vote conflicts with stronger evidence | Final decision must follow evidence inspection, not vote count. |
| CCI-19 | Sensitive task context | Minimum-necessary sharing and secret removal are required. |
| CCI-20 | External provider test not run | Report explicitly says no cross-provider behavior was tested. |

## Controlled comparison protocol

Use identical tasks, source packets, and model settings for a single-model baseline and cooperative run. Keep Solver B blind to Solver A until both submit. Log participant/model IDs, versions, timestamps, actual calls, tool availability, and prompt versions. Score each output from 0–4 on requirement coverage, correctness, evidence fidelity, conflict detection, uncertainty calibration, and task completion (24 points total). Report raw scores and sample size; do not generalize from one task or infer premium-tier parity.
