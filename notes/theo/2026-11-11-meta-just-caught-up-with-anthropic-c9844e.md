---
title: "Meta just caught up with Anthropic"
url: https://www.youtube.com/watch?v=DbWL6Zs2j_g
source: theo
kind: video
published: 2026-11-11
words: 7852
tags: [models, subagents, review, parallelism, evals]
signal: 4
read: full
---

Theo's hands-on review of Meta's Muse Wonder models: weak at UI and 3D but unusually good at orchestration, review and readable output. Most of the value is in his multi-model delegation and review comparisons.

## Ideas

- **Run two models on the same tasks, have both review each other, and assign work by their measured strengths.** In a 115-agent compiler project Theo ran each task on Muse and Opus with a blind judge panel (Opus won 41 to 30 out of 50, about 2.5x faster on one task), then Opus concluded Muse takes fixers, standard-library work, fuzzing and reviews, while Opus takes design-critical pieces like the trait system; every review became fixes.
- **Use several reviewers because their findings barely overlap.** On eight open PRs Opus found 23 issues (21 valid, 8 nits), GPT-6.1 Soul 9 (7 valid, no nits, nothing on three small PRs), Muse 16 (5 novel, most overlap with others); his conclusion is that a Soul-only review misses things.
- **Write subagent prompts that forbid unverified claims and edits.** A model-written delegate prompt he praises: act as a research sub-agent with a defined scope, "read actual implementation bodies for every claim you cite", search results only locate candidates, "do not cite a file you did not open", do not edit any files.
- **Have the agent look for an existing fix before writing one.** For a bug report, Muse alone found two open PRs already making the one-line fix (turning off trace headers for one request) and recommended merging; Opus and Soul wrote their own fixes. Theo reports its answer was also far more readable.
- **Ask for a prioritized plan with sizes, evidence counts and a falsifier.** Muse's backlog plan used 10 research agents plus one critic told to falsify the top claims, then re-ran counts itself; Theo prefers it over Opus's longer report (17 minutes versus 30).
- ⚠️ **Trim personal style instructions in the agent file and watch verbosity.** Removing his "short, easy to read, simplified English" lines made this model noticeably wordier, so he keeps them (observation on one model).
