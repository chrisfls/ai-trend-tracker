---
title: "5 Agent Skills I Use Every Day"
url: https://www.aihero.dev/5-agent-skills-i-use-every-day
source: matt-pocock
kind: post
published: 2026-12-21
words: 1283
tags: [skills, planning, testing, workflow]
signal: 3
read: full
---

The author encodes their process in skills, from an interview about a plan through spec, tickets and TDD to architecture cleanup, because agents have no memory and need a fixed path.

## Ideas

- **Have a short skill interview you about every branch of a design before planning.** The `grill-me` skill is three sentences and tells the agent to read the code instead of asking where it can; one session asked 16 questions, others 30 to 50.
- **⚠️ Write the spec from the conversation without a second interview.** `to-spec` explores the repo, confirms the test seams and publishes to the issue tracker.
- **⚠️ Break the spec into vertical-slice tickets with blocking relations.** `to-tickets` makes each one cross all layers, so parallel agents can take unblocked ones.
- **⚠️ Run an architecture pass weekly or after a burst of work.** `improve-codebase-architecture` looks for shallow modules to deepen, which makes test boundaries clearer and, the author says, agent output better.
