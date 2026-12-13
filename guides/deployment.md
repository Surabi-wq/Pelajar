# Install and apply Pelajar to an AI

Pelajar is an instruction package, not a model or a standalone AI application. It does not install new model weights or bypass a host's system policies. Deployment means exporting its instructions and loading them into an AI runtime that accepts a system prompt, preset, project instruction, or conversation context.

## Choose an installation path

| Environment | Recommended method | Persistence |
|---|---|---|
| Hosted chat AI | Paste the exported prompt into system/custom/project instructions | Depends on account and workspace features |
| API application | Send the exported prompt as the system/developer instruction supported by that API | Application-controlled |
| Local model UI | Import or paste the prompt into its system-prompt/preset field | Depends on the UI |
| Ollama | Generate a Modelfile, then create a derived model | Stored as a local Ollama model configuration |
| Offline/local model | Export a text prompt and load it into the local runtime | Depends on runtime |

No single installer can write into every AI provider's private settings. Use the method supported by the target application.

## Fast path: export a prompt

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

Pull the latest repository changes, rerun `python tools/pelajar.py check --strict`, and export the prompt again. Reapply the updated prompt in the target AI. Existing AI conversations or presets are not automatically modified.

## Troubleshooting

- **Prompt too long:** use `core` or a focused profile, or select only required modules.
- **AI ignores some instructions:** reduce prompt size, place it in the highest-priority instruction field available, and check the model's context and instruction-following limits.
- **No system-prompt field:** paste the prompt at the start of a new conversation; behavior may be less persistent.
- **Offline model gives outdated information:** enable no web assumptions; provide trusted source material and request uncertainty disclosure.
- **File/audio/video features do not work:** the framework cannot add missing parsers or multimodal capabilities. Supply extracted text, captions, or transcripts.

## Security and privacy

The installer/exporter does not transmit prompts or learning materials. Review the privacy policy and data handling of any hosted AI service. Do not place passwords, API keys, student records, or other sensitive data in public prompts or repository commits.
