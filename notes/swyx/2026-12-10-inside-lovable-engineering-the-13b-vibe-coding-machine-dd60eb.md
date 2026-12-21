---
title: "Inside Lovable: Engineering the $13B Vibe Coding Machine"
url: https://www.youtube.com/watch?v=BSh9_j5MtOA
source: swyx
kind: video
published: 2026-12-10
words: 8075
tags: [parallelism, harness, evals, models, cost]
signal: 3
read: full
---

Lovable's CTO on running agents at scale: forking the agent and its computer, scaling parallelism only as far as a verification signal reaches, routing simple edits to small models, and rebuilding the harness each model generation. Most claims are stated without numbers.

## Ideas

- ⚠️ **Scale parallel agents only as far as you can verify.** Compile and type errors make it easy to fan out coding work. For a business app, the check is product metrics (does anyone pay), so Lovable explores variants from copy to onboarding flows, with forked agents and forked computers, "a hundred agents" merging into one solution. He says bad signal makes parallel or long-horizon work "very hard". ([swyx](https://www.youtube.com/watch?v=BSh9_j5MtOA))
- ⚠️ **Route simple requests to a fine-tuned small model.** A routing model reads each request, and for "change the color of this button" sends it to a fine-tuned open-source model, falling back to the best model when unsure. He says it is faster and cheaper for both sides at the same quality, with no figures. ([swyx](https://www.youtube.com/watch?v=BSh9_j5MtOA))
- **Strip harness tuning for one model before it gets thrown away.** Lovable "de-harnessed" a lot, because optimizing hard for one model is lost on the next generation or family, so they adapt fast and avoid oversteering. Their earlier over-investment in a future-proof system led the CTO to advise "build for what works today". ([swyx](https://www.youtube.com/watch?v=BSh9_j5MtOA))
- **Have designers run big eval sets on first generations to set an opinionated default.** To avoid the "purple slop" look when the user has no taste, the design team evaluates the initial generations and bakes in a direction. Each new model goes through those evals and A/B tests. ([swyx](https://www.youtube.com/watch?v=BSh9_j5MtOA))
- **Price on output tokens, not per message.** Per-message credits broke when a new model got more verbose, and gross margin dropped. Charging by output tokens lets them switch models without losing money on verbosity. ([swyx](https://www.youtube.com/watch?v=BSh9_j5MtOA))
- **Rewrite a build-tool dependency when its inputs and outputs are checkable.** One engineer rewrote Vite in Rust ("Orange Juice") in about a week. The CTO says it works because it's a compiler (same inputs, same outputs) with good tests, and because a few hundred MB of RAM matters across a million previews a day. ([swyx](https://www.youtube.com/watch?v=BSh9_j5MtOA))
- **Catch library errors across the fleet and inject the fix knowledge on demand.** From the start they ran RAG over what they learn from all apps: when a model's training data is stale for a library version, the recurring error triggers injecting the latest docs when relevant. ([swyx](https://www.youtube.com/watch?v=BSh9_j5MtOA))
