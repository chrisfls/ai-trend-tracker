---
title: "pooling OpenAI subscriptions and bypassing regional inference capacity limits"
url: https://ghuntley.com/underclass/
source: ghuntley
kind: post
published: 2026-10-17
words: 599
tags: [tools, security, cost, harness]
signal: 2
read: full
---

Releases three composable local proxies: one pooling many ChatGPT subscriptions, one scrubbing secrets from requests, and an experimental one routing requests to inference regions through Tailscale-tagged VMs.

## Ideas

- **Put a local LLM proxy in front of the model that scans requests and attachments for secrets and redacts them before they leave.** He built Preflight last month and chains it with the pooling proxy; no leak-rate numbers.
- ⚠️ **Route requests to a region with spare inference capacity via geo-routing proxies over a Tailscale network.** Experimental prototype; the author does not yet know if it works.

Sources: https://ghuntley.com/underclass/
