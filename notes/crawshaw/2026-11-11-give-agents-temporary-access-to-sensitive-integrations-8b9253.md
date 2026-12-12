---
title: "Give Agents Temporary Access to Sensitive Integrations"
url: https://blog.exe.dev/step-up-integrations
source: crawshaw
kind: post
published: 2026-11-11
words: 266
tags: [security, tools, harness]
signal: 4
read: full
---

Describes a "step-up" mode for agent integrations: the first use returns an approval link and a human grants temporary access (10 minutes to a day).

## Ideas

- **Gate high-value credentials (production access) behind a human approval link that grants time-limited access, while still keeping the secret out of the VM.** Added with `--stepup web`; the agent's call returns an approval URL, which grants 10 minutes, 1 hour, 6 hours or a day. ⚠️ Feature description, no outcome data. Source: [Give Agents Temporary Access to Sensitive Integrations](https://blog.exe.dev/step-up-integrations)
