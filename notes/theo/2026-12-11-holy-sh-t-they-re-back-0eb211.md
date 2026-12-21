---
title: "holy sh*t, they're back"
url: https://www.youtube.com/watch?v=yvVo3eq0UKE
source: theo
kind: video
published: 2026-12-11
words: 4587
tags: [models, evals, cost, review, hype]
signal: 2
read: full
---

Theo's early-access verdict on GPT 6.3 Astra: it becomes his default model, with big game and UI demos. Mostly launch news; the reusable parts are his cost-per-task comparison and his notes on which model reviews well.

## Ideas

- **Compare models on real backlog tasks, scored twice: one shot, then after feedback from the other models.** Theo ran a handful of real T3 Code issues through Astra, Neon, Fable and Opus. First pass cost $12.85 (Astra) and $12.49 (Neon), with Fable and Opus about double. Opus scored worse after feedback; the others improved. Total time was 1h27m for Astra against 2h59m for Opus. Token price misled; token efficiency decided cost. [theo](https://www.youtube.com/watch?v=yvVo3eq0UKE)
- **Don't use a model that over-reports as the reviewer in a review loop.** Astra flags plausible but unnecessary issues and caused death loops when it reviewed other models' work; he uses it as the main driver and has another model take a quick look at larger changes before merging. [theo](https://www.youtube.com/watch?v=yvVo3eq0UKE)
- **Give each model the job it persists at.** Neon deleted 35% of T3 Code against a 50% goal where Astra stopped under 10%, and Neon keeps chasing performance benchmarks longer. ⚠️ Single example, no repeat runs. [theo](https://www.youtube.com/watch?v=yvVo3eq0UKE)
- **Use screenshots of one model's UI output as references for another model to design against.** Done because he can't ship the new model's code, and he reports good results. [theo](https://www.youtube.com/watch?v=yvVo3eq0UKE)
