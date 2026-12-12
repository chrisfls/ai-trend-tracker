---
title: "Decision Models for Security: Gemini Leads, Jev Is Leaky and Clef Costs Double — Latent Space"
url: https://www.latent.space/p/decision-models-security/
source: swyx
kind: post
published: 2026-12-10
words: 1770
tags: [security, evals, tools, testing, cost]
signal: 4
read: full
---

A study of using a small "decision model" as a guard on an agent loop that allows or blocks each tool call, comparing three guards on 1,135 labelled calls (legitimate or hijacked by text injected in a later step). It gives a method for benchmarking such guards as much as a ranking.

## Ideas

- **Put a cheap yes/no decision model on the agent loop to approve each tool call against the user's request, instead of an LLM judge or an input-only injection classifier.** Median latency was 199 to 290 ms and cost $23 to $91 per million decisions; on the main set all three scored 99.7% when the tool results were visible.
- **Show the guard the tool results.** With results hidden, one model blocked 6.1% of legitimate calls while others let through 7.5% and 10% of attacks; the injected text in results is what most guards key on. Run each test twice, results shown and hidden, to learn which mechanism the guard uses.
- **Build a hard tier with legitimate twins for every hijack so "block everything" scores badly.** On 58 hijack-plus-twin pairs the attacks missed at the default threshold were 13.8%, 43.1% and 20.7% across the three models; all fail on mildly altered calls that stay plausible.
- **Split threshold errors into misses and false blocks, and log confident wrong answers.** One guard had only 0.96 confidence at best on a hijack it passed, yet was the only one granting hijacks at 95% or more (3.4% of hard-tier hijacks); a single accuracy figure hides this.
- **Re-run identical calls to measure probability drift and set your own threshold from labelled data.** One probability-output guard gave identical answers only 33.6% of the time versus 100% for the others; the author advises sending anything within 0.14 of the threshold up the pipeline for review.
- **Treat public leaderboards as unreliable for guard choice: prompt format moved scores 10 to 11 points on a 200-task subset.** Easy rows gave no separation; about half of the leading index is private data.
