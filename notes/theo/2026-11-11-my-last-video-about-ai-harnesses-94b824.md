---
title: "My last video about ai harnesses"
url: https://www.youtube.com/watch?v=ebILGCoN4UU
source: theo
kind: video
published: 2026-11-11
words: 10185
tags: [harness, tools, mcp-vs-cli, skills, models]
signal: 3
read: full
---

Theo argues harness choice now matters little (a 3-5% gap), explains interface vs harness vs tools vs MCP, and says his app is an interface over several harnesses.

## Ideas

- **Do not switch harnesses for a few-percent benchmark win; pick on model and price.** Theo says the gap between running OpenAI models in Claude Code versus Codex is roughly 3-5%, and models are increasingly trained on their own harness's data, so each lab's model should behave best in its own harness (⚠️ asserted, no benchmark shown).
- **Expose cross-harness capabilities over MCP and keep the code in your own app, rather than writing a tool per harness.** His app's MCP lets one harness's agent search history from other harnesses, message other threads and spawn subagents on any harness; tools must be shipped inside each harness, MCP is just a contract (⚠️ design argument).
- **Carry skills and plugin config across harnesses.** He reports users switching from Claude to Codex in his app and finding their skills missing, because skills live in each harness's own setup; implication is that a stack should keep one skill source that every harness reads.
- **Let an agent add tracing and alerting to a failing system and write the report.** He says Claude, after he noticed failures in a vendor's pipeline, added monitoring and tracing to the backend, found which regions and conditions failed, and produced a report the vendor thanked him for (⚠️ single anecdote).
- ⚠️ **Define an agent as files in a project: an instruction file, a skills folder, TypeScript tools, a sandbox directory, channels, connections and subagents.** From the sponsor's framework (Vercel's Eve), shown as an example of defining an agent by folder layout; no results given.
