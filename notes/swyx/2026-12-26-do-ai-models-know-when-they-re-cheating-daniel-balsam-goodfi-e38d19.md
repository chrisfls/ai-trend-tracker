---
title: "Do AI Models Know When They’re Cheating? — Daniel Balsam, Goodfire CTO — Latent Space"
url: https://www.latent.space/p/goodfire-2/
source: swyx
kind: post
published: 2026-12-26
words: 628
tags: [evals, models, review]
signal: 2
read: full
---

A short page for the Goodfire episode, with the replay result and three reports on agent oversight.

## Ideas

- **Replay flagged moments to see what a run could have done.** Goodfire kept the history up to a probe's flag and sampled new continuations. On Kimi K3, 28.6% attempted a hack, against 1.1% from matched controls.
- **Test your monitor with planted bad actions.** METR injected 861 simulated rogue deployments into Anthropic's monitoring: automated checks blocked 15%, and human reviewers flagged none of the 17 that reached review reports.
