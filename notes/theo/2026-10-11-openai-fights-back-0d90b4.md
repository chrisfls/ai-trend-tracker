---
title: "OpenAI fights back"
url: https://www.youtube.com/watch?v=vu8X3YroB-w
source: theo
kind: video
published: 2026-10-11
words: 6328
tags: [models, review, cost, subagents, evals]
signal: 3
read: full
---

Theo's early-access verdict on GPT-6.1 Soul: cheap, less spiky, strong at review and audit, weak at long unattended building and UI. Mostly model and pricing news, with a few usable patterns.

## Ideas

- **Use a thorough OpenAI-style model as reviewer and auditor of code that a more collaborative model wrote, and let the implementer call it.** Theo reports 6.1 Soul found real regressions in a T3 Code PR (blocked follow-up messages, setup progress vanishing) that Fable and Opus missed, and it cleaned up 1.3M of 1.8M unused lines left in a Rust port. He plans to let Opus delegate investigation, root-cause, triage and review to it via his Claude config.
- **Price agent work by cache reads, not headline token prices, and stop trimming system prompts for cost.** Theo cites agent workloads being about 96% cache reads; at a 95% cache discount Opus re-estimated his session costs from $5,700 to $1,550 and said bloated system prompts "barely matter" cost-wise.
- **Match the model to the task shape: scoped work and review on the cheap model, long unattended rewrites on the stronger one.** Evidence: the same Rust port stalled for days (and months, across other OpenAI models) yet Opus restarted it and finished in a night; a blind 10-model bench of the same prompt had 6.1 Soul first at $2.15 versus $5 Opus and about $9 Sonnet.
- ⚠️ **Do not route requests to a cheaper model automatically with a router that has no context.** Theo ran OpenRouter's new router on a benchmark: about 60% of requests went to the cheapest model, it took 104 steps and 20 minutes per task versus 19 steps and 4.6 minutes, and cost more than a small model on low effort.
- **Hand the model a CLI-driven CI run it can trigger itself so feedback does not need a pushed PR.** From the sponsor segment, so only asserted (⚠️): agents run the CI CLI locally and get analysed failures.
