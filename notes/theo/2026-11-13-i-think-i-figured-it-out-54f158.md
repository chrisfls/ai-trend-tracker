---
title: "I think I figured it out"
url: https://www.youtube.com/watch?v=XtykeVoSmP8
source: theo
kind: video
published: 2026-11-13
words: 8948
tags: [models, subagents, review, prompting, cost]
signal: 4
read: full
---

Theo argues that only two models matter for code (a mid-size daily driver and a larger one) and gives a practical split: thorough and rule-following versus clever and willing to ship, plus effort-level and subagent-model advice drawn from the vendor's guidance and his own threads.

## Ideas

- **Start every task on the daily-driver model at its default medium effort; raise to high, then X-high, only when it misses things; test the next model up at a lower effort instead of going past high.** Vendor guide and Theo agree; he finds high the best balance, and says Max forces long thinking even on simple tasks and scored worse than X-high on most coding benchmarks for the new model.
- **Pick the model by task type: verifiable work (rewrite, migration with a test oracle) goes to the mid-size model; open-ended or taste work (visuals, infrastructure ideas, varied options) goes to the larger one.** He rewrote the TypeScript compiler in Rust with the mid model as commander and implementer, and says it needed no larger model for subagent orchestration.
- **Use a second, differently-biased model to audit a stuck or over-reviewed thread.** Opus kept saying more was needed on unmerged work; asking the larger model to "audit the work and say what we should actually do next" got "this is fine" and a merge. Claimed that everything it passed stayed good. ⚠️ His own anecdote, with a caveat that a strict judge model downranks the lenient one in his evals.
- **Have the larger model verify an environment the smaller one built, then hunt for edge cases.** In a thread-performance task the first model built a good repro but missed that an unresolved to-do list pulled the whole history into each projection; the second model found it and exposed the goal separately, cutting data sent over the wire about 150x on edge cases.
- **Add "if you think this is a good idea, do it; otherwise suggest something else" to prompts for an eager, rule-following model.** He says it gave meaningfully better outputs from a model that never pushes back, though it sometimes suggested worse ideas (he overruled them and later conceded one was better). ⚠️ No measurement.
- **Cap review loops: a model that applies every piece of feedback turns a 30-line PR into 1,000+ lines.** He lowered the number of loop iterations his reviewer-fix cycle allows.
- **Use the small model for bulk pattern-matching across files or data, not for side-task code writing.** Haiku-class models read every file to flag a pattern that cannot be found programmatically; vendor suggests them for search/summarize subagents because wrong answers are cheap to spot. Sonnet-class: scoped tool for agents, not a picker choice (cost per task near the larger model with Max on).
- **Compare cost per task on the subscription you pay for, not API price.** The weekly cap on the larger model (about half) makes it about a quarter as much usage as the mid model on the same plan.

