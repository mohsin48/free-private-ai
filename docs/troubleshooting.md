# Troubleshooting

## The app says Ollama is unavailable

1. Open the Ollama application or start its service.
2. Run `ollama --version`.
3. Run `ollama list`.
4. Open `http://127.0.0.1:11434/api/tags` in your browser.
5. Restart Free Private AI.

## No model is listed

Download one, for example:

```bash
ollama pull qwen2.5:3b
```

Refresh the chat page after the download finishes.

## Address already in use

Change the port:

- PowerShell: `-Port 8090`
- Linux/macOS: `PORT=8090 bash scripts/start.sh`

Then open the matching port in your browser.

## Phone cannot reach the server

- Confirm both devices use the same trusted Wi-Fi.
- Use the LAN URL printed in the terminal, not 127.0.0.1.
- Allow Python through your firewall on private networks only.
- Check whether guest Wi-Fi uses client isolation.
- Keep the computer awake.

## Slow or failed generation

Try a smaller model, close other applications, and restart Ollama. CPU generation speed varies greatly with processor, memory bandwidth, model size, quantization, and context length.

## Report a bug

Open a GitHub issue and include your operating system, Python version, Ollama version, model name, and the exact error. Never post API keys, passwords, or private prompts.
