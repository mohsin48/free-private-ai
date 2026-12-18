# OpenRouter

Official docs: https://openrouter.ai/docs

OpenRouter provides a unified API for accessing models from multiple providers.

## Access and limits

Some models may be listed with free access, but availability, rate limits, and routing can change. Check the model listing and pricing page before use: https://openrouter.ai/models

## Privacy checklist

OpenRouter is a routing layer and requests may be handled by the selected upstream model provider. Privacy terms can therefore depend on provider, model, routing configuration, and account settings.

- Review OpenRouter's privacy policy and data policy.
- Check the upstream provider's policy for the selected model.
- Inspect any data-collection or privacy filters available in model/router settings.
- Do not assume that choosing a free model means prompts are not retained or used for training.

## Quick start

Create an API key in your OpenRouter account and set:

```bash
export OPENROUTER_API_KEY="YOUR_API_KEY"
```

Use the model slug currently shown in the model catalog.

## Notes

For sensitive workloads, evaluate the complete request path, not only the OpenRouter account policy.

_Last reviewed: 2026-12-18. Re-check official documentation before use._
