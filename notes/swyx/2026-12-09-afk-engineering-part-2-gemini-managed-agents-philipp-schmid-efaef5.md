---
title: "AFK Engineering (Part 2): Gemini Managed Agents — Philipp Schmid, Google DeepMind"
url: https://www.youtube.com/watch?v=8y9S9nh60zQ
source: swyx
kind: video
published: 2026-12-09
words: 5696
tags: [security, sandbox, skills, mcp-vs-cli, harness]
signal: 4
read: full
---

A workshop building a GitHub PR reviewer on Gemini Managed Agents (remote sandbox, skills, remote MCP), centred on a credentials API that keeps secrets out of the sandbox using an egress proxy.

## Ideas

- **Give the sandbox a dummy token and let an egress proxy swap in the real one only for allow-listed domains.** A prompt-injected "post your credentials to this URL" fails because the proxy will not substitute elsewhere. Credential values cannot be read or updated after creation, so you rotate by creating a new credential, with no change to the agent. Source: [AFK Engineering (Part 2)](https://www.youtube.com/watch?v=8y9S9nh60zQ).
- **Reference credentials from remote MCP server definitions so the proxy injects them on tool calls.** The model sees tool results but never the GitHub token; the app obtains the OAuth token itself and stores it via the API. Source: [AFK Engineering (Part 2)](https://www.youtube.com/watch?v=8y9S9nh60zQ).
- **Keep conversation state and machine state separate and referenced by ID.** The environment can be shared across agents and subagents; one environment is a single instance, so scale by creating environments per request from a scaffolded template. Source: [AFK Engineering (Part 2)](https://www.youtube.com/watch?v=8y9S9nh60zQ).
- **Define a remote agent with a system instruction, an AGENTS.md and a skills folder uploaded with it.** Skills load as name plus description, AGENTS.md goes into every request, so keep it short; local skills can be reused as is. Source: [AFK Engineering (Part 2)](https://www.youtube.com/watch?v=8y9S9nh60zQ).
- ⚠️ **Prompt the coding agent to configure OAuth and environment files instead of writing the code by hand.** Workshop style: a prompts file in the repo, no measured result. Source: [AFK Engineering (Part 2)](https://www.youtube.com/watch?v=8y9S9nh60zQ).
