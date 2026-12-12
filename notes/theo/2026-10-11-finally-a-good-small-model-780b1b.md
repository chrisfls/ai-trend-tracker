---
title: "finally a good small model"
url: https://www.youtube.com/watch?v=38_6C0dkKmU
source: theo
kind: video
published: 2026-10-11
words: 8309
tags: [models, subagents, cost, parallelism, evals]
signal: 3
read: full
---

Review of a new small model: its main value is as a cheap subagent that a smarter model orchestrates for exploration and verification, not as a model to pick for coding.

## Ideas

- **Let the orchestrator pick a cheap model for subagents doing exploration, audit and categorization, and keep the strong model for writing code.** Vendor demo: strong model alone took 3.5 minutes, 25 attempts, 47 cents; strong model plus 10 small subagents took under a minute, 86 attempts, 14 cents. Author's reasoning: cost lives in context gathering and verification, not code generation. Sources: https://www.youtube.com/watch?v=38_6C0dkKmU
- **Cap the small model's auto-compact window at the cheaper price tier so subagents never cross it.** The model is priced about 5x higher above 100k tokens; a setting per model limits subagent cost. Author's test run had 47 of 51 requests over the threshold. Sources: https://www.youtube.com/watch?v=38_6C0dkKmU
- **Do not let a small model run an unsupervised script task.** In his PR-audit run it hit a GitHub rate limit, stored the error body as data, then stalled without scheduling a retry; the strong-model run batched about 15 PRs per subagent and worked around the limit. Sources: https://www.youtube.com/watch?v=38_6C0dkKmU
- **Use a second model family as auditor: let one model write and another review before the PR.** Author's setup has Opus code and a second model scrub the work, claiming faster landing. Asserted. Sources: https://www.youtube.com/watch?v=38_6C0dkKmU
- ⚠️ **Update CLAUDE.md that forces all subagents to a big model.** He plans to relax it because the cheap tier now makes sense for fan-out; not yet tested. Sources: https://www.youtube.com/watch?v=38_6C0dkKmU
