---
title: "t3dotgg/tstack: 2 commits to skills/"
url: https://github.com/t3dotgg/tstack/compare/1a1d7b076a63...b4260d887cf2
source: theo
kind: repo changes
published: 2026-12-14
words: 6846
tags: [skills, review, workflow, subagents, prompting]
signal: 3
read: full
---

Theo cut six skills (PR babysitting, council review, full send, full stop, modernize, sol loop) from 470 deleted lines to 233 added by merging prose and dropping tool-specific steps, and added a rule to mark a PR as WIP when the user pushes back. The commit messages give no rationale beyond "Simplify".

## Ideas

- **Mark an open PR as WIP the moment the user pushes back.** `full-stop/SKILL.md` gained a "WIP on pushback" section. If the user disagrees, asks for changes or questions the diff, the agent first converts the PR to draft (`gh pr ready --undo`) and prefixes the title with `WIP:`. It then confirms auto-merge is off and the PR is not in a merge queue, iterates, and removes `WIP:` and marks it ready once resolved so CI and bots run.
- **Make a skill self-contained and not "read the other skill and follow it".** `full-stop` used to say "Read full-send and follow its workflow" with overrides. It now repeats the steps (finish, prove, open the PR, babysit, stop at the gate) in its own text, in about 55 lines against 43.
- **Stop when review fixes grow the PR.** `babysit-pr`, `council` and `sol-loop` each gained "If the PR size starts to grow meaningfully from review changes, stop immediately and check with the user". `sol-loop` also keeps its budget of 3 review rounds (5 for security, auth, permissions, data loss or concurrency) and stops early when a round only has nits.
- **Cut a skill by half and keep the decision rules.** `babysit-pr` went from 150 to about 45 lines, `full-send` from 142 to about 52 and `modernize` from 108 to about 42. The long "Testing permission" section of `full-send` became one bullet, and `babysit-pr` dropped separate T3 Code and `pr-wait` subsections for a two-bullet watcher rule. `sol-loop` dropped its ledger and the T3 tool mechanics (`orchestrator_capabilities`, `clientRequestId`, `taskId`) and kept the reviewer brief. `modernize` dropped "Age alone is not evidence, and sunk effort is not a reason to keep a PR alive". The diff gives no evidence that behaviour held.
- **Run a three-provider council with scores.** `council` starts three read-only delegates in parallel, one flagship model from each of three providers at high reasoning effort, asks each for a score out of 10, and loops fresh rounds until each reaches `N/10`. Delegates are told not to deduct points for missing permanent tests on narrow fixes. The results go in the PR description as a table, edited rather than posted as a comment. A missing score is written as `no score`.
