---
title: "vercel-labs/agent-skills: 1 commit to skills/"
url: https://github.com/vercel-labs/agent-skills/compare/5a37a6329fba...18e8440f8e9e
source: vercel-labs
kind: repo changes
published: 2026-12-11
words: 7855
tags: [skills, context, harness, cost]
signal: 4
read: full
---

Vercel Labs renamed the compiled rule document that ships beside four of its skills from `AGENTS.md` to `REFERENCE.md`, so that agent harnesses stop loading it into context on their own. The skills' `SKILL.md` files changed only in the pointer to that document.

## Ideas

- **Name a skill's large compiled rule document `REFERENCE.md`, not `AGENTS.md`, so the harness does not load it automatically.** The commit "Use REFERENCE.md files instead of AGENTS.md to not leak tokens (#388)" deletes `AGENTS.md` from `composition-patterns` (946 lines), `react-best-practices` (3,810), `react-native-skills` (2,897), `react-view-transitions` (1,380) and `vercel-optimize` (48), about 9,000 lines in all. In each `SKILL.md`, the "Full Compiled Document" section changed from "For the complete guide with all rules expanded: `AGENTS.md`" to "`REFERENCE.md`". The skill still points at the full guide, but only an agent that follows the pointer reads it. The commit gives the reason, token leakage, and reports no measurement. The diff in the item is cut at 60,000 of 281,051 characters, so the README and `REFERENCE.md` changes are not shown.
