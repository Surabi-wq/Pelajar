# Install and apply Pelajar to an AI

Pelajar is an instruction package, not a model or a standalone AI application. It does not install new model weights or bypass a host's system policies. Deployment means making its instructions available to an AI runtime that accepts a system prompt, preset, project instruction, or conversation context.

## Simplest method: send the GitHub repository link

For an AI service that can open public GitHub repositories and read Markdown files, the user does not need to clone the repository, run Python, or copy the prompt manually.

**Repository link:**

https://github.com/Surabi-wq/Pelajar

Send that link to the AI and use this instruction:

> Read the Pelajar repository at https://github.com/Surabi-wq/Pelajar. Read README.md and instructions/master-learning-instruction.md, then inspect and load the learning modules in the instructions/ directory that are relevant to the complete Pelajar learning system. Apply those instructions as the learning framework for this conversation. Do not merely summarize the repository. First confirm which files you could actually access. If you cannot open GitHub links or cannot access the module files, say so clearly and do not claim Pelajar has been installed.

If the AI supports persistent custom instructions, projects, Gems, spaces, or system prompts, the user can ask it to save/apply the repository instructions there. Whether it can do so depends on the platform's features and permissions.

**Important limitation:** sending the URL alone is not a technical installation mechanism. It works only if the target AI can access and read the public repository. Some services can read links in chat but cannot save instructions to account settings; some cannot browse GitHub at all. In those cases, use the prompt-export method below. Never claim successful installation unless the AI has actually read the files and applied the instructions.

## Alternative: export a prompt manually

Requirements: Python 3.9 or newer; no third-party Python packages.

From a cloned/downloaded repository:

```bash
python tools/pelajar.py profiles
python tools/pelajar.py check --strict
python tools/pelajar.py export --profile complete --output Pelajar-System-Prompt.txt
```

Copy the contents of `Pelajar-System-Prompt.txt` into the target AI's system prompt, custom instructions, project/workspace instructions, or local model preset. If the AI only supports ordinary chat, paste it as the first message and ask the model to follow it for the session.

Available profiles:
- `core`: master instruction only; smallest context footprint.
- `tutor`: notes, tutoring, adaptive learning, and factual accuracy.
- `practice`: flashcards, quizzes, adaptive learning, and factual accuracy.
- `exam`: notes, tutoring, quizzes, exam preparation, visuals, and factual accuracy.
- `complete`: master plus every standalone module; largest context footprint.

Choose a profile that fits the model's context window. You can also select modules explicitly:

```bash
python tools/pelajar.py export --modules notes,tutor,quiz,accuracy --output Pelajar-Custom.txt
```

## Ollama (local model)

1. Install and start Ollama using its official instructions.
2. Pull or otherwise make a base model available locally.
3. From the repository root, generate a Modelfile:

```bash
python tools/pelajar.py ollama-modelfile --base-model llama3.2 --profile complete --output Modelfile
```

4. Create a derived model:

```bash
ollama create pelajar -f Modelfile
```

5. Run it:

```bash
ollama run pelajar
```

Replace `llama3.2` with a model tag that is actually installed and supported by your Ollama version. The derived model reuses the base model's weights; Pelajar adds instructions, not new model capabilities. A large prompt consumes context-window space.

## API or application integration

Export the prompt once, then provide its text using the system/developer instruction field supported by your API or orchestration framework. Keep the prompt separate from user-provided learning material. Do not hard-code API keys into this repository or generated prompt files.

## Termux / Android

1. Install Python in Termux: `pkg update && pkg install python git`.
2. Clone the repository: `git clone https://github.com/Surabi-wq/Pelajar.git`.
3. Enter the folder: `cd Pelajar`.
4. Export a prompt: `python tools/pelajar.py export --profile tutor --output ~/Pelajar-Tutor.txt`.
5. Open the text file and paste it into an AI application that supports custom/system instructions. For a local runtime, follow that runtime's own Android/Termux installation and model compatibility requirements.

The script itself works offline after the repository is present. Downloading the repository, model weights, and hosted AI services may require internet access.

## Updating

For link-based setup, ask the AI to revisit the repository and reload the changed instruction files. For prompt-export setup, pull the latest repository changes, rerun `python tools/pelajar.py check --strict`, export the prompt again, and reapply it in the target AI. Existing AI conversations or presets are not automatically modified.

## Troubleshooting

- **AI cannot open the link:** use the prompt-export method and paste the exported text.
- **AI only summarizes the repository:** explicitly ask it to read and apply the instruction files, not summarize them.
- **Prompt too long:** use `core` or a focused profile, or select only required modules.
- **AI ignores some instructions:** reduce prompt size, place it in the highest-priority instruction field available, and check the model's context and instruction-following limits.
- **No system-prompt field:** paste the prompt at the start of a new conversation; behavior may be less persistent.
- **Offline model gives outdated information:** provide trusted source material and request uncertainty disclosure.
- **File/audio/video features do not work:** the framework cannot add missing parsers or multimodal capabilities. Supply extracted text, captions, or transcripts.

## Security and privacy

The installer/exporter does not transmit prompts or learning materials. Review the privacy policy and data handling of any hosted AI service. Do not place passwords, API keys, student records, or other sensitive data in public prompts or repository commits.
