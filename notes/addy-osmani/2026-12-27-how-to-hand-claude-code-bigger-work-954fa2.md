---
title: "How to hand Claude Code bigger work"
url: https://addyo.substack.com/p/how-to-hand-claude-code-bigger-work
source: addy-osmani
kind: post
published: 2026-12-27
words: 4053
tags: [workflow, testing, harness, subagents, planning, review]
signal: 4
read: full
---

Twelve tips for delegating larger tasks to Claude Code: give it a way to verify its work, ask for outcomes, and decide in advance what you will review. Most are shown on small demo projects.

## Ideas

- **Have one session learn how to start and test the app, and save that as a skill.** `/run-skill-generator` wrote it in about half a minute on a demo server and found on the way that an unknown port request crashed the whole server; `/verify` then checks changes against the running app. Read the skill before committing it.
- **State the outcome and a measurable target, not the steps.** "Get an export of 20,000 readings under 100 ms, same output, tests passing" took a demo CSV export from about 3.2 s to about 40 ms; use `/goal` so another model judges long runs.
- **End a task by asking what access was missing to do it unattended.** On 12 demo crash reports Claude traced 11 to two root causes, fixed both with tests, and listed the access it needed for the twelfth; that list says what to connect next.
- **Have a fresh subagent try to disprove the first one's findings by running the code.** On a demo server the second agent sent bad requests, corrected some claims and confirmed two crashes; keep it for critical code because of the cost.
- **Run tests in a Stop hook that exits 2 on failure, committed in `.claude/settings.json`.** A demo looped when the prompt allowed one file and the fix needed two; Claude Code overrides after eight consecutive blocks (the count resets on any tool use), so start from green tests.
- **Have the agent interview you one question at a time before a long run, each with its best guess.** Ask the design-changing questions first, end with a summary of decisions, and add an `implementation-notes.md` where it records departures and takes the safer option.
- **⚠️ Turn a correction you have made twice into a CLAUDE.md rule or a skill.** Keep CLAUDE.md under about 200 lines, use a skill for whole processes, and prune on model changes with `/doctor prompt-audit CLAUDE.md`.
- **⚠️ Protect folders with a permission deny rule, not auto-mode prose alone.** Auto mode usually approves in-project edits without reading `soft_deny`, so add `Edit(data/tide-archive/**)` to the committed settings and keep the soft rule for shell commands such as `rm`.
- **⚠️ Ask for a review map before reading a large diff.** Have Claude list the hardest-to-undo changes, what it ran for each, what it did not check and its decisions; then repeat one check yourself. In the demo this surfaced a single-dataset comparison and a row-merging quirk.
- **Schedule a boring, reviewable chore as a weekly cloud task, such as fixing the flakiest test.** The prompt requires 20 passes in a row or no PR; Boris Cherny's daily chores made 388 PRs, of which 180 were merged after human review.
