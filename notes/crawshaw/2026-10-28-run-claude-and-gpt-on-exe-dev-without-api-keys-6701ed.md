---
title: "Run Claude and GPT on exe.dev Without API Keys"
url: https://blog.exe.dev/llms-without-api-keys
source: crawshaw
kind: post
published: 2026-10-28
words: 143
tags: [security, tools]
signal: 2
read: full
---

Release note: connect VMs to model vendors using workload identity federation so agents never hold an API key.

## Ideas

- **Prefer workload identity federation over stored API keys, and have the agent configure it.** Integrations already hide secrets from the agent; federation removes the secret entirely. ⚠️ Feature note, no outcome data. Source: [Run Claude and GPT on exe.dev Without API Keys](https://blog.exe.dev/llms-without-api-keys)
