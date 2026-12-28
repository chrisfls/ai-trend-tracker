---
title: "garrytan/gstack: 50 commits to *SKILL.md.tmpl"
url: https://github.com/garrytan/gstack/compare/e22938fe217e...126c6751e644
source: garry-tan
kind: repo changes
published: 2026-12-28
words: 10585
tags: [skills, prompting, review, workflow, cost, subagents]
signal: 4
read: full
---

gstack shrank its skills: several long multi-phase pipelines became one short page, and the QA and design-review skills were removed because plain requests did as well for the same money. The diff is cut at 60,000 characters, so the changes after `careful` were not visible.

## Ideas

- **Delete a skill when a plain request does as well for the same money.** The router `SKILL.md.tmpl` sent test and QA requests to `/qa` and `/qa-only`; it now says to run the app, use it like a person and report what you saw, and names that comparison as the reason for removal.
- **Say what a removed skill meant, for people who still name it.** The router tells the agent to say in one line that it is gone, then do that test (`/qa` meant test and fix, `/qa-only` report only), and that a user's own skill of the same name still runs.
- **Replace a multi-phase review pipeline with one pass and one outside read.** `autoplan/SKILL.md.tmpl` ran CEO, design, DX and eng phases with loaded section files; the default is now one pass with no subagent, one read by another model family with every point answered `fixed` or `kept` with a reason, and one approval step. More reviewers only on request.
- **Skip the plan for a bug fix and start with a failing test.** The same skill replaced its small-feature question (three files or fewer) with this branch.
- **Never let the writing model stand in as the second model.** If the other model is not set up or the call fails, the run goes on to approval and says why.
- **Review only what cannot be undone, and test the rest.** The new `captain/SKILL.md.tmpl` requires a second-model read for data loss, access, spending, publishing or harm; other changes get tests, CI and an undo note. The old page ran merge trains, READY blocks and slot calls.
- **Have the author of a change land it.** Workers test, open the PR, merge the exact commit with `--match-head-commit` once required checks pass (after the owner allows it), then use the change once on the base branch; before, only the controller could merge.
- **Set a daily spending limit and derive the worker count from it.** Workers start only through a script that runs a money check and refuses with no limit or unreadable spend; the page states it does not stop workers already running.
- **Add a new rule only by replacing an old one.** The captain page caps rules at one page, saves shared rules at most once a day because every thread rereads them, and starts new work in a fresh thread with goal, owned files and done condition.
- **Require asking before any row-deleting SQL, through any tool.** `careful` asked only on `DELETE` without `WHERE`; it now asks for every `DELETE`, with the row count and dependencies shown, and says the hook never sees MCP tools or SQL files.
