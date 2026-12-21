---
title: "Multiplayer Software Factories — Patrick Debois, Tessl"
url: https://www.youtube.com/watch?v=jff02Et8VvA
source: swyx
kind: video
published: 2026-12-14
words: 5126
tags: [workflow, parallelism, review, planning, testing, cost]
signal: 3
read: full
---

Patrick Debois lays out what breaks when a whole team runs coding agents against one main branch and one backlog: conflicts, slow CI, clashing intent and review load. He says plainly that it is a survey of what people try, not a canned solution.

## Ideas

- **Have each agent claim a task and declare the files it will touch before it starts.** Ownership can be carved by directory, file or function so agents do not collide; the claim is written to the ticket. ⚠️ He lists the strategies without saying which works. ([source](https://www.youtube.com/watch?v=jff02Et8VvA))
- **Freeze more than the code per agent run.** Versioned test data, a pinned view of context and forked memory/disk/API state stop the world changing under an agent mid-task. ⚠️ Described as emerging tooling. ([source](https://www.youtube.com/watch?v=jff02Et8VvA))
- **Test the combined intent of merged changes, not only each PR's tests.** His example: one PR changes `total` to cents while another builds an invoice page on `total`; both pass alone and the invoice shows cents. Speculative merge queues that test combinations of queued PRs are the nearest tooling. ([source](https://www.youtube.com/watch?v=jff02Et8VvA))
- **Let agents renegotiate ticket scope and resolve conflicts at merge time.** Options he lists: lock, retry, redo as rebase, merge by function, or redirect an agent when a landing PR will conflict. ⚠️ Asserted. ([source](https://www.youtube.com/watch?v=jff02Et8VvA))
- **Scale review effort by risk read from the path.** Docs changes versus authentication are visible from folders and code owners; use canary and rollback for medium risk and keep humans on high risk instead of a fully dark factory. ([source](https://www.youtube.com/watch?v=jff02Et8VvA))
- **Ask agents for options, not open questions, and open a pre-configured IDE when a human must step in.** ⚠️ Asserted. ([source](https://www.youtube.com/watch?v=jff02Et8VvA))
- **Run a nightly or weekly maintenance loop on the factory's context, skills and standards, and budget cost per feature.** His team is working on runaway-agent cost caps. ⚠️ Work in progress. ([source](https://www.youtube.com/watch?v=jff02Et8VvA))
