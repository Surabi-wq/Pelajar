# Pelajar — Universal AI Study & Learning System

> A modular, provider-neutral learning instruction framework that turns compatible online or offline/local AI into a study assistant, personal tutor, practice partner, and learning evaluator.

**Version:** 1.3.0  
**Repository:** [Surabi-wq/Pelajar](https://github.com/Surabi-wq/Pelajar)  
**License:** MIT

## Project purpose

Pelajar helps students understand, organize, remember, practice, and evaluate academic subjects through structured AI-assisted learning. It prioritizes conceptual understanding, knowledge retention, active recall, factual accuracy, and student engagement—not general-purpose chatbot behavior or automatic homework completion.

The framework is written primarily in Markdown and plain text. It is designed for any compatible AI that accepts text instructions: hosted/cloud services, API-based models, self-hosted systems, and offline/local LLMs. Provider-specific guides are optional setup examples, not a compatibility whitelist.

## Learning modules

| Module | What it does | Text controls |
|---|---|---|
| Study notes & summarizer | Turns accessible learning materials into structured notes and revision summaries | `/notes`, `/summarize` |
| Personal AI tutor | Explains from foundations to advanced concepts and corrects misunderstandings | `/teach`, `/tutor` |
| Flashcards | Builds concise Q&A cards for active recall and review | `/flashcards` |
| Interactive quizzes | Creates MCQ, true/false, fill-in, and short-answer practice with feedback | `/quiz`, `/practice` |
| Mind maps | Organizes topics into branches and explicit concept relationships | `/mindmap` |
| Exam preparation | Builds revision plans, topic checklists, mock exams, and evidence-based weak-area review | `/exam`, `/exam-prep` |
| Visual learning | Selects accurate diagrams, flowcharts, tables, timelines, and graphs | `/visual` |
| Adaptive learning | Supports SHORT, STANDARD, DETAILED and optional teaching preferences | `/short`, `/standard`, `/detailed` |
| Learning evaluation | Reviews demonstrated understanding and suggests next steps | `/evaluate`, `/review` |

These controls are plain-text conventions, not native software commands. Natural-language requests work as well. Modules are selected as needed; they are not forced into every answer.

## How it works

```text
Learning material or topic
          |
          v
  Identify learning goal
          |
          v
 Select suitable module
  notes / tutor / cards /
  quiz / map / exam
          |
          v
 Adapt depth and preferences
          |
          v
 Explain, organize, visualize
          |
          v
 Active recall and practice
          |
          v
 Evaluate evidence and review
          |
          v
  Next learning recommendation
```

## Quick start

1. Open [the master learning instruction](instructions/master-learning-instruction.md).
2. Copy the complete section between **Copy-ready master instruction** and **End of copy-ready master instruction**.
3. Paste it into the target AI's system prompt, custom instructions, project/workspace configuration, local model preset, or the beginning of a conversation—depending on what that environment supports.
4. Give the AI a subject, goal, and available learning material.
5. Specify a module and depth, or simply describe what you want to learn.

Example: `/notes Summarize the chapter I attached, preserve definitions and formulas, then make 5 flashcards.`

For limited-context models, use the relevant standalone module from `instructions/` instead of the full master instruction.

## Explanation levels and preferences

- **SHORT:** concise, essential information.
- **STANDARD:** structured explanation with important details and examples (default).
- **DETAILED:** comprehensive foundations-to-advanced coverage.
- Optional preferences: simple language, academic explanations, practical examples, visual learning, and step-by-step teaching.

## Learning-material input

The framework can guide work with PDF, Word, PowerPoint, images, text, audio, video, and YouTube materials **only when the model and host application can actually access or extract them**. If direct processing is unavailable, provide extracted text, relevant excerpts, captions, or a transcript. The AI must never claim to have processed inaccessible material.

## Progress and gamification

Quiz scores, topic mastery, review history, streaks, and points are recorded only when the platform has the relevant session state or persistent storage. Otherwise, results must be labeled session-only and can be summarized for the student to save. Spaced-repetition dates are suggestions unless actual scheduling is supported. Optional challenges and milestones must reinforce learning rather than distract from it.

## Repository structure

```text
Pelajar/
├── README.md
├── LICENSE
├── CHANGELOG.md
├── CONTRIBUTING.md
├── instructions/
│   ├── master-learning-instruction.md
│   ├── study-notes.md
│   ├── ai-tutor.md
│   ├── flashcards.md
│   ├── interactive-quizzes.md
│   ├── mind-maps.md
│   ├── exam-preparation.md
│   ├── visual-learning.md
│   ├── adaptive-learning.md
│   ├── factual-accuracy.md
│   ├── adaptive-explanation.md (legacy)
│   └── fact-based-accuracy.md (legacy)
├── combined/
│   └── MASTER_STUDENT_INSTRUCTION.md (legacy pointer)
├── guides/
│   ├── getting-started.md
│   ├── chatgpt.md
│   ├── gemini.md
│   └── claude.md
├── examples/
│   ├── mathematics.md
│   ├── science.md
│   ├── social-studies.md
│   ├── language-learning.md
│   ├── short-explanation.md
│   ├── structured-explanation.md
│   └── detailed-explanation.md
└── tests/
    ├── validation-matrix.md
    └── validation-results.md
```

## Compatibility and limitations

Pelajar does not depend on proprietary APIs. It can be used wherever text instructions can be supplied, but behavior is not guaranteed to be identical across models. File parsing, audio/video understanding, image rendering, interactive quiz UI, persistent memory, web access, and spaced-repetition scheduling depend on model and host capabilities. Offline models may not have current information or source browsing. Instructions cannot guarantee factual correctness or override model/system policies and context limits.

## Validation

The repository contains a repeatable cross-subject and cross-environment validation matrix. Content and consistency review is not the same as live execution on a model. See [validation results](tests/validation-results.md) and record actual model/version, environment, date, prompt, observations, and rubric scores before claiming runtime conformance.

## Documentation

- [Master learning instruction](instructions/master-learning-instruction.md)
- [Getting started](guides/getting-started.md)
- Optional provider setup examples: [ChatGPT](guides/chatgpt.md), [Gemini](guides/gemini.md), [Claude](guides/claude.md)
- [Subject examples](examples/)
- [Validation matrix](tests/validation-matrix.md)
- [Validation results](tests/validation-results.md)
- [Contributing](CONTRIBUTING.md)
- [Changelog](CHANGELOG.md)
