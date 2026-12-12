---
title: "\"Software Fundamentals Matter More Than Ever\" — Matt Pocock"
url: https://www.youtube.com/watch?v=v4F1gFy-hqg
source: matt-pocock
kind: pinnacle video
published: 2026-04-23
words: 3336
tags: [skills, planning, context, testing, workflow]
signal: 4
read: full
---

Conference talk arguing that specs-to-code produces ever-worse code and that old software-design books (Pragmatic Programmer, Ousterhout, DDD, Brooks) map directly onto fixing agent failure modes.

## Ideas

- **Replace plan mode with a grill-me skill that interviews you until you share a design concept with the agent.** Two lines of prompt: interview relentlessly, walk each branch of the design tree. Author reports 40 to 100 questions per session; the transcript then becomes a PRD or issues. ⚠️ He asserts it beats default plan mode, which is too eager to create an asset. Source: https://www.youtube.com/watch?v=v4F1gFy-hqg
- **Keep a ubiquitous-language file of project terms and read it yourself during planning.** A skill scans the codebase and writes tables of terms; author reports (from reading thinking traces) shorter, less verbose agent thinking and implementation closer to the plan. Source: https://www.youtube.com/watch?v=v4F1gFy-hqg
- **Do TDD to force small steps, because the rate of feedback is the agent's speed limit.** Agents write huge amounts of code then type-check; test-first fixes that. Needs a testable codebase. Source: https://www.youtube.com/watch?v=v4F1gFy-hqg
- **Restructure toward few deep modules with small interfaces so boundaries are testable; test at the interface.** An improve-codebase-architecture skill finds related code to wrap. Author says AI explores shallow-module codebases badly. Source: https://www.youtube.com/watch?v=v4F1gFy-hqg
- **Design the interface, delegate the implementation, treating deep modules as gray boxes.** Author says this saved his brain on non-critical modules; he writes module changes and interfaces into the PRD. Not for finance-like code. Source: https://www.youtube.com/watch?v=v4F1gFy-hqg
- **Do not run specs-to-code without looking at the code.** Author tried recompiling from a spec repeatedly and got worse code each run (software entropy); code is not cheap, bad code is the most expensive it has been. Source: https://www.youtube.com/watch?v=v4F1gFy-hqg
