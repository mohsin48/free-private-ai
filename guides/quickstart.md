# Quickstart

## Option A: local with Ollama

1. Install Ollama from https://ollama.com/.
2. Open a terminal.
3. Pull a small model supported by your hardware:

```bash
ollama pull llama3.2
```

4. Start a chat:

```bash
ollama run llama3.2
```

5. Try the Python or curl example in this repository.

## Option B: hosted API

1. Choose a provider from the [provider directory](../README.md#hosted-providers).
2. Read its current pricing, privacy policy, and API terms.
3. Create an API key.
4. Store it in an environment variable, never in source code.
5. Use the provider's current model ID from its console/docs.
6. Test only with non-sensitive data.

## Troubleshooting

- **Out of memory:** use a smaller or more heavily quantized model.
- **Slow responses:** reduce context length and concurrent requests.
- **Authentication error:** check the environment variable and key permissions.
- **Model not found:** model identifiers change; copy the current ID from official docs.
