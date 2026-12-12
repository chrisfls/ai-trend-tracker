---
title: "If you like Open Models, I'm sorry"
url: https://www.youtube.com/watch?v=B2rFx4Fy1us
source: theo
kind: video
published: 2026-11-22
words: 8017
tags: [models, evals, tools, cost, security]
signal: 2
read: full
---

Theo argues open-weight models are falling further behind closed ones (compute, harder distillation, self-improvement) and that almost nobody uses them for real work. Mostly industry opinion; a few eval and tooling points are reusable.

## Ideas

- **Keep your own eval private and perturb any public one before trusting it.** A third party changed the instructions or starting code of the 89 public tasks of a real-repo coding benchmark; the strongest closed model did not drop, while open and small models fell 10 to about 30 points and one lost half its score. He also saw an open model score perfectly on his public bench, then zero on the new questions when he doubled the set.
- **Prefer your own usage data to leaderboards for model choice.** In his tool's traffic open-weight models were 0.5% of turns, and the share of installs that tried one fell from 16% to 6%, while a router's public ranking showed heavy open-model use (mostly free tiers).
- **Let agents batch work into one-off scripts instead of many tool calls.** He reports the strongest models use the file read/edit tools under 1% of the time, writing and running throwaway Python or JavaScript, and that parallel tool calls per step have fallen. ⚠️ Stated as fact without a source; implication is that harnesses should make script execution cheap and safe.
- **Do not rely on one benchmark index; check a version change.** Re-weighting a public index cost closed models 2.4 points and open models 13 on average.

