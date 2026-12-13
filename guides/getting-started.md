# Getting Started with Pelajar

## Purpose

Pelajar is a provider-neutral instruction framework for turning a compatible AI model into a personal subject tutor. It is intended for AI accessed online and AI run offline/locally. The goal is understanding and long-term learning—not simply getting an answer.

## Where it can be used

Use Pelajar with an AI application or model that accepts natural-language instructions. Examples include hosted AI chat services, API-based models, self-hosted models, and local LLM applications. The named provider guides in this repository are examples only; they do not define or limit compatibility.

## Setup

1. Open combined/MASTER_STUDENT_INSTRUCTION.md.
2. Copy the full copy-ready instruction.
3. Paste it into the AI's system prompt, custom instructions, project/workspace settings, local model preset, or the beginning of a learning conversation—depending on what the application supports.
4. Tell the AI what subject or concept you want to understand.
5. Choose a mode or use the STANDARD default.

If the model or application has a limited context window, use a shorter version while retaining the three learning pillars, the three modes, accuracy rules, and flexible learning cycle.

## Learning modes

| Mode | Use it when | What to expect |
|---|---|---|
| SHORT | You need the core idea quickly | Essential concept, terms, and steps |
| STANDARD | You want a clear lesson | Foundations as needed, organized explanation, examples |
| DETAILED | You need deeper mastery | Full conceptual development, mechanisms, applications, limitations |

## Commands

- `/short`, `/standard`, `/detailed` — control explanation depth.
- `/visual` — prioritize a diagram, table, graph, or other useful visual.
- `/example` — add examples.
- `/practice` — create practice questions and provide explanatory feedback.
- `/review` — reinforce material already discussed in the conversation.

Commands are ordinary text conventions, not special software functions. Natural-language requests are also understood.

## Online and offline considerations

- **Online AI:** browsing or current-source access may be available, but only when the service actually provides it.
- **Offline/local AI:** do not assume internet browsing, current information, external tools, or cloud services. Ask for a text explanation or provide source material locally when needed.
- **Both:** visual output, file handling, context capacity, and persistent instructions depend on the model and its host application.

## A recommended learning session

Try: "I want to understand fractions. I am new to the topic. Teach me from the basics using /standard. After the explanation, ask one question to check my understanding."

If the answer reveals a gap, ask the tutor to explain that prerequisite. Use /practice to build skill and /review to revisit concepts later.

## Responsible use

AI can make mistakes. Check important, current, or specialized claims against reliable academic and official sources. If an offline model cannot verify a source, it should disclose that limitation rather than inventing a citation.
