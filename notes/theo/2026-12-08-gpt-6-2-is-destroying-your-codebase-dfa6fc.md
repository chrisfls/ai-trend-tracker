---
title: "GPT-6.2 Is Destroying Your Codebase"
url: https://www.youtube.com/watch?v=z2m8RI1upl4
source: theo
kind: video
published: 2026-12-08
words: 2248
tags: [review, evals, harness, cost, prompting]
signal: 4
read: full
---

Theo shows that using an over-thorough reviewer model in a fix-and-review loop made PRs balloon (581 to 61,000 lines, 1,000 to 10,000), because the implementing agent chased every edge case; he draws lessons for review loops, eval design and instruction-file delivery.

## Ideas

- **Cap review rounds in the implementing agent's instructions: stop after N rounds and ignore low-value or unlikely edge cases.** One run had no cap, ran over 2 days and grew a 581-line change to 61,000 lines (about 40,000 of tests, a 410-line adapter file grew to 5,141), equal to over $1,200 of API cost (over $400 from the implementer model, the rest reviewer); a second went 1,000 to 10,000 lines, a fourth case he has seen. Cost was hidden because he was on subscriptions. He also wants a harness-level bailout for repeated calls.
- **Verify the instruction file actually reaches every harness.** He believes his agents file already had the stop rule, but the Google harness does not read the global agents-file standard, so the implementer never saw it. Test per harness that rules load.
- **Score reviewers for over-reporting, not only wrong claims.** His review evals penalised false claims but not volume, so the top-scoring reviewer model cited 171 items versus 78 for the next, with plausible-but-unverified findings almost half as many as valid ones; that noise is what sent the implementer down edge-case paths. ⚠️ He says it is the cause and shows only the PR sizes, no controlled comparison.
- **Pick the reviewer for signal, not thoroughness; pull a noisy reviewer from the council.** A colleague moved back to the previous version as reviewer; Theo is removing the new model from his council and advises not to use it for review until it is fixed.
- **Expect a noisy reviewer's load on maintainers: one project with 600+ AI-filed bug reports in two months, mostly obscure and harmless.** Reported by Theo as a related symptom, not tested by him.
