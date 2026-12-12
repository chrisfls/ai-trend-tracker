---
title: "Anthropic Made Claude Even Better"
url: https://www.youtube.com/watch?v=FsDUOUV9Vs8
source: theo
kind: video
published: 2026-10-11
words: 14526
tags: [evals, testing, workflow, prompting, harness, review]
signal: 5
read: full
---

Reads a vendor write-up of a two-week, agent-driven performance sprint and adds the author's own experience: once a metric exists the agent can climb it, so build measurements and ratchets first, and watch for the regressions the metrics cannot see.

## Ideas

- **Build the measurement before asking for the fix: have the agent instrument the user journeys end to end, then optimize.** Vendor sprint: 13 measurements across 4 journeys, 3x faster in 2 weeks, 3,000-plus changes with no customer-facing rollback; author says "measuring makes it tractable". Sources: https://www.youtube.com/watch?v=FsDUOUV9Vs8
- **Use deterministic proxies in CI, validated against the real clock, with ratchets that only move down.** Vendor used instruction counts under Valgrind, React commit counts and style recalc counts; one path cut instructions 48% and 31% and wall time 78% and 44%; the daily job lowers each ceiling. Benchmarks that did not track user latency were thrown out. Sources: https://www.youtube.com/watch?v=FsDUOUV9Vs8
- **Add a regression benchmark to CI that comments its result on the PR so the coding agent and review agents see and fix regressions.** Author's version: a test of real request formats against a stored fake thread; he says it prevented many regressions, and lets an agent auto-merge about 40 performance PRs (38 merged cleanly). Sources: https://www.youtube.com/watch?v=FsDUOUV9Vs8
- **Prompt for ambition once guardrails exist: "I am open to wacky ideas", "boil the ocean", "be braver", "the target is not the stopping point".** Vendor employees pushed threads past targets; author used a similar prompt to get a custom runtime (2 to 4x faster) from a 5.5-hour thread. Author reasons such words pull the model off safe default paths. Sources: https://www.youtube.com/watch?v=FsDUOUV9Vs8
- **Run one narrow thread per benchmark or journey, with a named human owner, before and after screenshots for any user-visible change, and a gavel call to stop low-value work.** Vendor example: a 900-line PR to save 2 ms per send was rejected. Sources: https://www.youtube.com/watch?v=FsDUOUV9Vs8
- **Ship risky changes behind short-lived flags the agent classifies as kill switch or ramp and cleans up; roll out to employees, then 1%, then all.** Nearly 200 flags, over half retired in the two weeks. Sources: https://www.youtube.com/watch?v=FsDUOUV9Vs8
- **Do not rely on reading code; verify behavior yourself with cheap test builds and a real second session.** Author found stale-sidebar caching bugs in the vendor's own product within minutes and attributes them to metric-chasing; he labels PRs to build installable desktop previews. Sources: https://www.youtube.com/watch?v=FsDUOUV9Vs8
- ⚠️ **Do not trust the model's time estimates.** He gets "25 working days" for work he expects in hours; vendor also saw 2 weeks estimated, 3 days actual. Anecdote only. Sources: https://www.youtube.com/watch?v=FsDUOUV9Vs8
