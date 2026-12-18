# Cloudflare Workers AI

Official docs: https://developers.cloudflare.com/workers-ai/

Cloudflare Workers AI provides hosted inference through Cloudflare's developer platform.

## Access and limits

Cloudflare documents a daily allocation of **10,000 Neurons per day** on its free Workers AI offering (subject to current account and product terms). Usage beyond included allocation may be billable. Confirm current limits in your Cloudflare dashboard before building around them.

## Privacy checklist

- Review Cloudflare's current Privacy Policy, Workers AI documentation, and applicable service-specific terms.
- Do not assume that all prompts are excluded from logs or abuse monitoring.
- Confirm retention, processing region, and training-use terms for the exact service and account configuration.
- Treat data sent to an API as disclosed to a third-party processor.

## Quick start

Create an API token with the required Workers AI permissions and use the account-specific endpoint shown in the official dashboard/docs.

```bash
export CLOUDFLARE_ACCOUNT_ID="YOUR_ACCOUNT_ID"
export CLOUDFLARE_API_TOKEN="YOUR_API_TOKEN"
```

See the [official Workers AI getting started guide](https://developers.cloudflare.com/workers-ai/get-started/rest-api/).

## Notes

- Model identifiers and API routes can change; copy the current values from official docs.
- Never commit API tokens.
- This page is informational and does not guarantee a particular retention or training policy.

_Last reviewed: 2026-12-18. Re-check official documentation before use._
