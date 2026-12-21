---
title: "Warning: This Pull Request Contains Graphic Content — Stephen Chin & Cassandra Chin"
url: https://www.youtube.com/watch?v=8DEN90VhnRo
source: swyx
kind: video
published: 2026-12-15
words: 4515
tags: [review, context, cost, evals, parallelism, models]
signal: 4
read: full
---

Cassandra Chin's Tracetoon writes PR descriptions from the agent's recorded session instead of its compacted memory, checks claims with reviewers, and (with a graph database, Relate, announced in the talk) cut cost while raising quality on a 20-PR benchmark.

## Ideas

- **Write the PR description from the recorded session traces, not from the coding agent's own context.** The agent's context gets compressed while it works, so its recollection of what it tested is wrong or overstated. Tracetoon reads Codex and Claude logs scoped to the branch and feeds a distilled brief to fresh writer agents. Failures it fixed on its own PR #8: a `cd` changing the cwd for later commands, and tests claimed as passing though the code changed after the last run. ([source](https://www.youtube.com/watch?v=8DEN90VhnRo))
- **Always put a reviewer loop between the draft and the PR.** Research, draft, review, revise, repeat until good enough. Without the review step, even Opus drafts had more factual errors and overstatements; reviewers still erred (one missed that `bun test` and `tsc` ran in parallel). ([source](https://www.youtube.com/watch?v=8DEN90VhnRo))
- **Build the evidence brief deterministically, then use a stronger writer and cheap parallel reviewers.** Collecting logs, linking code, rationale and checks in an in-memory graph uses no LLM. Writing needs a Sonnet-class model (Haiku-class output was bold lists); reviewing worked with Haiku-class models, two in parallel, one on accuracy and one on completeness. ([source](https://www.youtube.com/watch?v=8DEN90VhnRo))
- **Benchmark the change on real PRs across models before adopting it.** Over 20 PRs with multiple runs and parallel judges, the graph version scored 2 points higher on Claude and 4.4 on Codex (out of 100), and cost fell 31% on Claude, 38% on Codex and 41% on Codex's other setting. Cost of the experiments: about five Max accounts for a couple of weeks. ([source](https://www.youtube.com/watch?v=8DEN90VhnRo))
- **Let the tool check the repo's contribution rules before attaching extras.** Tracetoon skips the comic when a project's rules ban media in PRs. ([source](https://www.youtube.com/watch?v=8DEN90VhnRo))
