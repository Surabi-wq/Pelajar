# Pelajar — Universal AI Study & Learning System

> A modular, provider-neutral learning instruction framework that turns compatible online or offline/local AI into a study assistant, personal tutor, practice partner, and learning evaluator.

**Version:** 1.4.0  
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

## One-file access for AI services (recommended)

Some online AI services cannot reliably browse every folder or file in a GitHub repository. To avoid that limitation, the repository now provides a consolidated document containing the master instruction and all current canonical learning modules:

- **GitHub file:** https://github.com/Surabi-wq/Pelajar/blob/main/AI-INSTRUCTIONS.md
- **Direct raw text:** https://raw.githubusercontent.com/Surabi-wq/Pelajar/main/AI-INSTRUCTIONS.md

Give the AI the direct raw-text link and instruct it to read the entire document from beginning to end. This single file is the preferred entry point when full repository traversal is unavailable. It contains the canonical master instruction and learning modules in one place.

A direct link still depends on the AI platform's ability to retrieve external URLs. If it cannot fetch raw GitHub text, no repository-side change can force access; use the downloadable repository archive or copy/import the consolidated file through a supported upload feature.

## Simplest installation: send the GitHub link

For AI services that can read public GitHub repositories, the setup can start with just this link:

https://github.com/Surabi-wq/Pelajar

Send the link to the AI and ask it to read and apply `README.md`, `instructions/master-learning-instruction.md`, and the relevant modules in `instructions/`. It must confirm which files it actually accessed. This is a link-based setup, not an automatic installation: it works only when the target AI can open GitHub links, and it cannot guarantee that the AI can save instructions to persistent account settings. If the AI cannot read the repository, use the prompt-export method below.

Suggested message to the AI:

> Read the Pelajar repository at https://github.com/Surabi-wq/Pelajar. Read the master learning instruction and relevant learning modules in the instructions directory, then apply them as the learning framework for this conversation. Do not merely summarize the repository. Confirm which files you could access. If you cannot access GitHub, say so and do not claim Pelajar is installed.

## Alternative: prompt export

Pelajar also includes a standard-library Python tool to validate the package and build a single prompt file for an AI runtime. Python 3.9+ is required; no third-party Python packages are needed.

```bash
git clone https://github.com/Surabi-wq/Pelajar.git
cd Pelajar
python tools/pelajar.py check --strict
python tools/pelajar.py export --profile complete --output Pelajar-System-Prompt.txt
```

Load the generated text file into the target AI's system prompt, custom instructions, project/workspace instructions, or local model preset. If the application has no instruction field, paste it at the start of a new conversation.

Ready-made profiles:
- `core`: master instruction only; smallest context footprint.
- `tutor`: notes, tutoring, adaptive learning, factual accuracy.
- `practice`: flashcards, quizzes, adaptive learning, factual accuracy.
- `exam`: notes, tutoring, quizzes, exam prep, visuals, factual accuracy.
- `complete`: master plus every module.

For custom bundles, use `--modules notes,tutor,quiz,accuracy`. List profiles with `python tools/pelajar.py profiles`.

### Local Ollama example

```bash
python tools/pelajar.py ollama-modelfile --base-model llama3.2 --profile complete --output Modelfile
ollama create pelajar -f Modelfile
ollama run pelajar
```

Replace `llama3.2` with a model tag already available in your Ollama installation. This creates a derived model configuration using the base model's weights; it does not train or add capabilities to the model.

See [Quick Install](guides/quick-install.md) and the full [Deployment Guide](guides/deployment.md) for hosted chat, API, local model UI, offline, Ollama, and Termux/Android instructions.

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
├── instructions/       # Master instruction and standalone learning modules
├── tools/
│   └── pelajar.py      # Prompt exporter, package checker, Ollama Modelfile generator
├── guides/
│   ├── deployment.md
│   ├── quick-install.md
│   └── getting-started.md
├── examples/           # Subject-specific examples
├── tests/              # Content and installation validation checklists
├── combined/           # Legacy master-instruction pointer
├── README.md
├── CHANGELOG.md
└── LICENSE
```

## Compatibility and limitations

Pelajar does not depend on proprietary APIs. It can be used wherever text instructions can be supplied, but behavior is not guaranteed to be identical across models. File parsing, audio/video understanding, image rendering, interactive quiz UI, persistent memory, web access, and spaced-repetition scheduling depend on model and host capabilities. Offline models may not have current information or source browsing. Instructions cannot guarantee factual correctness or override model/system policies and context limits.

The exporter works offline after the repository is available locally. It does not automatically change settings inside third-party AI apps; users must import or paste the exported prompt using the target runtime's supported method.

## Validation

The repository contains cross-subject and cross-environment validation matrices plus a packaging checklist. Content review and successful prompt export are not the same as live execution on a model. See [validation results](tests/validation-results.md) and [installation validation](tests/installation-validation.md). Record actual model/version, environment, date, prompt, observations, and rubric scores before claiming runtime conformance.

## Documentation

- [Master learning instruction](instructions/master-learning-instruction.md)
- [Quick install](guides/quick-install.md)
- [Deployment guide](guides/deployment.md)
- [Getting started](guides/getting-started.md)
- Optional provider setup examples: [ChatGPT](guides/chatgpt.md), [Gemini](guides/gemini.md), [Claude](guides/claude.md)
- [Subject examples](examples/)
- [Validation matrix](tests/validation-matrix.md)
- [Installation validation](tests/installation-validation.md)
- [Validation results](tests/validation-results.md)
- [Contributing](CONTRIBUTING.md)
- [Changelog](CHANGELOG.md)
