---
title: "What if you don't need MCP at all?"
url: https://mariozechner.at/posts/2025-11-02-what-if-you-dont-need-mcp/
source: mario-zechner
kind: pinnacle post
published: 2025-11-02
words: 2997
tags: [mcp-vs-cli, tools, context, skills, harness]
signal: 5
read: full
---

Replaces browser MCP servers with four tiny Node scripts (start, navigate, eval, screenshot) described in a 225-token README that the agent reads on demand, and shows how easily the agent adds new tools.

## Ideas

- **Replace a general MCP server with a handful of CLI scripts plus a short README the agent reads only when needed.** Playwright MCP is 21 tools and 13.7k tokens (6.8 percent of context); Chrome DevTools MCP is 26 tools and 18.0k tokens (9.0 percent); his README is about 225 tokens for start, nav, eval and screenshot scripts over Puppeteer Core.
- **Choose composability: tools that write to files or chain in one bash command keep output out of the context.** MCP results must pass through the agent's context; with scripts you can also change the output format when it is not token efficient.
- **Have the agent build the extra tool you need and add it to the README.** He added an element picker (human clicks DOM nodes, tool returns tag, id, class, text, parents) and an HTTP-only cookies tool in about a minute each, for a Hacker News scraper demo.
- **Keep tools in a separate `agent-tools` folder on PATH via an alias, prefix script names with the tool name, and reference READMEs with `@README.md` via `/add-dir`.** He prefers this to skill auto-discovery, which he found unreliable, and notes skill frontmatter costs tokens in every session; one README line says scripts are globally available so the agent need not change directory.
- ⚠️ **Prefer ad hoc README loading to a skills system where portability across agents matters.** Asserted; he acknowledges skills add progressive disclosure and reach non-technical users.

Sources: https://mariozechner.at/posts/2025-11-02-what-if-you-dont-need-mcp/
