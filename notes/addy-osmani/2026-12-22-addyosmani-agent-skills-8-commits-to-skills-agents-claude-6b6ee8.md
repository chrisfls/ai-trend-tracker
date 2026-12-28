---
title: "addyosmani/agent-skills: 8 commits to skills/, agents/, .claude/"
url: https://github.com/addyosmani/agent-skills/compare/6d9652ef3c1d...702dac3bb228
source: addy-osmani
kind: repo changes
published: 2026-12-22
words: 1542
tags: [skills, testing, workflow, planning]
signal: 3
read: full
---

The skills stop overriding the repository's own test policy and merge the plan and task reviews in the spec-driven diagram. Four code examples that were unsafe to copy are also corrected.

## Ideas

- **Let a testing skill defer to the repository's test policy, with a default and a report.** `skills/test-driven-development/SKILL.md` said to run the full suite before completion; it now says to read `AGENTS.md`, README, CONTRIBUTING and CI for when checks run, run the full suite only if the policy leaves timing unspecified, and report which focused checks ran and why the full suite was deferred. The completion checklist and bug-fix flow changed to match, and the release added a TDD eval case for a local test policy.
- **Gate plan and task list with one human review.** `skills/spec-driven-development/SKILL.md` showed separate Plan and Tasks reviews; it now shows `PLAN + TASKS` and says to present both together and wait for approval before implementing, matching the `/plan` command.
- **Check the code examples in skills for what happens when they are copied.** Agents copy them: the old cache example marked every API response `public`, which the release note says let a CDN serve one user's response to another. It now shows a `private` per-viewer route beside a `public` shared one, and the idempotency and pagination examples gained decline handling and an `id` tie-break.
- **State which migration steps are not reversible.** `skills/deprecation-and-migration/SKILL.md` said each step is reversible; it now excludes the contract step, requires making a `NOT NULL` column nullable before writes stop, and says a `down` migration restores the shape but not the data.
