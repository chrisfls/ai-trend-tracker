---
title: "Agents Sucked At UI (Until Today)"
url: https://www.youtube.com/watch?v=xq0eB8vxeqk
source: theo
kind: video
published: 2026-11-11
words: 6492
tags: [evals, skills, subagents, review, tools, context]
signal: 5
read: full
---

Theo gets agents to redesign an app UI by turning taste into a score: a multi-model council rates screenshots against reference apps until every category passes. He also shrinks MCP tool descriptions behind an eval.

## Ideas

- **Turn a subjective goal into a hill-climb scored by a panel of models from different labs.** His "council" skill sends the request to three strong delegates (read-only), has each give a 1-10 score per category, counts each full review as a round, and loops until the bar is met. UI went from 6-6.5 to 9 out of 10 in three rounds (about an hour); he records the per-round scores in the PR.
- **Score against competitor screenshots, not the app alone.** After a 9/10 on the first pass he still judged it unconvincing; adding screenshots of two reference apps to the panel dropped the same PR to 7.4 and forced about 18 hours and 5 further rounds to reach 9.5 in every category. Scores of the references also rose as his rose, so non-determinism is large.
- **Order the panel from cheapest to most expensive model and hide the target score.** He told the loop to ask the strongest-per-dollar model first and bring in slower or scarcer ones only once it passes, and plans not to tell the subagents the score they are aiming for (⚠️ he suspects it biased them).
- **Add a "jester" model to the panel whose score is ignored but whose mistakes are logged.** The skill adds a weak model as an unannounced extra reviewer; it hallucinated line numbers and files, which Theo used as a canary and not as input.
- **Build an eval from your own logged tool-use failures, then shrink the descriptions against it.** He categorized times models misused his app's MCP (new thread instead of subagent, leaving a thread open), made 85-88 cases (a model passed about 60 of 88), reached a perfect score, then told the agent to cut description text to a third with the score held; reported 52% fewer tokens (78% with tool search on).
- **Use agent-made annotated before/after images to review UI diffs.** When he could not see the change, he asked the model for diagrams with arrows and labels showing what changed.
- ⚠️ **Spend: about $250-$400 of API-equivalent tokens across 17.6 hours of parallel agent time, on subscriptions.** His figure; he calls the result a clear improvement.
