---
title: "The Pragmatic Engineer essay challenge: category winners and essays worth reading (Part 2)"
url: https://newsletter.pragmaticengineer.com/p/essay-challenge-part-2
source: gergely-orosz
kind: post
published: 2026-12-22
words: 5588
tags: [testing, review, workflow, harness, career, parallelism]
signal: 4
read: full
---

Excerpts from reader essays on how AI changed software work: the strongest argue that the job moved to guardrails and high-level tests, while review and human attention became the limits. Summit promotion and links to unexcerpted essays fill much of the rest.

## Ideas

- **After fixing a bug, guard against its whole class.** Cate Huston writes a test and then asks how to make that class impossible, because an AI repeats a mistake endlessly; in September fixes were over a third of merged PRs, and Huston puts guardrail work at around a third of output.
- **Make high-level tests the boundary between human and agent, and spend review there.** Adam Tornhill has the agent write them first after the plan and spends 90% or more of manual review time on them, having dropped TDD's small steps for agents.
- **Require a failing test before a bug fix, and check the agent did not weaken it.** Tornhill has seen agents delete the failing test or change its condition to match the wrong code; with that test as evidence, Tornhill does not read the fix.
- **Enforce maintainability with linters and code health checks, not the model.** Tornhill runs deterministic tools plus custom domain rules, so quality does not depend on the model having a good day.
- **Match autonomy to the task's uncertainty.** Tornhill lets agents run local bug fixes and well-understood features, but stays involved in research work after scrapping whole branches that nobody understood.
- **Run one unattended maintenance agent and one focus task.** Tornhill finds agents scale and attention does not, and can rarely sustain agentic coding for more than a couple of hours.
- **Watch CI spend and guardrail value, not just tokens.** In September Huston's CI cost more than AI on a Max subscription; Huston checks at least monthly that each guardrail adds value.
- **⚠️ Expect review to be the bottleneck when PR volume rises.** A runner-up essay reports Framer froze hiring as PRs grew more complex and turnaround went up.
