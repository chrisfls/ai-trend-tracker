---
title: "So about Antigravity..."
url: https://www.youtube.com/watch?v=jI25v3pp5aY
source: theo
kind: video
published: 2026-12-01
words: 3676
tags: [harness, security, tools]
signal: 2
read: full
---

Theo recounts the scare that using a Google coding agent from a third-party app could get a whole Google account banned, and the terms-of-service update that now allows calling that vendor's agent harness from other harnesses, with penalties limited to that product.

## Ideas

- **Integrate a vendor's subscription by driving its official CLI or ACP binary, not by reusing its auth tokens through a shim.** The harness (T3 Code) launches the vendor's own binary over ACP, which Google's staff endorsed; a rival community plugin that passed auth to an endpoint not meant for direct access was the thing under crackdown. The vendor then amended its terms to explicitly allow calling its harness from other harnesses, with violations affecting only that product and an appeal path. Evidence is a policy change and employee statements, no technical test.
- **Check what an orchestrator calls beyond the official CLI.** Google asked the tool to stop calling one undocumented usage API with the agent's auth, because the CLI and ACP did not expose it; the tool removed its usage tab until a supported route exists. ⚠️ Single vendor case.
