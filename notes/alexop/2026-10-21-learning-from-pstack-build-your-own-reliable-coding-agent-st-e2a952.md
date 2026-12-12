---
title: "Learning from pstack: Build Your Own Reliable Coding Agent Stack"
url: https://alexop.dev/posts/learning-from-pstack/
source: alexop
kind: post
published: 2026-10-21
words: 1990
tags: [skills, testing, workflow, review, planning]
signal: 5
read: full
---

Meetup talk write-up: study pstack to learn what a trustworthy agent workflow needs (verification, encoded skills, codebase design), with a worked example of generating a reusable per-app verification skill.

## Ideas

- **Generate a per-app verification skill: a `SKILL.md` with a lifecycle (launch, doctor, drive, evidence, cleanup) plus one feature file each with route, steps, expected result and gotchas.** pstack's `create-verification-skill` did this for his Vue game; the next session needed only "verify and do a smoke test", and the agent ran 11 existing tests (5 unit, 3 browser, 3 end-to-end) and kept screenshots and an action log.
- **Require the report to list what was not verified.** In the run, a conflicting Chrome session left combat and audio unchecked and the report said so.
- **Check the side effect, not just the visible change: a sold tower must disappear and the refund must be exactly 99 salvage, once.** Gotchas in the feature file (check before combat, since kills change the balance) stop false passes.
- **Keep the feature map fresh with `maintain-verification-skill` (inspect source, exercise each feature, prove each correction).** Not automatic; you invoke or schedule it.
- **Run plan, implement, review, then verify as separate steps; review and verify catch different failures.** Prompt with goal, constraint and proof ("verify the saved choice after reload"); "inconclusive or wrong-surface is not a pass"; trust artifacts, not self-reports.
- **Name the review rubric inside the playbook (correctness, security, maintainability, tests) and put the model roles in a setup file (implementation, judgment, review panel).** Noted from how pstack splits criteria into an `interrogate` skill.
- ⚠️ **Treat codebase patterns as the highest-leverage investment because agents copy them.** Asserted.

Sources: https://alexop.dev/posts/learning-from-pstack/
