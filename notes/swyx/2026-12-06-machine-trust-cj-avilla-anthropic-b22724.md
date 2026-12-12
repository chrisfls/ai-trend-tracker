---
title: "Machine Trust — CJ Avilla, Anthropic"
url: https://www.youtube.com/watch?v=_uyN-ie7L9g
source: swyx
kind: video
published: 2026-12-06
words: 4810
tags: [security, sandbox, harness, review]
signal: 4
read: full
---

A framework for agent trust in four layers (model, boundaries, observation, response) with a reference implementation on managed agents: policies that grow and shrink with evidence under a human-signed ceiling.

## Ideas

- **Define a base policy, a human-signed ceiling policy and per-session policies; let sessions request access up to the ceiling and shrink unused access back to base.** Policies are YAML listing domains, paths, HTTP methods and executables; promote access an agent keeps requesting, and drop access (for example GitHub) unused for two weeks. Reference implementation uses NVIDIA OpenShell with managed agents. Source: [Machine Trust](https://www.youtube.com/watch?v=_uyN-ie7L9g).
- **Vault API keys outside both the agent loop and the sandbox and inject them at the egress point.** Also: MCP tunnels so tool traffic skips the public internet, and self-hosted sandboxes. Source: [Machine Trust](https://www.youtube.com/watch?v=_uyN-ie7L9g).
- **Replace click-to-allow with an automatic approver (auto mode) plus offline checks.** Offline: export thousands of sessions, check them against a written policy, flag deviations, then lower the ceiling by hand; OpenTelemetry traces to a monitoring tool with alerts. Source: [Machine Trust](https://www.youtube.com/watch?v=_uyN-ie7L9g).
- **Plan the incident response before it happens: interrupt all agents, revoke keys, sign a tighter ceiling.** Example: sign a policy that removes all allowed network access and apply it across every agent. Source: [Machine Trust](https://www.youtube.com/watch?v=_uyN-ie7L9g).
- ⚠️ **Aim for appropriate trust, not maximum trust, from both ends.** Taken from a 2004 automation-trust paper; too little access means the agent never gets going, too much means unexpected actions. Source: [Machine Trust](https://www.youtube.com/watch?v=_uyN-ie7L9g).
