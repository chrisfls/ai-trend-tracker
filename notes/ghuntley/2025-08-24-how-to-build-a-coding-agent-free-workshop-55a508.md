---
title: "how to build a coding agent: free workshop"
url: https://ghuntley.com/agent/
source: ghuntley
kind: pinnacle post
published: 2025-08-24
words: 4137
tags: [harness, tools, context, mcp-vs-cli, models, career]
signal: 4
read: full
---

A workshop transcript that builds a coding agent in about 300 lines of Go: a chat loop plus five tools (read, list, bash, edit, ripgrep search). Along the way it states rules about context budget, MCP and model roles.

## Ideas

- **Build a minimal agent yourself from five tools: read_file, list_files, bash, edit_file, code_search (ripgrep).** Each tool is a function plus a description "billboard"; the loop executes the tool the model asks for and feeds the result back. He demonstrates each step live (riddle, fizzbuzz run to verify), and says every commercial harness is this loop plus prompt tuning.
- **Use one context window for one activity and clear it between tasks.** Mixing an API task with unrelated research bleeds into later output; treat the window like a Commodore 64 with about 176k usable of a 200k window after system and harness prompts.
- **Budget tool definitions: audit how many tokens installed MCP servers add.** He cites a case of 76k tokens of MCP tools leaving 100k usable and says the more you allocate the worse the output; a tool is "a function with a billboard on top".
- **Pair an agentic model with an "oracle": wire a stronger reasoning model in as a tool for planning, checking and research.** In Amp, GPT is exposed as a tool the Sonnet-class model calls. He frames models as agentic, oracle, high-safety or low-safety, and picks the agentic model for the main loop.
- ⚠️ **Tune the harness prompt (OS, tool registrations, operating guidance) with evals, since guidance is only guidance.** Stated, with pointers to other open source agents, not demonstrated.

Sources: https://ghuntley.com/agent/
