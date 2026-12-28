---
title: "steipete/agent-scripts: 4 commits to skills/, AGENTS.MD"
url: https://github.com/steipete/agent-scripts/compare/ee5f52261134...77fc218f56e3
source: steipete
kind: repo changes
published: 2026-12-27
words: 6541
tags: [skills, prompting, workflow]
signal: 2
read: full
---

Mostly helper-script fixes, with small `SKILL.md` edits that now state what each helper does by default, how it fails and how to read its output. No `AGENTS.MD` change appears in the diff.

## Ideas

- **State in `SKILL.md` the output format and defaults that an agent would otherwise guess.** `skills/native-app-performance/SKILL.md` went from "symbolicate and rank top app frames" to naming the half-open `__TEXT` range and saying to read the output as CSV "because symbols can contain commas". `skills/openclaw-relay/SKILL.md` now says session summaries hold the last six entries and `--limit 0` omits the text but keeps the total.
- **Give a paid or side-effecting skill a free preview, and name it in the skill.** `skills/openai-image-gen/SKILL.md` replaced "Needs env: `OPENAI_API_KEY`" with the key for generation plus `--dry-run`, which needs no key, network or output files. `gen.py` now checks the key and creates the output folder only after the dry-run exit, with a test for it.
- **Write the exact recovery command for a known environment failure.** `skills/project-structure/SKILL.md` said `map.ts` falls back to the skill folder's `typescript` package. It now says that for TypeScript 7, or a target without the compiler API, run `bun install --frozen-lockfile` in agent-scripts to get the TypeScript 6 parser.
