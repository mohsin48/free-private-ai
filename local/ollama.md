# Ollama

Official site: https://ollama.com/

Ollama makes it straightforward to download and run language models on your own computer.

## Quick start

Install Ollama for your operating system, then:

```bash
ollama pull llama3.2
ollama run llama3.2
```

Local API commonly listens at `http://localhost:11434`.

## Privacy

When inference is performed locally, prompts sent to the local runtime need not be sent to a hosted model API. However, downloads, optional cloud features, telemetry, plugins, and network-accessing tools may still communicate externally. Review current Ollama documentation and settings.

## Hardware

Model size, quantization, context length, and concurrent requests affect RAM/VRAM needs. Start with a small model and monitor memory usage.

Official docs: https://github.com/ollama/ollama
