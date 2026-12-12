---
title: "Nobody Is Competing With Anthropic"
url: https://www.youtube.com/watch?v=yh5IAUow4Hc
source: theo
kind: video
published: 2026-11-11
words: 10179
tags: [models, evals, review, prompting, cost]
signal: 3
read: full
---

Theo's day-one review of a new top-tier model: strong on vendor benchmarks, but in his own codebase-analysis and review evals it is slower and more error-prone than the cheaper daily-driver model, which he still prefers.

## Ideas

- **Build a private eval from your own repos: have each model analyse a codebase and review real PRs, then count false claims, time and cost per run.** Theo ran TS-Rust, T3 Code and PR-review sets. Fable 5.2 made 4 wrong claims of 61 for about $23; a cheaper model made 0 of 38 in 29 minutes for $4.19; the new model took about 120 minutes to review 8 PRs versus 20 to 30 for GPT models. Rankings differed from the vendor's benchmarks.
- **Default to the mid-size model and escalate only for hard work; do not use max reasoning effort for code.** Vendor benchmark charts show X-high beating Max on most coding tasks at similar or lower cost; Theo reads this as Max overshooting and making mistakes. ⚠️ His advice is to evaluate against lower efforts before enabling Max.
- **Load a design skill for front-end work.** With the design skill on, generated pages were passable; with it off, Theo got "Tailwind template slop" (same centred hero, pill, cut-off screenshot). Evidence is his side-by-side runs on a comparison site.
- **Give the model the sources and let it check its own claim.** When two other agents recommended a convoluted MCP-discovery step, the new model challenged it, was told to search his history, and disproved itself or the others with the data. He frames it as the "disprove itself with sources" habit.
- **Ask the model to name its own bad habit, then write the fix into agent instructions.** He asked why it kept adding eyebrow text and subheadings, got the name and cause, edited the agents file, and says it did it less afterwards. ⚠️ Anecdote, no measurement.
- **Audit outputs even from the strongest model.** It put the email address inside a "safe mode, nothing leaks" banner; a friend's framing: more capable but not more autonomous in judgment calls.
