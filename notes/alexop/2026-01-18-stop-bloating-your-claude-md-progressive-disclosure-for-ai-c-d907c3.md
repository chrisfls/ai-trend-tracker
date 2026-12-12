---
title: "Stop Bloating Your CLAUDE.md: Progressive Disclosure for AI Coding Tools"
url: https://alexop.dev/posts/stop-bloating-your-claude-md-progressive-disclosure-ai-coding-tools/
source: alexop
kind: pinnacle post
published: 2026-01-18
words: 2115
tags: [context, skills, memory, harness, prompting, testing]
signal: 5
read: full
---

Argues for a roughly 50-line CLAUDE.md that holds only universal context, with lint/typecheck feedback replacing style prose, gotchas captured in docs through a `/learn` skill, and per-domain agents that fetch current docs.

## Ideas

- **Delete prose about anything a tool can enforce; keep one line, "Run `pnpm lint:fix && pnpm typecheck` after code changes", or use husky to run checks on commit.** He replaced about 200 lines of style rules with the ESLint config; the agent runs the checks and self-corrects (back pressure). Cited guidance: HumanLayer keeps CLAUDE.md under 60 lines, and frontier models follow roughly 150-200 instructions of which the system prompt uses about 50.
- **Capture gotchas with a `/learn` skill that proposes a note in `docs/` and asks for approval before saving.** CLAUDE.md only lists docs and says "IMPORTANT: read the relevant docs before starting any task". Result he reports: the `stem` vs `slug` mistake did not recur, and a new gotcha about leading-slash IDs was captured in one session.
- **Prefer a CLAUDE.md pointer to docs over skills for must-load knowledge.** Skills fire unreliably; he cites Vercel's evals (skills never invoked in 56% of cases, 79% pass at best versus 100% for a compressed docs index in AGENTS.md).
- **Use one specialist agent per domain that fetches the official `llms.txt` docs instead of a documentation MCP like context7.** Avoids tool-definition bloat and runs in its own context window.
- **Add an explicit nudge in the plan for poorly covered domains ("read docs/x-gotchas.md first on any API issue").** He says agents still sometimes skip docs without it.
- **Symlink CLAUDE.md to AGENTS.md so every tool reads one source.** `ln -s CLAUDE.md agents.md`.

Sources: https://alexop.dev/posts/stop-bloating-your-claude-md-progressive-disclosure-ai-coding-tools/
