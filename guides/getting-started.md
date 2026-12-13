# Getting Started

## What this project does

Universal AI Student Learning provides reusable text instructions that guide an AI assistant to explain concepts at a chosen depth, handle evidence responsibly, and use educational visuals when useful.

It is an instruction framework, not a separate AI model or a guarantee that every answer is correct.

## Fastest setup

1. Open combined/MASTER_STUDENT_INSTRUCTION.md.
2. Copy the full section under **Copy-ready master instruction**.
3. Paste it into the custom-instructions, personalization, project-instructions, or system-prompt area supported by your AI platform. If no persistent instruction area is available, paste it at the start of a new conversation.
4. Start learning with a request such as: "Explain photosynthesis. STRUCTURED."
5. Change the level whenever needed by writing SHORT, STRUCTURED, or DETAILED.

## Choose a level

| Level | Best for | Expected output |
|---|---|---|
| SHORT | Quick review or a simple question | Essential idea and steps |
| STRUCTURED | General learning; default | Organized explanation and examples |
| DETAILED | Deep study or difficult topics | Foundations, mechanisms, reasoning, applications |

## Use individual modules

You may copy just one module from instructions/:
- adaptive-explanation.md for response depth;
- fact-based-accuracy.md for evidence and uncertainty;
- visual-learning.md for diagrams and visual explanation.

The master instruction combines all three and is the recommended starting point.

## Helpful student controls

- "Use simpler language."
- "Give me a hint first; do not reveal the final answer yet."
- "Show each calculation step."
- "Compare the two theories in a table."
- "Quiz me with five questions after the explanation."

## Responsible use

Check important claims against reliable sources, especially for current, medical, legal, financial, or safety-critical topics. An AI assistant may make mistakes. Availability of browsing, citations, charts, and image generation depends on the platform and account.
