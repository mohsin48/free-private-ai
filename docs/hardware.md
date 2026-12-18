# Hardware guide

Free Private AI delegates inference to Ollama. It does not bundle a model, and it cannot promise a particular speed on every computer.

## Starting recommendations

| Available system memory | Try first | Notes |
|---|---|---|
| 8 GB RAM | 1B–3B quantized model | Close other apps; keep context modest |
| 16 GB RAM | 3B–4B quantized model | A 7B model may run with trade-offs |
| 32 GB+ RAM | 7B–14B quantized model | Actual performance depends on CPU and quantization |

These are rough starting points, not minimum specifications. Model memory use includes weights, context/KV cache, runtime overhead, and other applications.

## No dedicated GPU?

Ollama can use CPU inference when a supported GPU is unavailable. It may be slower, but small models can still be useful for summarising, drafting, brainstorming, and simple coding help.

For a PC with 16 GB RAM and no dedicated GPU, start with:

```bash
ollama pull qwen2.5:3b
```

If performance is poor, try a smaller model or lower context length. Close browser tabs and other memory-heavy apps.

## Before downloading

- Read the model card and license.
- Check the download size and hardware requirements.
- Prefer quantized builds appropriate for your runtime.
- Keep enough free disk space for model files.
- Never assume a model is safe or accurate just because it runs locally.
