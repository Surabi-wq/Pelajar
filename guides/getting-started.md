# Getting Started with Pelajar

Pelajar is a provider-neutral instruction framework for compatible online and offline/local AI. It helps students turn learning materials and subject questions into organized notes, tutoring, flashcards, quizzes, concept maps, exam preparation, and review.

## 1. Install the instruction

1. Open [instructions/master-learning-instruction.md](../instructions/master-learning-instruction.md).
2. Copy the complete copy-ready instruction.
3. Paste it into a supported system prompt, custom-instruction field, project/workspace instruction, local model preset, or the start of a conversation.
4. If the model has a small context window, paste only the relevant module from the `instructions/` directory.
5. Tell the AI your subject, goal, level, and any available material.

## 2. Choose a learning module

| Goal | Request |
|---|---|
| Make organized notes from a chapter | `/notes` |
| Explain a difficult concept | `/teach` |
| Memorize definitions and formulas | `/flashcards` |
| Test understanding | `/quiz` |
| See relationships between ideas | `/mindmap` |
| Prepare for an examination | `/exam-prep` |
| See a useful diagram or table | `/visual` |
| Review performance and gaps | `/evaluate` or `/review` |

Commands are ordinary text cues, not special application functions. You can ask in natural language instead.

## 3. Set explanation depth

- **SHORT:** concise and essential.
- **STANDARD:** structured, with important details and examples (default).
- **DETAILED:** comprehensive from fundamentals to advanced applications.

Optional preferences: simple language, academic terminology, practical examples, visual learning, and step-by-step teaching.

## 4. Supply learning material safely

Provide a supported attachment or paste text/excerpts. PDF, Word, PowerPoint, images, audio, video, and YouTube content are usable only if the current AI and host application can access or extract them.

If they cannot:
- Paste extracted text or relevant pages.
- Provide OCR text for scanned images.
- Provide captions or a transcript for audio/video.
- Paste a YouTube transcript or selected time-stamped excerpts.

Ask the AI to distinguish what the source actually says from any additional explanation. It must not claim to have processed content it could not access.

## 5. Use interactive practice

For flashcards, ask the AI to show one question at a time and wait for your recall before revealing the answer. For quizzes, request one question at a time or a complete worksheet. Ask for explanations after each response and a summary of topics to review.

## 6. Understand platform limits

- Online AI may have browsing or file tools, but availability varies.
- Offline/local AI may have no internet, current-source access, or persistent storage.
- Visual rendering, interactive widgets, audio/video processing, and file extraction depend on the host application.
- Progress is session-only unless persistent storage or an actual tracking feature is available.

Important or current claims should be checked against reliable academic or official sources. AI can make mistakes.
