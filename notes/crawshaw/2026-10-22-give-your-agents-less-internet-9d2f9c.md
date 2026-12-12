---
title: "Give Your Agents Less Internet"
url: https://blog.exe.dev/internet-disconnect
source: crawshaw
kind: post
published: 2026-10-22
words: 729
tags: [security, sandbox, tools, evals]
signal: 5
read: full
---

Describes limiting an agent VM's outbound internet to attached integrations only, enforced at packet level, and how the authors red-teamed it with frontier models.

## Ideas

- **Filter agent egress at the packet level and allow only attached integrations (`ssh exe.dev egress VM integrations`), not at a higher layer.** Agents "have memorized DNS" and can find proxies, so the authors run their own DNS servers to block request smuggling; a sample shows `curl` failing to resolve until an http-proxy integration is attached. Source: [Give Your Agents Less Internet](https://blog.exe.dev/internet-disconnect)
- **Pen test the sandbox with frontier models.** The agents found a surprising number of escapes, all via vendor server-side tools (web search and similar) in model requests; the fix was to disable server-side web tools on requests through the LLM gateway when egress is integrations-only. Several models on one VM also claimed each other's discoveries. Source: [Give Your Agents Less Internet](https://blog.exe.dev/internet-disconnect)
- **Treat integrations as part of the trust envelope: check whether an integration can proxy other uses, and remember each read is a write to someone's logs.** For finer control, put a filtering proxy VM behind a peer integration. ⚠️ Threat-model guidance; the authors say it guards against accidents, not a determined attacker. Source: [Give Your Agents Less Internet](https://blog.exe.dev/internet-disconnect)
