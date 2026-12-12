---
title: "The Topology of an LLM Agent Loop With Tool Use"
url: https://blog.exe.dev/topology
source: crawshaw
kind: post
published: 2026-10-20
words: 1193
tags: [harness, security, sandbox, mcp-vs-cli, cost, models]
signal: 4
read: full
---

Frames any agent as model plus loop plus tools and asks where each runs, with consequences for cost, privacy and blast radius.

## Ideas

- **Describe each agent by its topology: where the model, the loop and the tools run, and reason about cost, capability and security from that.** The loop (about nine lines) defines UX; loop plus tools is the harness; tools may live in a different place via remote MCP, so map where OAuth tokens are held. Source: [The Topology of an LLM Agent Loop With Tool Use](https://blog.exe.dev/topology)
- **Run tools in a VM rather than on your laptop, and decide network and credential access per VM; consider lighter sandboxes (Pyodide, WASM, read-only SQL) for narrow agents.** Local agents widen the blast radius of the "lethal trifecta" (secret leaks from untrusted content). Source: [The Topology of an LLM Agent Loop With Tool Use](https://blog.exe.dev/topology)
- **Own the loop: point your preferred agent at code and observability tools instead of a vendor's embedded agent; store message history in SQLite.** The author finds other people's loops limiting and runs five distinct loops daily (coding agent plus four bespoke ones for alerts, deployment, ops, repo news). Source: [The Topology of an LLM Agent Loop With Tool Use](https://blog.exe.dev/topology)
- **Use local models for private, latency-insensitive batch work (OCR and classification of scanned bills overnight); let users bring their own model subscription so a SaaS does not carry token costs.** Source: [The Topology of an LLM Agent Loop With Tool Use](https://blog.exe.dev/topology)
- **Make products legible to coding agents; the author prefers products he can point an agent at.** ⚠️ Asserted. Source: [The Topology of an LLM Agent Loop With Tool Use](https://blog.exe.dev/topology)
