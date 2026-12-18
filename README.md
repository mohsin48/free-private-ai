# Free Private AI

[![MIT License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Privacy first](https://img.shields.io/badge/focus-privacy--first-7c3aed)](#privacy-first)
[![Contributions welcome](https://img.shields.io/badge/contributions-welcome-brightgreen.svg)](CONTRIBUTING.md)

A practical directory of free and low-cost AI services, local model runners, and privacy considerations. Built for people who want to experiment with AI while understanding where their prompts and files go.

Maintained by [@0x_mohsin](https://x.com/0x_mohsin).

> **Important:** “Free” plans, model availability, retention periods, and training policies change. This repository is an educational starting point, not a legal or security guarantee. Always read the provider's current terms and privacy policy before sending sensitive information.

## Contents

- [Hosted providers](#hosted-providers)
- [Run AI locally](#run-ai-locally)
- [Privacy-first checklist](#privacy-first-checklist)
- [Which option should I use?](#which-option-should-i-use)
- [Examples](#examples)
- [Contributing](#contributing)

## Hosted providers

| Provider | Access | Privacy notes |
|---|---|---|
| [Cloudflare Workers AI](providers/cloudflare-workers-ai.md) | Free allocation and paid usage | Review Cloudflare's current AI and account data terms |
| [Groq](providers/groq.md) | Free developer tier may be available | Check current retention and training terms |
| [OVHcloud AI Endpoints](providers/ovhcloud-ai-endpoints.md) | Offers vary by product/region | Check endpoint-specific data terms |
| [OpenRouter](providers/openrouter.md) | Some models may be free | Policies can differ by upstream provider |
| [Google AI Studio](providers/google-ai-studio.md) | Free tier subject to limits | Review current Gemini API terms and data use |

## Run AI locally

| Tool | Best for |
|---|---|
| [Ollama](local/ollama.md) | Simple local model downloads and API |
| [LM Studio](local/lm-studio.md) | Desktop interface and local OpenAI-compatible server |
| [llama.cpp](local/llama-cpp.md) | Efficient GGUF inference and advanced control |
| [Jan](local/jan.md) | Desktop-first local assistant |
| [GPT4All](local/gpt4all.md) | Beginner-friendly local chat |
| [Open WebUI](local/open-webui.md) | Self-hosted chat interface for local model backends |

## Privacy-first

Local inference can reduce exposure to third-party hosted services, but it is not automatically secure. Your operating system, extensions, logs, backups, network, and model source still matter.

Before using a hosted AI service:
1. Read the current privacy policy and terms for the exact product/API.
2. Check whether prompts are logged, retained, reviewed, or used for model training.
3. Check retention controls, abuse-monitoring exceptions, and regional processing.
4. Avoid passwords, API keys, private keys, personal records, and confidential work.
5. Use synthetic or redacted data when testing.

See the [privacy guide](guides/privacy-basics.md).

## Which option should I use?

- **Want the simplest local setup?** Start with [Ollama](local/ollama.md).
- **Prefer a desktop app?** Try [LM Studio](local/lm-studio.md) or [Jan](local/jan.md).
- **Need a hosted API?** Compare the provider pages and verify their current policies.
- **Need a web chat UI for your own server?** See [Open WebUI](local/open-webui.md).
- **Have limited hardware?** Use a small quantized model or a hosted service with non-sensitive test data.

## Quickstart

For a local API using Ollama:

```bash
ollama pull llama3.2
ollama run llama3.2
```

Then try the [Python example](examples/python-example.py) or [curl example](examples/curl-example.sh). Model names and hardware requirements vary.

## Provider data

The structured directory is in [data/providers.json](data/providers.json). Privacy statements are deliberately cautious: verify them against the provider's current official documentation before relying on them.

## Contributing

Corrections and new providers are welcome. Please include official links and a date checked. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT. See [LICENSE](LICENSE).
