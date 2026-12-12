---
title: "pstack's Playbooks, Explained as Factorio Factories"
url: https://alexop.dev/posts/pstack-playbooks-as-factories/
source: alexop
kind: post
published: 2026-10-08
words: 2156
tags: [skills, workflow, review, subagents, planning, testing]
signal: 4
read: full
---

Walkthrough of pstack's router skill and playbooks (bug fix, feature, refactor, perf, hillclimb, prototype, shipping, orchestrate) and the small skills they call. The recurring shape is a check step that can send work back.

## Ideas

- **Route tasks through one entry skill that matches the request to a playbook and copies its steps into a todo list.** `poteto-mode` picks from 23 playbooks, falls through to a skill that designs a bespoke playbook, and an Investigation playbook keeps read-only questions from editing files.
- **Fix bugs by reproducing first on the same surface, then land a failing test commit before the fix commit.** If it will not reproduce, add logging until it does; a unit test passing elsewhere does not count.
- **For refactors, pin current behaviour with a recorded test, delete dead code before building the new shape, and revert changes that keep output but do not read easier.**
- **Perf: vet the baseline, try the seven mantras cheapest first, stop when one meets the target, and put before and after in the PR ("No number, no PR").**
- **Hillclimb: require both a target and a minimum attempt count, log every attempt to `decision.tsv`, keep regression tests green, and pivot category after three losses.**
- **Review with `interrogate` (several reviewers read the same diff with the same rubric; a finding raised by two on their own is strongest; nothing auto-applied) and `arena` (same brief to N builders, a judge grafts the best parts).** The author notes in his Claude port all reviewers are Claude, so they differ by context, not model family.
- **Treat a verified PR on top of an unverified one as unsafe to land; every PR needs a verifier that did not write the code.** Also, a coordinator that never writes code, produces briefs, pilots them first, and refills a rolling window of workers. ⚠️ Descriptions of the plugin; the author reports no outcome data.

Sources: https://alexop.dev/posts/pstack-playbooks-as-factories/
