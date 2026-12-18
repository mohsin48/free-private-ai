# Privacy basics

This project is designed for local inference through Ollama.

## What stays local

The browser sends your prompt to the Free Private AI server on your computer. The server forwards it to the Ollama API on the same machine. The chat interface does not call a third-party hosted AI endpoint.

## What may use the internet

- Downloading Ollama and model files.
- Updating this repository or its dependencies (the helper itself uses Python's standard library).
- Any other apps, extensions, or tools you independently connect.

## Phone mode

Phone mode binds the local web server to network interfaces so devices on your Wi-Fi can reach it. It does not include authentication. Use only a trusted private network, and stop the server when finished. Do not port-forward it or expose it to the public internet.

## Good practices

- Keep your operating system and Ollama updated.
- Download models from trusted sources and check their licenses.
- Avoid untrusted model files and plugins.
- Do not expose Ollama's port 11434 publicly.
- Do not send sensitive data to remote models unless you have reviewed their terms.
- Remember that local inference does not protect against malware, compromised devices, screenshots, or insecure backups.

Local-first is a useful privacy boundary, not a guarantee of perfect security.
