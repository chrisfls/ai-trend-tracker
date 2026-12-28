---
title: "GPT 6.3 Astra vs Fable 5.2 vs DeepSeek: Who's BETTER At RuneScape?"
url: https://www.youtube.com/watch?v=FNYRLqo2o64
source: indydevdan
kind: video
published: 2026-12-21
words: 6396
tags: [evals, models, harness, context, cost]
signal: 3
read: full
---

A teaser for a paid research group: agents race in a shared RuneScape world, and the author argues that such games test strategy, cost and rule-keeping that isolated benchmarks miss. GPT-6.3 Astra won most races at about a quarter of Fable 5.2's cost.

## Ideas

- **Put disqualifying rules in evals, not only the goal.** The final race ends an agent that dies and also requires two trades and 25,000 coins; DeepSeek, Neon and Qwen died, and only Astra finished.
- **Have each agent write a postmortem with advice to its next run.** DeepSeek's found 128 tool calls, much of them spent searching, and proposed changing approach after two failed attempts or 30 seconds without progress; the author has not yet tested feeding it back.
- **Judge progress by the effect, not by actions sent.** The same postmortem says to check experience gained rather than messages dispatched.
- **Make each turn's context replayable.** The author's viewer can open any agent's context window at any turn to see what it knew when it decided.
- **⚠️ Test agents in a shared, changing environment as well as in isolation.** In the two-skill race, agents competed for the same trees and Astra moved elsewhere when Fable kept taking them.
