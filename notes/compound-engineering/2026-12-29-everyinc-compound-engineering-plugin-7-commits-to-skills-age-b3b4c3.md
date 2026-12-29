---
title: "EveryInc/compound-engineering-plugin: 7 commits to skills/, .agents/skills/, docs/solutions/skill-design/"
url: https://github.com/EveryInc/compound-engineering-plugin/compare/968d5ad445a5...218571a3e063
source: compound-engineering
kind: repo changes
published: 2026-12-29
words: 3012
tags: [skills, prompting, harness, workflow, review]
signal: 3
read: full
---

The autonomous-run skill (`afg`) tightens what an unattended agent may delete and must report at the end, and tells its fresh-context audit reader which phase the run is in. The other changes are script fixes for audit and board output, closed pipes, and Windows and non-UTF-8 paths.

## Ideas

- **Give cleanup a single owning command and forbid removal outside it.** `skills/afg/references/run.md` said "Nothing this run started outlives its use"; it now says to clean up "only through the step that owns it", that `clean` alone removes branches, worktrees and saved test logs, and that whatever `clean` does not remove is retained.
- **Make the end-of-run report name leftovers the cleanup script skipped.** `run.md` now requires reporting failed removals and known leftover branches or worktrees from autonomous runs, "even when `left` is empty", and bounds it: no inventory of unrelated branches, worktrees or recent logs.
- **Tell a fresh-context reviewer what phase the work is in, but not what to conclude.** `references/trail.md` now passes the audit reader "no more work will be adopted" and that `clean` runs after the read, and widens "no word on what this run thinks is important" to add "or what to conclude". The commit is titled "tell the audit reader when final cleanup runs".
