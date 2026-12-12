---
title: "OpenAI should be scared of this one"
url: https://www.youtube.com/watch?v=8WbW_n95wc4
source: theo
kind: video
published: 2026-10-11
words: 6562
tags: [models, subagents, cost, evals, planning]
signal: 3
read: full
---

Review of a mid-tier model that looks worse on price per task than the larger one, but the author finds it good as a research subagent for the larger model, based on his own codebase-analysis benchmark.

## Ideas

- **Use the mid-tier model as a subagent for deep codebase analysis and scoping, called by the main model.** On his bench (break a giant PR into landable pieces) it scored slightly above the larger sibling at about half the price and finished in about 5 minutes versus roughly twice that. Sources: https://www.youtube.com/watch?v=8WbW_n95wc4
- **Build a private task benchmark with an automated judging panel for the jobs you give models, and report cost per point and time, not only score.** He uses large-PR decomposition judged on several axes. Sources: https://www.youtube.com/watch?v=8WbW_n95wc4
- **Avoid the maximum reasoning level and the lowest one.** He measured low to xhigh at about 5% more tokens and xhigh to max at about 1,500% more, with worse results on some benches, because max raises the floor, not the ceiling. Sources: https://www.youtube.com/watch?v=8WbW_n95wc4
- **Compare models on cost per real task, not list price, because cache read price dominates agent bills.** Cache reads are roughly under 5%, about 20% and over 50% of cost across the three tiers; the mid-tier was priced the same on cache reads as the larger one, so it cost about as much per task. Sources: https://www.youtube.com/watch?v=8WbW_n95wc4
- ⚠️ **Make threads robust to ambiguous follow-ups by keeping one topic per thread.** In one thread the model correctly continued the thread's topic instead of guessing; presented as an anecdote. Sources: https://www.youtube.com/watch?v=8WbW_n95wc4
