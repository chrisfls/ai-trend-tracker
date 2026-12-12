---
title: "Claude Code Explained (2026): MCP, Skills, Subagents, Hooks & Plugins"
url: https://alexop.dev/posts/understanding-claude-code-full-stack/
source: alexop
kind: pinnacle post
published: 2025-11-09
words: 3233
tags: [skills, subagents, harness, context, mcp-vs-cli]
signal: 3
read: full
---

A reference tour of Claude Code's extension layers (CLAUDE.md, skills, subagents, hooks, plugins, MCP, scheduled tasks) with frontmatter tables and a decision guide for choosing between them. Familiar to anyone already building a stack.

## Ideas

- **Pick the extension mechanism by trigger and cost: CLAUDE.md for always-on context, hooks for automatic enforcement, skills for loaded-on-match workflows, subagents for isolated parallel work, MCP for external systems.** His decision table maps examples ("never use `any`" = hook; commit messages = manual skill; parallel Jira and security checks = subagents).
- **Set `disable-model-invocation: true` on skills with side effects (deploy, commit), `user-invocable: false` for background knowledge, and `context: fork` with `agent: Explore` for isolated research.** Frontmatter table lists `paths` globs, `allowed-tools`, model overrides and argument substitution.
- **Use a PostToolUse hook on `Edit|Write` that runs a fast linter for the edited file types.** Example script reads `tool_input.file_path` with jq and runs `pnpm lint:fast` on js/ts/vue files.
- **Give parallel subagents `isolation: worktree` so they edit isolated repo copies, and restrict each subagent's tools, with haiku for simple tasks.** Reported as features; no results.
- **Split planning and implementation into separate fresh chats, with a `/load-context` skill and a plan file carried between them.** Sketch of his workflow; ⚠️ no results given.

Sources: https://alexop.dev/posts/understanding-claude-code-full-stack/
