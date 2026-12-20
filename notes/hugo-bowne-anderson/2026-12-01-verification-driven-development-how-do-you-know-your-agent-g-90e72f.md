---
title: "Verification-Driven Development: How Do You Know Your Agent Got It Right?"
url: https://hugobowne.substack.com/p/verification-driven-development-how
source: hugo-bowne-anderson
kind: pinnacle post
published: 2026-12-01
words: 1151
tags: [testing, review, skills, evals, workflow]
signal: 3
read: full
---

Show notes for a podcast on when to verify agent work with deterministic tests, with another agent, or by a human. Guests describe one-job-at-a-time review skills and pre-mortems. The page lists topics and does not give the details or results.

## Ideas

- **Run code reviews with one job at a time.** Matt Honnibal's review skills introduce bugs to see whether the tests catch them, audit exception handling, and write pre-mortems: realistic post-mortems for bugs that have not happened, from reasonable future edits. The aim is to learn whether code that passes today survives the next change. ⚠️ Described, with no results. [post](https://hugobowne.substack.com/p/verification-driven-development-how)
- **Verify infrastructure by running the configuration and inspecting what it created, not the exit code.** Eleanor Berger's approach is described as much stronger than checking an exit code. ⚠️ Asserted. [post](https://hugobowne.substack.com/p/verification-driven-development-how)
- **Use a script where one is enough, and an LLM for the fuzzy step only.** Honnibal uses an LLM for the release-note draft inside a procedural workflow, and Berger lets her agent decide when a scheduled job needs a model at all. [post](https://hugobowne.substack.com/p/verification-driven-development-how)
- **Expect weaker catches in unfamiliar domains.** Honnibal spots mistakes quickly in code they know well, but was slower to see wrong answers on Kubernetes, which they knew less. [post](https://hugobowne.substack.com/p/verification-driven-development-how)
