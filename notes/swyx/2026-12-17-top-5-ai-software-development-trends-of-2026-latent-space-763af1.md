---
title: "Top 5 AI Software Development Trends of 2026 — Latent Space"
url: https://www.latent.space/p/top-5-ai-dev-trends-2026/
source: swyx
kind: post
published: 2026-12-17
words: 1685
tags: [workflow, review, cost, security, harness]
signal: 3
read: full
---

A year-end roundup of five trends: background "dim factories", human review as the bottleneck, security incidents, token spend caps, and rewrites of SaaS products. It cites survey and company numbers but runs no experiments of its own.

## Ideas

- **Run a dim factory, not a dark one: apply human input selectively and invest in auditing.** Patrick Debois says not all features will become autonomous, but you can invest in provenance (who changed the code), verifiers that check whether it was useful, and situational awareness. The article reports Ramp's Inspect agent producing about 75% of merged PRs and Uber attributing over 70% of its PRs to agents.
- **Expect agent PRs to pile up in review.** LinearB's data (8.1 million PRs across more than 4,800 organizations) shows agent-generated PRs waiting 17.6 hours for reviewer pickup at the 75th percentile, 5.3 times longer than unassisted human PRs, and merging within 30 days 32.7% of the time against 84.4% for human code. Faros AI reports median review time up 441.5% and incidents-to-PR ratio up 242.7% from low to high AI adoption.
- **⚠️ Replace line-by-line human review with deterministic guardrails.** Ankit Jain of Aviator argues for custom linters, type checks and tests that "don't have opinions, just facts". No results are given.
- **Make engineers understand agent code before approving it.** Notion's Geoffrey Litt describes "cognitive debt" and an `/explain-diff` skill, short comprehension quizzes and throwaway interactive "microworlds". The article gives no outcome numbers.
- **Cap per-tool spend and pick the biggest model selectively.** Uber used its whole 2026 AI coding budget by April, then introduced a $1,500-per-month cap per coding tool by June. Meta and Amazon shut down token leaderboards. Tenex says teams now think about "when to reach for the biggest model". Jellyfish found median weekly spend per engineer tripled from $37 to $115 between March and August.
