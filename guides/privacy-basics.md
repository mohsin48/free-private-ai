# Privacy basics for AI

This guide is educational, not legal advice or a security certification.

## Understand the request path

A prompt may pass through your app, proxy, AI platform, model host, logging systems, safety systems, and third-party tools. Identify every service that can receive the data.

## Hosted AI checklist

Before using a hosted API, find answers to these questions in current official terms:

- Are prompts and outputs stored? For how long?
- Are they used to train or improve models?
- Can authorized staff review them for abuse or support?
- Are there controls to disable retention or training?
- Which subprocessors and regions are involved?
- What happens to data after account deletion?
- Do free and paid tiers have different terms?

If an answer is unclear, assume the data is not suitable for sensitive use.

## Local AI checklist

- Download software and models from trusted sources.
- Verify model licenses and file integrity where possible.
- Keep your operating system and runtime updated.
- Restrict local API access to localhost.
- Encrypt disks and backups.
- Be careful with plugins, browser access, and tools that can make network requests.
- Do not expose a local server publicly without authentication and transport security.

## Safe testing

Use synthetic names, fake API keys, and redacted documents. Never paste passwords, seed phrases, private keys, access tokens, or confidential records into an AI prompt.

## Remember

“Local” describes where inference runs; it does not guarantee that every part of an application is offline. “No training” does not necessarily mean “no retention.”
