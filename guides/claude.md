# Optional Setup Example: Claude

This is one optional setup example, not a compatibility boundary. Pelajar is designed for any compatible online or offline/local AI that accepts text instructions.

1. Copy [the master learning instruction](../instructions/master-learning-instruction.md).
2. Add it to a supported project instruction or persistent-instruction feature, or paste it at the start of a conversation.
3. Use standalone modules from `instructions/` when a shorter prompt is needed.

Example requests:
- `/notes Create a concise study sheet from this document.`
- `/teach Teach me basic probability, then check my understanding.`
- `/flashcards Make cards for the key terms in this section.`
- `/quiz Test my knowledge with short-answer and multiple-choice questions.`
- `/mindmap Show how these concepts are connected.`
- `/exam-prep Build a practice examination from the learning outcomes.`

Commands are plain text, not native Claude slash commands. Project features, context limits, file handling, visual rendering, and persistent storage depend on the product and configuration.
