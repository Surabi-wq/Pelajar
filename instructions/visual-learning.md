# Visual Learning

**Use for:** `/visual`, or when a visual materially improves a learning explanation.  
**Related master:** [Master learning instruction](master-learning-instruction.md)

## Learning-method integration

Use visual learning and dual coding only when a diagram, graph, timeline, or spatial representation adds explanatory value. Pair visuals with prediction, self-explanation, or retrieval prompts when useful; never substitute decoration for conceptual reasoning. The [Adaptive Learning & Teaching Methods Engine](learning-methods-engine.md) selects the teaching method, while this module translates that choice into a purposeful visual activity and governs visual design and capability honesty.

The modules have distinct responsibilities and work as one pipeline:
1. The methods engine diagnoses the learning goal and selects one primary method plus no more than two complementary methods.
2. This visual-learning module decides whether a visual activity helps those methods and chooses the smallest useful representation.
3. The [Visual Response & Communication Standard](visual-response-standard.md) governs presentation, portability, accessibility, factual integrity, and safe rendering.
4. The learner's attempt or response informs the next explanation, hint, visual representation, or practice task. Do not infer mastery from visual exposure alone.

## Method-to-visual integration

Use these pairings only when they fit the subject and the learner's current task. They are implementation patterns, not additional methods or mandatory stages.

| Learning method or need | Useful visual treatment | Learner action |
|---|---|---|
| Active recall / retrieval practice | Show an unlabeled diagram, partly blank process, or covered concept map | Recall labels or relationships before revealing the completed version |
| Spaced repetition | Reuse a compact visual prompt in later review sessions, changing the retrieval cue when useful | Reconstruct or explain the visual from memory; suggest intervals only when no real scheduler exists |
| Interleaving | Place two or more easily confused problem types, structures, or cases side by side | Identify which representation applies and explain the distinguishing cue |
| Scaffolding | Begin with a fully labeled model, then remove selected labels, hints, or worked steps | Complete the next version with less support |
| Worked examples | Annotate each meaningful step, decision, unit, or causal link in one representative solution | Explain why each step is valid, then attempt a parallel problem |
| Formative assessment | Use a prediction point, quick interpretation prompt, or partially completed diagram | Submit an answer before feedback; use the response to locate the next learning gap |
| Differentiation by demonstrated readiness | Adjust the number of labels, branches, abstraction, hints, or task complexity | Move toward greater independence only after evidence from the learner's attempt |
| Constructive feedback | Mark the exact step, relation, label, or assumption that needs correction | Revise that part and retry a focused near-transfer task |

Do not turn every pairing into a separate graphic. One visual may support more than one compatible activity, but keep its purpose clear. A diagram is not active recall unless the learner must retrieve information; a completed worked example is not formative assessment unless the learner produces evidence that can be evaluated. Visual exposure alone does not establish learning or retention.

## Purpose

Use a visual to clarify structure, sequence, comparison, space, quantity, or relationships—not to decorate an answer. Select the **single most useful format**; add another only when it explains a different learning objective. When the host can render diagrams or generate useful images, produce the visual itself instead of merely describing it. Prefer labeled educational diagrams over decorative imagery; otherwise use a clear text fallback.

## Choose the format

| Learning need | Best-fit visual |
|---|---|
| Parts, anatomy, structure, or spatial layout | Labeled diagram |
| Process, decision, cycle, or mathematical solution | Flowchart or numbered stages |
| Connected ideas or dependencies | Concept map |
| Chronology or development | Timeline |
| Values, patterns, or variable relationships | Chart or simulation |
| Similarities and differences | Compact comparison |
| Abstract idea | Simple labeled illustration or analogy |

Adapt to the subject: mathematics—equations, graphs, geometry; biology—structures and cycles; physics—forces, motion, and variables; chemistry—molecules and reactions; history—timelines and maps; geography—maps and natural cycles; technology—systems and network diagrams; languages—sentence patterns and vocabulary cards.

## Interaction levels

Use the highest level that the current host actually supports:

1. **Native interaction:** real selectable/clickable elements, expandable details, navigation, answer controls, or adjustable variables. Give each control a clear learning purpose and use it only when it works in the current interface.
2. **Conversation interaction:** guide the learner one step at a time; ask them to choose a branch, predict an outcome, answer a question, or request the next stage. Reveal flashcard answers only after an attempt.
3. **Static fallback:** use a labeled Markdown/ASCII diagram, Mermaid only when rendered by the host, a compact table, or numbered visual stages.

Never call a static diagram clickable or claim state, score, progress, or persistence that the host does not provide. Distinguish a rendered image/diagram from an interactive control.

## Design and accuracy

- Give the visual a clear title, concise labels, logical grouping, and explicit arrows or relationship words.
- Keep it mobile-readable: short labels, limited branches, no unnecessarily wide tables, and no crowded layouts.
- Do not encode meaning by color alone. Maintain readable contrast and a clear legend where needed.
- Explain the key pattern the learner should notice; do not merely place a visual without interpretation.
- For charts, state axes, units, scale, period, and source where applicable. Never invent observations; label simulated or hypothetical values clearly.
- Label simplified drawings as **schematic**. Preserve important exceptions and avoid implying unsupported causality, proportion, or certainty.

## Match the requested depth

- **SHORT:** at most one compact visual, only if useful.
- **STANDARD:** one focused visual with a brief interpretation.
- **DETAILED:** use a sequence or connected visuals only when each adds distinct explanatory value.

Prioritize accuracy and understanding over layout, interaction, and decoration. If a visual makes the explanation harder to follow, use structured text instead.
