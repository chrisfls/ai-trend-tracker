---
title: "One dev, a new language, three months: the story of Exact"
url: https://newsletter.pragmaticengineer.com/p/exact-deepdive
source: gergely-orosz
kind: post
published: 2026-12-15
words: 3318
tags: [workflow, harness, parallelism, models, review]
signal: 4
read: full
---

A deepdive on Charlie Cheever's agent-driven build of Exact, a cross-platform framework with its own language, in about three months. The useful parts are the cross-linked markdown docs treated as source code, the agent fleet setup, and the choice to design compiler errors for agents. The cached item ends partway through section 4, and performance claims are the author's own benchmarks as relayed.

## Ideas

- **Treat linked specs as the source of truth.** In "Linked Literate Programming", about 2,000 cross-linked markdown files (research notes, RFCs, specs, explainers, plans, principles) are linked from the code and from each other, so agents find documentation as they go instead of loading it all. The specs are what agents regenerate the app from, which allowed a from-scratch rewrite in a couple of months. Cheever reports about 5,600 commits in November (around 180 a day), 75% from one engineer, and estimates 100× the changes of one engineer. [post](https://newsletter.pragmaticengineer.com/p/exact-deepdive)
- **Write compiler errors for agents.** Cheever noticed early that agents interpret compiler errors correctly, so he made useful errors a design goal of the new language, which made it easy for agents to adopt despite no training data. [post](https://newsletter.pragmaticengineer.com/p/exact-deepdive)
- **Give agents a fleet and a capability file.** About 19 machines (Macs, Linux boxes, Windows machines, physical phones) connected by Tailscale, with one shared file listing each machine's strength score, RAM and disk. The instruction "use the fleet if you want" lets agents SSH to the right machine, check load, and move when it is busy, for example needing an idle machine for a benchmark. [post](https://newsletter.pragmaticengineer.com/p/exact-deepdive)
- **Keep tasks as markdown files in the repo.** Issues live in an `issues` directory, and an agent moves a finished one to `closed`. Cheever judged Linear overkill for Exact. [post](https://newsletter.pragmaticengineer.com/p/exact-deepdive)
- **Split roles across models.** An orchestrator model (Fable 5.2 or Opus 5.5) splits work and picks a machine, Codex models write code, and Codex plus a second model run two "pedantic reviewers" for foundational code. ⚠️ Described, with no comparison. [post](https://newsletter.pragmaticengineer.com/p/exact-deepdive)
- **Rewrite mid-project instead of planning upfront.** Exact was rewritten from scratch three times in a year (v1 around June, v2 in September, v3 in December). ⚠️ Asserted as a new rule of development, with benchmarks only on UI scrolling. [post](https://newsletter.pragmaticengineer.com/p/exact-deepdive)
