---
title: "--help on your CLI is all you need for LLM context until you don't."
url: https://ghuntley.com/tier/
source: ghuntley
kind: post
published: 2026-10-09
words: 529
tags: [mcp-vs-cli, tools, evals, prompting]
signal: 4
read: full
---

Argues a CLI with a good `--help` replaces an MCP server or skill pack for agents, and that tool vendors should optimise help text and docs for models.

## Ideas

- **Ship a CLI instead of an MCP server or skill pack, and optimise its `--help` text.** Models already drive well-known CLIs like `gh` from the prompt alone because the behaviour is in the weights; new tools need a good help tree to get close.
- **Measure help text with a loop: have a model walk the help verb across all subverbs and tune wording to reach the outcome in the fewest tool calls.** He says this can be automated as an auto-research loop; no numbers given.
- ⚠️ **Make docs answerable in a single web search so an agent never has to crawl them.** Asserted.

Sources: https://ghuntley.com/tier/
