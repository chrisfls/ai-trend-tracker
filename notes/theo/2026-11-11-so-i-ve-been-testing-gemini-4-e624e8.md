---
title: "So I've been testing Gemini 4..."
url: https://www.youtube.com/watch?v=NE006pkiAnk
source: theo
kind: video
published: 2026-11-11
words: 7927
tags: [evals, review, models, skills, testing]
signal: 3
read: full
---

Theo's negative review of Gemini 4 Argon: strong on narrow benchmarks, but real code audits and a PR showed a high false-claim rate. Useful mainly for the way he measures it.

## Ideas

- **Score a model by auditing a real codebase and fact-checking each claim, not only by benchmarks.** He had models describe and critique his repos, then validated every claim and had judges rate them. Results he reports: Soul 38 claims, 0 wrong ($4); Opus one wrong ($24, 49 minutes); Gemini 36 claims with 24 false, and on another repo 56 of 78 wrong.
- **Never trust one agent's audit: route its findings through a second model before acting.** His advice for low-reliability models is to put every claim through a stronger reviewer, since a model with a 70% false-claim rate "will gaslight your agents".
- **Have another agent post-mortem a bad agent PR from its thread.** He gave Opus the PR and thread ID of a rejected PR; it found the diagnosis had no evidence, the fix addressed the wrong half, prior-art PRs existed, and the change was 1,200 lines where the working fix was 21.
- **Make the agent check existing PRs and the repo's PR-format skill before opening a PR.** The Gemini PR ignored the repo's PR-description skill and left CI failing; his fix was a small 21-line change merged instead.
- **Load a design skill when generating front ends.** On the same prompts, turning on Anthropic's design skill produced noticeably better, more varied pages than no skill, while a "taste" skill returned the generic layouts (⚠️ his side-by-side judgement).
