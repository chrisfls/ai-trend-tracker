---
title: "anthropics/skills: 1 commit to skills/"
url: https://github.com/anthropics/skills/compare/c82f95bc9d46...719bc4d77075
source: anthropic-skills
kind: repo changes
published: 2026-12-22
words: 9432
tags: [skills, prompting, models, harness]
signal: 3
read: full
---

The `claude-api` skill was updated for new models, async tools and Rust guides; in how it is written, shared facts are stated once, detail moves into referenced files and several instructions got tighter. The diff is cut at 60,000 characters, so most changed files were not visible.

## Ideas

- **Write skill questions to fit the question tool's option limit.** `skills/claude-api/SKILL.md` told the agent to use AskUserQuestion with eight language options; it now gives four, "its limit", and says to name the other languages in the question text.
- **Say when to leave an existing value alone, not only what to default to.** The skill said unfamiliar model IDs are real; it now adds that existing code keeps its model ID, even an unlisted one, unless it is retired, returns a 404 or the user asks to switch.
- **State shared behaviour once under the current items and compress the older ones.** Separate long sections for Opus 5.5 and Sonnet 5.5 became one "On both:" list for the 5.6 models, and a short "still served" paragraph that points to the migration guide.
- **Keep a routing table's conditions in the guide each row loads.** The `harness-audit` row said to change `effort` or caps only where the target rejects the old value; it now says "only in the cases its guide names". A new `user-profiles` row loads its own file in place of the usual pre-flight sections.
- **Check the stop reason before acting on a response.** The default streaming rule went from "check `max_tokens` / `refusal` stop reasons before running tools" to the allow-list "run tools only when `stop_reason` is `tool_use`".
