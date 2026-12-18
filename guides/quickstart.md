# Quickstart

1. Install Ollama: https://ollama.com/download
2. Install Python 3.10 or newer.
3. Download a model:

```bash
ollama pull qwen2.5:3b
```

4. Clone this repository:

```bash
git clone https://github.com/mohsin48/free-private-ai.git
cd free-private-ai
```

5. Start the app:

Windows PowerShell:

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\start.ps1
```

Linux/macOS:

```bash
bash scripts/start.sh
```

6. Open http://127.0.0.1:8080.
7. Select the installed model and send a message.

No Python packages need to be installed for the local web app. The optional Python API example requires `pip install requests`.
