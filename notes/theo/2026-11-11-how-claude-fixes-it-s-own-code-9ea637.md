---
title: "How Claude Fixes It's Own Code"
url: https://www.youtube.com/watch?v=TFCDWrEBaFM
source: theo
kind: video
published: 2026-11-11
words: 9310
tags: [review, testing, workflow, harness, evals, skills]
signal: 5
read: full
---

Theo reads Anthropic's post on how the Claude Code team reviews agent-written code at volume, and adds his own practice. Core idea: automate verification and review in layers, protect human attention, and make reviews converge.

## Ideas

- **Verify before review, then run a fresh-context subagent review, then a multi-agent AI review whose findings are voted on before posting.** Anthropic: verification (tests, build, screenshots) and a subagent diff review precede the PR; the review spawns several bug-hunting agents, a separate group votes on each finding, survivors are tagged important/nit/pre-existing and ranked; every finding must be fixed or closed with a reason. They report substantive review comments on internal PRs rising from 16% to 54%, and merged PRs more than doubling while reverts fell over 40%.
- **Make reviews converge: cap rounds, re-review diffs only, ban repeat findings, and use a score threshold instead of comment counts.** Anthropic added a round cap, diff-only re-review, and no repeated findings, cutting PRs needing 5+ rounds from 9% to 1.5% and mean rounds from 2.08 to 1.32. Theo's own council review loop ran 4 days and grew a PR to about 80,000 lines before he stopped it; he now has reviewers score 1-10 and sets a bar, and plans short circuits in skills.
- **Fix a repeated agent mistake at the highest layer that works: code or architecture first, then linters and type checks, and only then CLAUDE.md, review.md or skills.** Theo disagrees with Anthropic's "put it in a skill, lint rule or instruction file" ordering; his team's agent file changes about once a day, mostly when the repo itself changes. Anthropic's complement: short per-area review.md files saying what failure looks like ("docs: it lies, config: it misroutes").
- **Turn incidents and reverts into a daily eval set for the reviewer, and measure its noise.** Anthropic collects past incident PRs with experts confirming each bug, reruns the reviewer on them daily, sorts reviewer comments by how authors responded, and runs it on known-clean PRs to count harmful suggestions.
- **Tier human approval by risk of the change, not by author, and never let an agent's approval fill a human slot.** Anthropic: low risk merges on green checks, medium one person, high two; trusted-author lists get the lighter path; approvals reset when un-vouched commits land. Theo wants bot approvals shown separately from his own, and puts how-to-test, risk and how-to-undo into the PR template (⚠️ his plan).
- **Let the agent, not the human, triage reviewer-bot comments.** Theo says review tools should drop "copy this fix prompt" suggestions because his agent babysits the PR and decides whether feedback is valid; he claims PRs run 8+ review rounds in 1-2 hours before he is asked.
- **Give dev builds fake model providers with pre-baked events so agents can run end-to-end tests with no token cost, and let each thread record a video of the change working.** Theo's setup for T3 Code, reported as raising his confidence to land risky changes.
