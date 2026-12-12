---
title: "What is a \"harness\"?"
url: https://t3.gg/blog/post/what-is-a-harness
source: theo
kind: post
published: 2026-10-22
words: 1393
tags: [harness, tools, mcp-vs-cli, workflow]
signal: 3
read: full
---

An explainer that separates the interface (TUI, GUI) from the harness (tools, call syntax, parser, result feedback loop) and says an agent is an LLM plus a harness configuration.

## Ideas

- **Keep custom behaviour outside the harness and expose it to any harness through an MCP server, not as a plugin per harness.** Theo's T3 Code keeps its multi-harness subagent feature in its own code and offers it over MCP, so Claude Code, Codex, Pi and others can use it or ignore it; he frames MCP as a cookbook handed to the kitchen. This is his architectural reasoning, with no measurements (⚠️).
- **Define an agent as a harness configuration, and vary agents through tools, instructions and MCP servers rather than separate harnesses.** Stated as a definition; useful when deciding what a stack should own (⚠️).
- **Separate the UI from the harness so the same harness can sit behind several apps.** Examples he gives: the Agent SDK and Codex App Server behind T3 Code, the Cursor harness behind another bot, Pi behind OpenClaw (⚠️ author's account).
