---
title: "Claude Skills are awesome, maybe a bigger deal than MCP"
url: https://simonwillison.net/2025/Oct/16/claude-skills/
source: simon-willison
kind: pinnacle post
published: 2025-10-16
words: 1979
tags: [skills, mcp-vs-cli, context, sandbox, tools]
signal: 5
read: full
---

Argues skills (markdown plus optional scripts, discovered via frontmatter) are simpler and cheaper in tokens than MCP and may matter more.

## Ideas

- **Load only skill frontmatter at session start and the full file on demand.** Author notes each skill costs a few dozen tokens up front; the harness scans YAML descriptions and reads details only when a task matches. Source: https://simonwillison.net/2025/Oct/16/claude-skills/
- **Prefer a CLI or a skill over an MCP server.** Author says GitHub's official MCP alone consumes tens of thousands of tokens, whereas models can call `cli-tool --help`, and skills need not even build the CLI. Source: https://simonwillison.net/2025/Oct/16/claude-skills/
- **Bundle validator scripts inside a skill so the model can self-check output.** Example: slack-gif-creator includes a size-check function (Slack limit 2MB); the model verifies the file and retries smaller. Source: https://simonwillison.net/2025/Oct/16/claude-skills/
- **Treat skills as portable markdown: point any coding agent at SKILL.md.** Author notes Codex CLI or Gemini CLI can follow `read pdf/SKILL.md` with no baked-in skills support. Source: https://simonwillison.net/2025/Oct/16/claude-skills/
- **Pair skills with a sandboxed coding environment; skills need a filesystem and command execution.** Author flags prompt injection as the open risk and says safe sandboxes are the work to do. ⚠️ His prediction of a 'Cambrian explosion' of skills is an assertion. Source: https://simonwillison.net/2025/Oct/16/claude-skills/
