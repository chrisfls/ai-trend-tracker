---
title: "External sandboxes for coding agents"
url: https://simonwillison.net/2026/Nov/17/external-sandboxes-for-coding-agents/
source: simon-willison
kind: post
published: 2026-11-17
words: 294
tags: [sandbox, security, harness, tools]
signal: 4
read: full
---

An 'external sandbox' pattern: the agent runs outside and sends code execution to a dedicated sandbox server, with a proxy allow-list and credential substitution.

## Ideas

- **Keep the agent outside the sandbox and route all code execution to a sandbox server over a localhost API.** Three reference servers: v86 (Alpine in WebAssembly), Apple Containers, and Quicksand (QEMU); Pi, Claude Code and Codex can be pointed at them. Source: https://simonwillison.net/2026/Nov/17/external-sandboxes-for-coding-agents/
- **Add an HTTP/HTTPS allow-list proxy and credential replacement so the agent can make authenticated calls without seeing the secret.** Proxy is reconfigurable while the sandbox is running. Source: https://simonwillison.net/2026/Nov/17/external-sandboxes-for-coding-agents/
