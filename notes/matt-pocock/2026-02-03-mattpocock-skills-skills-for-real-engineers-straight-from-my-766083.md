---
title: "mattpocock/skills: Skills for Real Engineers. Straight from my .agents directory."
url: https://github.com/mattpocock/skills
source: matt-pocock
kind: pinnacle post
published: 2026-02-03
words: 2053
tags: [skills, workflow, planning, subagents, review]
signal: 4
read: full
---

README of the author's skills repo: small composable skills, each aimed at a named agent failure mode (misalignment, verbosity, broken code, ball of mud), split by who can invoke them.

## Ideas

- **Split skills on one axis: user-invoked orchestrators versus model-invoked disciplines, and forbid a user-invoked skill from invoking another user-invoked one.** Author's repo keeps orchestration (grill-with-docs, to-spec, implement-spec, retro) separate from reusable disciplines (tdd, code-review, domain-modeling, grilling) that user skills call. Source: https://github.com/mattpocock/skills
- **Build small composable skills instead of adopting a process framework.** ⚠️ Author asserts that GSD, BMAD and Spec-Kit take control away and make process bugs hard to fix, while small skills stay adaptable and work with any model. Source: https://github.com/mattpocock/skills
- **Keep a shared-language glossary file (GLOSSARY.md) built during a grilling session and put ADRs next to it.** Author's example: a paragraph about making a lesson 'real' becomes 'the materialization cascade'; he claims fewer words, consistent names in code, and fewer thinking tokens, session after session. Source: https://github.com/mattpocock/skills
- **Run a grilling interview (grill-me / grill-with-docs) before any non-trivial change.** Skill makes the agent ask detailed questions until the design tree is resolved; the author calls it his most popular skill and uses it on every change (no measured result given). Source: https://github.com/mattpocock/skills
- **Review with two parallel subagents on two axes: Standards (repo coding standards plus a smell baseline) and Spec (does it implement the originating issue).** The code-review skill runs them separately so neither pollutes the other's context. Source: https://github.com/mattpocock/skills
- **Make the PR body a fixed shape: smallest visual summary, before/after evidence, and a merge-danger call (one-way or two-way door, blast radius).** Encoded in the pr skill. Source: https://github.com/mattpocock/skills
- **Implement a whole spec as a task graph: tracer-bullet tickets with declared blocking edges, implementer subagents across the ready frontier on one integration branch, then code-review.** implement-spec and to-tickets skills. Source: https://github.com/mattpocock/skills
- **Run a retro skill after sessions that proposes environment fixes (navigation, checks, standards, steering files, tooling), most severe first.** Plus improve-codebase-architecture every few days to surface deepening candidates as an HTML report. Source: https://github.com/mattpocock/skills
- **Gate debugging in phases: build a red feedback loop for the bug, minimise, hypothesise, instrument, fix, regression-test.** diagnosing-bugs skill; tdd skill enforces red-green-refactor one vertical slice at a time. Source: https://github.com/mattpocock/skills
- **Install one way per agent (plugin or skills.sh copy), never both, or every skill appears twice.** Install guidance in the README. Source: https://github.com/mattpocock/skills
