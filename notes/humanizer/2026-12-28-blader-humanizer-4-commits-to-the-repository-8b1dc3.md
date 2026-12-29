---
title: "blader/humanizer: 4 commits to the repository"
url: https://github.com/blader/humanizer/compare/772ddef05eac...897c4c2d4ba6
source: humanizer
kind: repo changes
published: 2026-12-28
words: 1927
tags: [skills, prompting, testing, evals]
signal: 2
read: full
---

Humanizer deleted its 168-line package validator, kept only a `cmp` of the two skill copies in CI, and tightened the maintainer rules in `AGENTS.md`. It also restored a lost fact in a README example and added an editing check for it.

## Ideas

- **Add an editing case for each fact a rewrite dropped.** The README's pattern 26 "After" lost the 99% target; the fix restored it and added a case to `tests/edits.md` requiring the 99% target to stay distinct from the 99.4% result.
- **Replace a custom validator with a one-line check where one comparison is enough.** ⚠️ `scripts/validate-package.py` (versions, descriptions, pattern numbering, § references, 5,500-word cap) was replaced by `cmp SKILL.md skills/humanizer/SKILL.md`; no reason or result is given, and the other rules now rest on `AGENTS.md` prose alone.
