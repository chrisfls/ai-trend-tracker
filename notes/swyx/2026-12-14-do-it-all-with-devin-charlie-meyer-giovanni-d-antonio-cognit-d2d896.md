---
title: "Do it All with Devin — Charlie Meyer & Giovanni D'Antonio, Cognition"
url: https://www.youtube.com/watch?v=G5HSZdJKzCQ
source: swyx
kind: video
published: 2026-12-14
words: 8263
tags: [memory, workflow, review, subagents, evals, models]
signal: 3
read: full
---

Charlie Meyer describes working with a persistent Devin agent in a public Slack channel that triages, remembers and acts on his behalf; Giovanni D'Antonio then covers training a cheap fast model with mid-training on proprietary data and why verifiers still need human grading. Mostly a product demo with a few reusable patterns.

## Ideas

- **Give a long-lived agent one Slack channel and a persistent file store as shared memory.** Every message in the channel starts a Devin session via an auto-triage automation; all sessions read and write one file store, which is how it recalls threads back to June. A nightly "memory and dreaming" pass consolidates and links notes so the store does not bloat. ([source](https://www.youtube.com/watch?v=G5HSZdJKzCQ))
- **Name a review mode in memory and have it fan out to two models.** After Meyer brain-dumped what he cares about in the public API (code quality, blast radius, fuzzing new endpoints), "scrutinous review" now runs one subagent on Opus and one on another model, each reviewing independently, then dedupes and reports. ([source](https://www.youtube.com/watch?v=G5HSZdJKzCQ))
- **Pre-authorise the agent to carry an outcome end to end.** Given a Node RCE advisory, the agent checked his apps, merged a version bump (they were not vulnerable) and posted a check mark in the channel, following standing instructions about how far to trust it. A status convention (check mark for done, a work-in-progress marker while running) tells others where it stands. ⚠️ Shown as one demo. ([source](https://www.youtube.com/watch?v=G5HSZdJKzCQ))
- **Give the agent your service-user credentials rather than its own, so access is governed by yours.** The agent acts with a personal access token as the user, so it sees only what the user can see (including DMs). Meyer says it "gets significantly smarter the more access it has". ⚠️ Asserted. ([source](https://www.youtube.com/watch?v=G5HSZdJKzCQ))
- **Keep human grading in the loop for verifiers.** Giovanni says no model can be trusted to write verifiers yet and Cognition does a lot of human review and grading, and they screen for attention to detail when hiring. ⚠️ Asserted. ([source](https://www.youtube.com/watch?v=G5HSZdJKzCQ))
