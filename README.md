<div align="center">

# 🔒 Free Private AI

### Your AI. Your computer. Your privacy.

**A beginner-friendly toolkit to run a private AI assistant locally — with a browser chat UI, phone access over your Wi-Fi, and an OpenAI-compatible API.**

[![MIT](https://img.shields.io/badge/license-MIT-7c3aed?style=for-the-badge)](LICENSE)
[![Local first](https://img.shields.io/badge/AI-local--first-16a34a?style=for-the-badge)](#-privacy-first)
[![No GPU required](https://img.shields.io/badge/GPU-not--required-2563eb?style=for-the-badge)](#-hardware-guide)
[![Windows](https://img.shields.io/badge/Windows-supported-0078D4?style=flat-square&logo=windows)](#-install-on-windows)
[![Linux](https://img.shields.io/badge/Linux-supported-FCC624?style=flat-square&logo=linux&logoColor=black)](#-install-on-linux--macos)

**Made by [@0x_mohsin](https://x.com/0x_mohsin)**

[🚀 Get started](#-quick-start) · [💻 Windows](#-install-on-windows) · [📱 Phone access](#-use-it-on-your-phone) · [🔌 API](#-connect-other-apps) · [🧯 Fixes](#-troubleshooting)

</div>

---

## ✨ What you get

Free Private AI turns your computer into a personal AI server. It uses [Ollama](https://ollama.com/) to run open models locally and provides a simple private chat page.

- 🆓 **No AI subscription:** run supported open models on your own hardware.
- 🔐 **Local inference:** chat prompts are sent to your local Ollama service, not a hosted model API.
- 🌐 **Browser chat:** use the assistant from a clean, responsive interface.
- 📱 **Phone access:** open the chat from another device on your home Wi-Fi.
- 🔌 **Developer API:** connect scripts and compatible apps to your local server.
- 🧩 **Model choice:** switch between models already installed in Ollama.
- 🪶 **CPU-friendly options:** start with smaller models; a dedicated GPU is optional.

> **Honest note:** This project is a local interface and helper server, not a new foundation model. Ollama downloads and runs the model. Speed and answer quality depend on your hardware and the model you choose.

## 🧭 Pick your path

| I want to... | Go to |
|---|---|
| Install on Windows | [Windows setup](#-install-on-windows) |
| Install on Linux or macOS | [Linux/macOS setup](#-install-on-linux--macos) |
| Chat from my phone | [Phone access](#-use-it-on-your-phone) |
| Connect Python or cURL | [API examples](#-connect-other-apps) |
| Check whether my PC can run it | [Hardware guide](docs/hardware.md) |
| Fix a problem | [Troubleshooting](#-troubleshooting) |

## 🚀 Quick start

### Requirements

- Windows 10/11, macOS, or a recent Linux distribution.
- Python 3.10 or newer.
- [Ollama](https://ollama.com/download) installed and running.
- Internet for downloading Ollama and a model. After download, local inference can work offline.
- 8 GB RAM minimum recommended for small models; 16 GB gives more flexibility.

### 1. Install Ollama

Download and install it from **https://ollama.com/download**. Open a terminal and check:

```bash
ollama --version
```

### 2. Download a model

For a modest computer, start with a small model:

```bash
ollama pull qwen2.5:3b
```

Other possible choices include `llama3.2:3b` or `gemma3:4b`. Model sizes and requirements vary. Check each model's Ollama page before downloading.

### 3. Download this project

```bash
git clone https://github.com/mohsin48/free-private-ai.git
cd free-private-ai
```

### 4. Start the chat

**Windows PowerShell:**

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\start.ps1
```

**Linux/macOS:**

```bash
bash scripts/start.sh
```

Open **http://127.0.0.1:8080** in your browser.

That's it. Select your installed model and start chatting.

## 🪟 Install on Windows

1. Install [Ollama for Windows](https://ollama.com/download).
2. Open PowerShell and run:

```powershell
ollama pull qwen2.5:3b
git clone https://github.com/mohsin48/free-private-ai.git
cd free-private-ai
powershell -ExecutionPolicy Bypass -File .\scripts\start.ps1
```

3. Visit http://127.0.0.1:8080.

If PowerShell blocks scripts, keep `-ExecutionPolicy Bypass` in the command. You do not need to change your system-wide execution policy.

## 🐧 Install on Linux / macOS

Install Python 3.10+, Git, and Ollama using their official instructions. Then:

```bash
ollama pull qwen2.5:3b
git clone https://github.com/mohsin48/free-private-ai.git
cd free-private-ai
bash scripts/start.sh
```

Open http://127.0.0.1:8080.

## 📱 Use it on your phone

Your computer runs the model; your phone is the screen. Both devices must be connected to the same trusted Wi-Fi network.

**Windows:**

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\start.ps1 -Phone
```

**Linux/macOS:**

```bash
bash scripts/start.sh --phone
```

The terminal prints a local network address such as `http://192.168.1.20:8080`. Open that address on your phone.

> [!WARNING]
> Phone mode makes the chat server reachable by devices on your local network. Use a trusted private Wi-Fi network only. Do not expose port 8080 to the public internet. The local chat UI does not provide user accounts or authentication.

## 🔌 Connect other apps

The helper server exposes a small OpenAI-compatible chat endpoint:

| Setting | Value |
|---|---|
| Base URL | `http://127.0.0.1:8080/v1` |
| Chat endpoint | `/chat/completions` |
| API key | Any placeholder (local server does not authenticate) |
| Model | An installed Ollama model name |

Examples:

- [Python](examples/python-example.py)
- [cURL](examples/curl-example.sh)

This compatibility layer supports basic chat completions. It is not a complete implementation of every OpenAI API feature.

## 🧠 Model suggestions

| Model | Starting point | Notes |
|---|---|---|
| `qwen2.5:3b` | Lower-memory PCs | Small general-purpose model |
| `llama3.2:3b` | Lower-memory PCs | Compact assistant |
| `gemma3:4b` | More available RAM | Check current model requirements |
| `qwen2.5:7b` | More capable hardware | Heavier; may be slow on CPU |

These are suggestions, not performance guarantees. Quantization, context length, operating system memory use, and model updates affect actual requirements.

## 🔒 Privacy first

- Prompts are sent by the browser to this local helper, which forwards them to Ollama on your machine.
- This project does not intentionally send chat prompts to a third-party AI API.
- Model downloads require internet access and are served by the model distributor.
- Other software on your computer may have its own telemetry or network activity.
- Phone mode sends traffic over your local network; use trusted Wi-Fi.
- Do not expose the server publicly without adding authentication, HTTPS, and proper security controls.

Read the [privacy guide](guides/privacy-basics.md).

## 🧯 Troubleshooting

<details>
<summary><b>Ollama is not running</b></summary>

Open the Ollama desktop app or start the Ollama service. Check `ollama list` and try `ollama run qwen2.5:3b`.
</details>

<details>
<summary><b>No models appear in the dropdown</b></summary>

Download one first, for example `ollama pull qwen2.5:3b`, then refresh the page.
</details>

<details>
<summary><b>Port 8080 is already in use</b></summary>

Choose another port: Windows `-Port 8090`; Linux/macOS `PORT=8090 bash scripts/start.sh`.
</details>

<details>
<summary><b>Answers are very slow</b></summary>

CPU inference can be slow. Try a smaller model, reduce context length, close memory-heavy apps, and check available RAM.
</details>

<details>
<summary><b>Phone cannot connect</b></summary>

Confirm both devices are on the same Wi-Fi, use the exact LAN address printed by the script, and allow the app on private networks in your firewall. Guest Wi-Fi may block device-to-device traffic.
</details>

More help: [Troubleshooting guide](docs/troubleshooting.md).

## 🗂️ Project structure

```text
free-private-ai/
├── app.py
├── web/
│   ├── index.html
│   ├── app.css
│   └── app.js
├── scripts/
│   ├── start.ps1
│   └── start.sh
├── examples/
├── docs/
├── guides/
└── providers/
```

## 🤝 Contributing

Issues, tested fixes, documentation improvements, and new provider guides are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## ⚖️ License

MIT. See [LICENSE](LICENSE). Ollama and each model are separate projects with their own licenses and terms.

<div align="center">

**Built for private, accessible AI.**

[Follow @0x_mohsin](https://x.com/0x_mohsin) · [GitHub](https://github.com/mohsin48)

</div>
