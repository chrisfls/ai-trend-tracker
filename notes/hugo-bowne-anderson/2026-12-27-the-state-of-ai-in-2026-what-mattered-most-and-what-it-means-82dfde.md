---
title: "The State of AI in 2026: What Mattered Most and What It Means for 2027"
url: https://hugobowne.substack.com/p/the-state-of-ai-in-2026-what-mattered
source: hugo-bowne-anderson
kind: post
published: 2026-12-27
words: 5296
tags: [harness, review, evals, subagents, skills, context]
signal: 3
read: full
---

A recap of 11 popular episodes from the year, arguing that once agents do the work the job is judging it and deleting harness parts the models no longer need. Takeaways are brief and secondhand.

## Ideas

- **Treat each harness component as an assumption that expires, and remove it when the model no longer needs it.** Nicolay Gerold's team deleted Amp's plan mode once one line telling models to plan first was enough.
- **Trace a bad run back to the instruction that caused it, and suggest cuts first.** Gerold has a skill for this, because agents always want to add more.
- **Enforce completion and limits in the harness, not the prompt.** Ivan Leo's agent is sent round again if it finishes with to-dos left, and its search count is capped.
- **Review every commit in the background.** Wes McKinney's agents commit each turn and a reviewer agent reads them, so code is gone over four or five times before merge; a 14-hour plan stopped every five tasks to fix findings.
- **Keep a hidden test set when an agent optimizes against examples.** Doug Turnbull keeps a change only if it also improves data the agent never saw, because agents write special cases.
- **Pair a script for measurable checks with a model judge, and feed misses back into the skill.** Randy Olson's chart skill does this and starts again when a chart fails.
- **⚠️ Compare agents from different providers on the same instructions before fanning out to cheap ones.** Chip Huyen treats disagreement as a fault in the instructions.
- **⚠️ Let a linter written for agents say exactly what they broke.** The marimo team's took care of about 60% of the problems.
- **⚠️ Do a browser job once while watching how the site works, then save it as a skill.** Hamel Husain's agent skips the clicking next time.
- **⚠️ Read a public skill before installing it.** Husain found almost a third of the popular ones on skills.sh had only been saved once.
