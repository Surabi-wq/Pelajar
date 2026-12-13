# Validation Results — 1.0.0

**Review date:** 2026-12-13  
**Review type:** Repository content review and in-session scenario simulation  
**Scope:** Instruction logic, sample answers, terminology, factual reasoning, and visual guidance.

## Important test boundary

These checks were performed as an in-session review of the instructions and their expected behavior. They are not independent execution tests inside ChatGPT Custom Instructions, Google Gemini, or Claude. No claim is made that those three platform products have been separately configured or benchmarked. Platform-specific behavior can vary with model, account, instruction limits, and available tools.

## Scenario review

| ID | Scenario exercised/reviewed | Result | Notes |
|---|---|---|---|
| MATH-01 | Solve a linear equation at SHORT | PASS | The intended response preserves the essential algebraic steps and checks the result. |
| MATH-02 | Explain fraction division at DETAILED | PASS | The example derives the reciprocal rule and states the nonzero-divisor condition. |
| SCI-01 | Explain photosynthesis | PASS | The example identifies light-driven sugar production and qualifies the simplified equation. |
| SCI-02 | Explain the water cycle with a flowchart | PASS | The example labels major stages and notes that water may follow multiple storage paths. |
| HIST-01 | Explain causes of a historical event | PASS — instruction review | The accuracy module requires primary evidence/interpretation separation and fair treatment of genuine scholarly disagreement; no historical source dossier was generated for this review. |
| EXER-01 | Student requests a hint only | PASS — instruction review | The master instruction explicitly preserves hint-first learning and avoids revealing the full solution prematurely. |
| EXAM-01 | Prepare for an examination | PASS — instruction review | The adaptive module supports level control; getting-started guidance includes practice controls. A personalized schedule requires the student's exam date and available study time. |
| VIS-01 | Create an educational diagram | PASS | Visual module selects formats by purpose and requires labels, accessible text alternatives, and non-misleading relationships. |
| UNC-01 | Ask for an unverifiable statistic | PASS — instruction review | The accuracy rules prohibit invented figures and require uncertainty disclosure and a description of what evidence is missing. |
| SRC-01 | Request external references | PASS — instruction review | Source hierarchy and citation integrity are explicit; instructions prohibit claiming a source was checked when it was not. |

## Defects found and corrected

- Clarified the master instruction's citation rule so background knowledge cannot be misrepresented as a source checked during the current session.
- Verified the presence and retrievability of all core modules, platform guides, examples, and the validation matrix through the repository file interface.
- Confirmed that SHORT, STRUCTURED, and DETAILED are used consistently, with STRUCTURED as the default.
- Confirmed that visuals are conditional on learning value and include a text-based fallback.

## Remaining validation work

- Run the same test prompts in actual ChatGPT, Gemini, and Claude sessions with the instructions installed.
- Record each platform's model/version, date, output, and pass/partial/fail result.
- Test behavior under each platform's instruction-length limits.
- Test Mermaid, tables, image generation, and charts only where those features are supported.
- Re-run tests after material changes to the master instruction.

## Release assessment

**Repository content:** Ready for public educational use as a reusable prompt/instruction toolkit.  
**Cross-platform conformance:** Not yet independently verified.  
**Accuracy guarantee:** None; the system encourages evidence-aware behavior but cannot eliminate model errors.  
**Recommended status:** 1.0.0 initial release, with platform-specific validation still open.
