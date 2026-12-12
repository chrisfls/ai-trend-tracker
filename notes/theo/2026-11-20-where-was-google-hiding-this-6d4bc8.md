---
title: "Where was Google hiding this?"
url: https://www.youtube.com/watch?v=HQlk9RGx2dk
source: theo
kind: video
published: 2026-11-20
words: 6998
tags: [models, evals, planning, workflow, review]
signal: 3
read: full
---

Theo's glowing review of a new mid-size Gemini model. He argues the new frontier is coherence over long runs, and backs it with a head-to-head optimisation run and a plan-as-blog-post prompt.

## Ideas

- **Run the same goal from the same fork point on two models and compare outcomes, not claims.** On a TypeScript type-checker written in Rust, one model ran 7+ days on "half the size and faster", ending 46% smaller but 56% slower with no landed speedups; the new model, from the same commit with the same goal and its built-in swarm feature, finished in under 10 hours at 5.95x smaller (47.44 MB to 7.97 MB) and 1.5x faster across the benchmark repos (up to 20x warm start). Measured result, single task.
- **Write plans as a "working backwards" press release or blog post, and tell the model to ignore the house style guide.** The Amazon-style prompt (HTML page explaining the feature like a blog post) exposes models that answer a side question or default to a minimal template; he reports only this model followed it and wrote readable copy. ⚠️ One prompt, judged by eye.
- **Judge models on a coherence test: re-run the same hard question ("why is this slower?") and check the answer names the root cause in plain English.** Same prompt across models; the winner said the work volume was formatted for a spinning disk (3.8 of the 6.3 second gap), others wrote paragraphs about package-manager internals.
- **Let an agent set up another machine as part of a task, and have a second agent notify the waiting thread.** A short prompt had it install the harness on a Windows PC, add it to his orchestrator, find a thread and message it when ready; he reports it just worked.
- **When a harness rendering path breaks, the agent should fall back and file the bug.** The model found that an HTML-render tool result was hidden by the adapter, rendered and screenshotted it itself, then opened a PR with the MCP tools. ⚠️ Anecdote. One gap: it did not trigger his stop-and-verify skill from a shorthand phrase, so skill triggers should be tested per model.
- **Do not rely on claim-accuracy evals alone.** The model made 10 wrong claims in 72 in an architecture analysis (13th place) yet delivered the largest performance improvement.
