# Pelajar quick install

## Best option when AI cannot browse the whole repository

Use the consolidated instruction bundle, which places the master instruction and all canonical modules into one file:

**Direct raw text:** https://raw.githubusercontent.com/Surabi-wq/Pelajar/main/AI-INSTRUCTIONS.md

Ask the AI to retrieve and read the complete file from beginning to end, then apply its instructions. This avoids depending on the AI's ability to navigate multiple folders and Markdown files.

If raw GitHub access is blocked by the AI platform, the repository cannot force that platform to retrieve the file. Upload the file or repository ZIP through the platform's supported attachment feature instead.

## One-link setup for compatible AI services

**Send this repository link to the AI:**

https://github.com/Surabi-wq/Pelajar

Then ask it:

> Read the Pelajar GitHub repository. Read `README.md`, `instructions/master-learning-instruction.md`, and the relevant learning modules under `instructions/`. Apply the instructions as the learning framework for this conversation; do not merely summarize them. Tell me which files you successfully accessed. If you cannot open GitHub or read the files, state that clearly and do not claim setup is complete.

This is the shortest setup path: no terminal, Python, APK, or manual file copying is required **when** the AI can access public GitHub files. It does not automatically change account-level settings. To make Pelajar persistent across chats, save the instructions in the AI service's supported custom-instruction, project, Gem, workspace, or system-prompt feature if available.

## If the AI cannot read GitHub links

Use the prompt exporter instead. It requires Python 3.9+ and no third-party packages.

### Linux, macOS, and Termux

```bash
git clone https://github.com/Surabi-wq/Pelajar.git
cd Pelajar
python tools/pelajar.py check --strict
python tools/pelajar.py export --profile complete --output Pelajar-System-Prompt.txt
```

### Windows PowerShell

```powershell
git clone https://github.com/Surabi-wq/Pelajar.git
Set-Location Pelajar
py tools/pelajar.py check --strict
py tools/pelajar.py export --profile complete --output Pelajar-System-Prompt.txt
```

Then load `Pelajar-System-Prompt.txt` into the AI's system prompt, custom instructions, project instructions, or local model preset. For hosted chat apps without an import feature, open the generated text file, copy its contents, and paste them into the app's supported instruction field.

See the [deployment guide](deployment.md) for API, offline, and Ollama setup.
