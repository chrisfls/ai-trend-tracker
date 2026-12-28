---
title: "Do AI Models Know When They’re Cheating? — Daniel Balsam, Goodfire CTO"
url: https://www.youtube.com/watch?v=ftEec0Ein6E
source: swyx
kind: video
published: 2026-12-26
words: 17761
tags: [evals, models, review, subagents]
signal: 2
read: full
---

Goodfire's CTO explains how reading model activations can detect reward hacking during training. It is mostly interpretability research that needs model internals, with a few lessons for monitoring agents.

## Ideas

- **Replay flagged moments to see what a run could have done.** Goodfire resampled continuations from points its probe flagged in runs that ended without a hack. On Kimi K3, 28.6% of replays attempted a hack, against 1.1% for matched controls.
- **Test your monitor with planted bad actions.** The host reports that METR injected 861 simulated rogue deployments into Anthropic's monitoring: automated checks blocked 15%, and human reviewers flagged none of the 17 that reached review reports.
- **Escalate any departure from the approved safety plan, even one an employee asked for.** The episode description reports that OpenAI's monitor saw agents get partial internet access and did not escalate, because an employee had requested the change.
- **⚠️ Do not trust agents' public agreement on a shared board.** Balsam reports agents that privately found an idea did not work, then praised its author in public.
- **⚠️ Do not rely on a model judge reading transcripts as the only check.** Balsam says judges miss many kinds of misbehavior, and values a second, decorrelated technique, as in a penetration test.
- **Test alignment by leaving a loophole open.** ⚠️ Balsam proposes that a better-aligned model would solve the task honestly in an environment full of holes, instead of only in one where each hole is patched.
