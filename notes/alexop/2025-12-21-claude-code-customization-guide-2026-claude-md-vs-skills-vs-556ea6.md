---
title: "Claude Code Customization Guide (2026): CLAUDE.md vs Skills vs Subagents"
url: https://alexop.dev/posts/claude-code-customization-guide-claudemd-skills-subagents/
source: alexop
kind: pinnacle post
published: 2025-12-21
words: 3430
tags: [skills, subagents, context, harness, prompting]
signal: 3
read: full
---

Solves one problem (stale library docs for Dexie.js) four ways, with CLAUDE.md, a slash command, a subagent and a skill, and compares trade-offs. Concludes subagents win for doc-fetching because they keep the main context clean.

## Ideas

- **Put doc-fetching in a dedicated subagent: it fetches the library's `llms.txt` index, reads only the relevant pages, and returns a distilled answer.** The `dexie-db-specialist` prompt makes the fetch a non-negotiable first step. Reported benefit: the main thread is not flooded with page reads; main trade-off is a heavier launch and summary-only results.
- **Do not rely on CLAUDE.md alone for "fetch the docs first" rules.** His table lists context drift in long sessions and no enforcement as the cons; ⚠️ asserted rather than measured.
- **Encode multi-agent research as a slash command: launch web, Stack Overflow and codebase Explore subagents in parallel in one message, then write a dated `docs/research/YYYY-MM-DD-<slug>.md`.** The command includes the document template and guidelines.
- **Smoke-test subagent plumbing with a tiny skill that spawns a read-only general-purpose subagent and reports success or failure.** Gives the most likely fix (tool permissions, Task disabled) if it fails.
- **Use plan mode's Explore-style subagent for repo scanning, and nested CLAUDE.md files that load only when files in that directory are read.** Keeps the main context lean until needed.

Sources: https://alexop.dev/posts/claude-code-customization-guide-claudemd-skills-subagents/
