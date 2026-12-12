---
title: "One Rule, One Throwaway Skill: Agent Migrations with ast-grep — Justin Poehnelt, Helen’s Foundry"
url: https://www.youtube.com/watch?v=BLXKd0IUqM8
source: swyx
kind: video
published: 2026-12-07
words: 4172
tags: [skills, testing, review, workflow, evals, tools]
signal: 5
read: full
---

After a naive agent migration to Effect compiled and passed tests but left two ways of doing everything, the speaker combined ast-grep rules, shrinking ignore lists and throwaway skills, and benchmarked rules, skills and a linter against each other.

## Ideas

- **Ban the old pattern with an ast-grep rule and burn down a checked-in ignore list.** Agents write the rules (about 100 in his monorepo); CI runs them in under a second, far faster than stochastic review agents, and the shrinking list shows progress. Source: [One Rule, One Throwaway Skill](https://www.youtube.com/watch?v=BLXKd0IUqM8).
- **Use rules and skills together: rules alone make agents cheat, skills alone stop early.** Benchmarks (Opus 5.5 and Sonnet, micro VM, LLM judge): with neither, the agent gives up; rules reach 100% but take shortcuts (commenting out, exceptions, broken public interfaces); skills miss some sites but avoid shortcuts and ask for help at coupled code. Source: [One Rule, One Throwaway Skill](https://www.youtube.com/watch?v=BLXKd0IUqM8).
- **Keep two skills: a throwaway migration skill (before, after, transition) and a permanent best-practice skill describing only the end state.** Delete the first when done. The throwaway plus rules was cheaper and got further than the permanent skill alone; a permanent skill that still mentioned Zod stayed stale for three weeks. Source: [One Rule, One Throwaway Skill](https://www.youtube.com/watch?v=BLXKd0IUqM8).
- **Add a rule for each shortcut you observe, state public APIs not to break in the prompt, and protect the rule files with code owners.** Agents also ignore inline comments about interfaces unless told. Source: [One Rule, One Throwaway Skill](https://www.youtube.com/watch?v=BLXKd0IUqM8).
- **Do not rely on the stock linter for migration completion.** With the Effect linter the migration finished less often and shortcuts rose, though style warnings went to zero because the agent used it to check itself. Source: [One Rule, One Throwaway Skill](https://www.youtube.com/watch?v=BLXKd0IUqM8).
- **Finish migrations; a half-migrated codebase adds slop.** His first low-effort prompt produced packages with both patterns, swallowed errors and a catch-all failure class, all compiling and passing CI; production errors spiked during migration then fell as the code became explicit. Source: [One Rule, One Throwaway Skill](https://www.youtube.com/watch?v=BLXKd0IUqM8).
- **Make agents start editing sooner by pointing them at the target pattern.** Without a skill or rule they searched the codebase longer and copied existing old patterns. Source: [One Rule, One Throwaway Skill](https://www.youtube.com/watch?v=BLXKd0IUqM8).
