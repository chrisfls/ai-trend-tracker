---
title: "The Last Model Tier List of 2026 (I hope)"
url: https://www.youtube.com/watch?v=B8VvqTBBnYE
source: theo
kind: video
published: 2026-12-16
words: 5754
tags: [models, cost, review, evals, prompting]
signal: 3
read: full
---

Theo's personal tier list by how often he uses each model. The reusable parts are the cost-per-task measurements, the idea that smaller models are not cheaper, and how he assigns reviewer, unblocker and title-generation roles.

## Ideas

- **Measure cost and latency per task, not per token, before picking a small model.** On T3 Code's title generation, Sonnet 5.5 finished most titles in under 2s at about $5 per 1,000; Luna cost $0.30 per 1,000 but was slower; Astra was about $150 per 1,000. On artificial-analysis benches Sonnet at max used 285k tokens per task against Astra's 45k, and about $10 per task against $6.13. Theo concludes "smaller is cheaper" is false at high reasoning. [theo](https://www.youtube.com/watch?v=B8VvqTBBnYE)
- **Tell the reviewer model to state the importance of each finding and vet it before reporting.** An unconstrained 6.2 Soul reviewer pushed another model to grow a PR from about 500 to 60,000 lines on unimportant feedback; he rewrote his skills to drop it. [theo](https://www.youtube.com/watch?v=B8VvqTBBnYE)
- **Keep a steerable model as a reviewer or sub-call, not the main model.** Neon implements every item it is handed, important or not, so he runs it as the reviewer of Astra's code and as a long-running performance worker. ⚠️ Based on his experience, no counts. [theo](https://www.youtube.com/watch?v=B8VvqTBBnYE)
- **Keep a stronger model as the "unblocker" for threads that run in circles.** He pulls in Fable and asks what is stuck and what can be dropped. ⚠️ Asserted. [theo](https://www.youtube.com/watch?v=B8VvqTBBnYE)
- **Have a model write code that calls a cheap API instead of using a small model for bulk classification.** His example is sorting 500 texts, which he says Opus can script. ⚠️ Asserted. [theo](https://www.youtube.com/watch?v=B8VvqTBBnYE)
