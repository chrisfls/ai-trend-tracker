---
title: "mattpocock/skills: 7 commits to the repository"
url: https://github.com/mattpocock/skills/compare/6634aff3416b...a4351dd7ce7a
source: matt-pocock
kind: repo changes
published: 2026-12-27
words: 2631
tags: [skills, prompting, testing, planning, workflow]
signal: 4
read: full
---

A conditional instruction that never fired became a plain trigger, a naming rule was added to domain modeling, and a rejected feature request is now written down with its reason.

## Ideas

- **Replace "where possible, at pre-agreed X" with a trigger the agent can observe.** `skills/engineering/implement/SKILL.md` said to call `tdd` "where possible, at pre-agreed seams"; it now says "Before you change behaviour, call the Skill tool with tdd", because the old wording waited on an agreement nothing made.
- **Record rejected skill requests in a file with the reason.** New `.out-of-scope/grilling-pre-round-steps.md` lists five requests for a step before the interview, and says the rounds already challenge the premise and a fixed preamble would run on every session.
- **Qualify a generic noun only when it would mean two things.** `domain-modeling/SKILL.md` added that within one context "action" or "status" takes its owner's name (**Message Action**), and stays bare across contexts.
- **Remove permissive settings that generated reports do not use.** `HTML-REPORT.md` dropped Mermaid's `securityLevel: "loose"`, since the report uses no HTML labels or click handlers.
