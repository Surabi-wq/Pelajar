# Pelajar quick install

## Linux, macOS, and Termux

```bash
git clone https://github.com/Surabi-wq/Pelajar.git
cd Pelajar
python tools/pelajar.py check --strict
python tools/pelajar.py export --profile complete --output Pelajar-System-Prompt.txt
```

Then load `Pelajar-System-Prompt.txt` into the AI's system prompt, custom instructions, project instructions, or local model preset.

## Windows PowerShell

```powershell
git clone https://github.com/Surabi-wq/Pelajar.git
Set-Location Pelajar
py tools/pelajar.py check --strict
py tools/pelajar.py export --profile complete --output Pelajar-System-Prompt.txt
```

For hosted chat apps without an import feature, open the generated text file, copy its contents, and paste them into the app's supported instruction field. See [deployment guide](deployment.md) for API, offline, and Ollama setup.
