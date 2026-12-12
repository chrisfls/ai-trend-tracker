---
title: "Claude Code is My Computer"
url: https://steipete.me/posts/2025/claude-code-is-my-computer
source: steipete
kind: pinnacle post
published: 2025-06-03
words: 1120
tags: [harness, security, workflow, context, tools]
signal: 3
read: full
---

Describes running Claude Code with permission prompts disabled as a general computer interface, backed by frequent snapshots, and the tasks it handles.

## Ideas

- **Run the agent without permission prompts and rely on snapshots as the safety net.** The author aliases `cc` to `claude --dangerously-skip-permissions`, keeps hourly Arq snapshots plus a clone, and reports zero incidents in two months and about an hour saved per day. ⚠️ Self-reported, small sample, the docs recommend this only in sandboxes. Source: [Claude Code is My Computer](https://steipete.me/posts/2025/claude-code-is-my-computer)
- **Delegate git end to end with one phrase: "commit everything in logical chunks", which stages, writes messages, pushes, opens PR, watches CI and fixes failures; it also resolves merge conflicts.** He has not typed `git commit -m` in weeks. Source: [Claude Code is My Computer](https://steipete.me/posts/2025/claude-code-is-my-computer)
- **Use the agent as the general machine interface for setup chores: restore a new Mac from a backup disk, set code signing and notarization, change OS defaults.** Mac restore plan and execution took under an hour; macOS Automator MCP server proposed for the remaining GUI step. ⚠️ Anecdotes. Source: [Claude Code is My Computer](https://steipete.me/posts/2025/claude-code-is-my-computer)
- **Batch-convert content with one prompt and validate in the same run.** Example: ~40 Jekyll posts to MDX with images copied and redirects preserved, merge-ready branch in 20 minutes. Source: [Claude Code is My Computer](https://steipete.me/posts/2025/claude-code-is-my-computer)
- **Keep a `CLAUDE.md` at the repo root with project context; prefix with `!` to run a known command directly without waiting for model tokens.** He sees fewer clarifying questions with the file. ⚠️ Asserted. Source: [Claude Code is My Computer](https://steipete.me/posts/2025/claude-code-is-my-computer)
