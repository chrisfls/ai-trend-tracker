---
title: "The Death of Human Code Review? — Greptile CEO Daksh Gupta"
url: https://www.youtube.com/watch?v=-qR0XiuQCDo
source: swyx
kind: video
published: 2026-12-24
words: 21754
tags: [review, evals, context, cost, workflow]
signal: 4
read: full
---

Greptile's CEO argues that validating code is now the bottleneck, and that an independent reviewer with high precision can approve low-risk changes on its own. The evidence is Greptile's own product data, from a vendor with an interest in the claim.

## Ideas

- **Loop the reviewer and the coding agent until no new findings appear.** Users had each written a skill in which the agent resolves the reviewer's PR findings, pushes and waits for another review. Greptile shipped it as a skill, and Gupta says two or three cycles usually make the code ready to merge.
- **Score a reviewer on precision as heavily as on recall.** Gupta says agents resolve every finding without judgment, so false positives get implemented and leave overly defensive code.
- **Auto-approve low-risk diffs and keep billing and money flows for a human.** UI and simple logic changes pass on the reviewer's approval. Gupta reports about 15% of code auto-merged across customers and about 50% for some.
- **Keep an eval set of real bugs, and rerun it before cutting review cost.** Without one, you cannot tell whether a low-effort prompt that takes a $7 to $8 review to 50 cents still catches the bugs. Greptile tests changes on its eval set, then on a small share of traffic.
- **Mix model tiers inside one review.** Each Greptile review is about 80% open-model and 20% frontier inference, with light models on the grep and file-read work.
- **Give agents a greppable knowledge base of the codebase so they stop relearning it.** Greptile found that grep-based agents understand large repos but spend most of the trace on file reads and miss links with no shared keyword. It builds a wiki with titles and tables made to be grepped, and exposes it over MCP.
- **Record reverted PRs as a signal for later reviews.** Greptile tracks every revert and indexes what went wrong, so similar code gets flagged. Some reverts are only timing and teach nothing.
- **Keep the reviewer's context independent of the author agent's reasoning.** Greptile passes it the prompt only, so the writer cannot talk it into a decision. Gupta calls this an open question.
- **⚠️ Delete your workarounds when the models outgrow them.** Greptile rewrote its flowchart pipeline and embedding index once agents with grep worked, and Gupta says a product insight lasts about three months.
- **⚠️ Watch what the agent struggles with, and build tools for that.** Gupta treats the agent as the user to research.
