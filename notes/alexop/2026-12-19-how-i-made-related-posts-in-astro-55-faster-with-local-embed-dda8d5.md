---
title: "How I Made Related Posts in Astro 55× Faster with Local Embeddings"
url: https://alexop.dev/posts/how-i-improved-related-posts-astro-embeddings/
source: alexop
kind: post
published: 2026-12-19
words: 2311
tags: [tools, cost, workflow, evals]
signal: 2
read: full
---

The author moved a blog's related-posts step from a manual, 2.5-minute embedding script to a local GTE-small model with a content-hash cache that runs in the build. The piece is not about agents, but it has a few small patterns for caching and testing a pipeline.

## Ideas

- **Cache each expensive model call under a hash of the input and settings.** The key is sha256 over `[model, revision, dtype, pooling, input]`, and the run reads a `previous` Map and writes a fresh `current` Map. Stale entries vanish with no delete logic, and a model change invalidates everything. Only changes to the embedded text, such as the title or headings, cause new embeddings. With it plus a smaller model and shorter input, all 123 embeddings plus comparison take 2.63 s locally and about 5.6 s on a GitHub runner. The author cannot say how much of the speedup comes from the model alone. [post](https://alexop.dev/posts/how-i-improved-related-posts-astro-embeddings/)
- **Evaluate a model choice against labels you already have.** He used 18 posts tagged with `seriesTag` as ground truth and checked whether a sibling appeared in the top 3, with the tag left out of the input. He compared the old setup against three smaller models and picked GTE-small. He notes that this small test says little about the other 105 posts. [post](https://alexop.dev/posts/how-i-improved-related-posts-astro-embeddings/)
- **Embed a short summary, not the full text.** Title, description, tags and headings capped at 900 characters replaced the whole post. A one-sentence addition widened the score gap between a relevant and an irrelevant post from 0.015 to 0.067. [post](https://alexop.dev/posts/how-i-improved-related-posts-astro-embeddings/)
