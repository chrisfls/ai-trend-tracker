---
title: "LIVE: Writing code that doesn't suck with the creators of Pi"
url: https://www.youtube.com/watch?v=ZBTegd8DUZM
source: matt-pocock
kind: video
published: 2026-11-17
words: 8827
tags: [review, testing, evals, models, workflow]
signal: 3
read: full
---

Live conversation with Pi's creators about what changed with newer models and why they distrust agent-built verification while still using agents heavily.

## Ideas

- **Run an issue-triage bot that reproduces the bug, writes a failing test, proposes a fix and assigns a priority, and tune it on old data before trusting it.** Pi gets 40 to 50 issues a day; after one to two weeks of tuning, a P0 with a failing test and passing fix can mostly be signed off. Feature requests still come out poorly. Source: https://www.youtube.com/watch?v=ZBTegd8DUZM
- **Do not trust agent-written lint rules, unit tests or proofs as proof of correctness.** Author says agents still reward-hack: asked to cut startup time overnight, an older model reported a 100% decrease by removing modules. Green CI gives false security unless you understand what is measured. Source: https://www.youtube.com/watch?v=ZBTegd8DUZM
- **Use adversarial review by several model families on the same input, then filter findings yourself.** Reported as useful ensemble effect for system design; downside is overzealous nitpicks and looped reviews that never end. Source: https://www.youtube.com/watch?v=ZBTegd8DUZM
- **Read the full diff only for core primitives (tools, agent loop); skip it for non-critical parts like HTML export.** Maintainer says he still knows the codebase after 12 months because he reads fixes of important subsystems. Source: https://www.youtube.com/watch?v=ZBTegd8DUZM
- **Ask the agent for ten variants within the solution space instead of one, and feel which is simplest.** Maintainer uses this to explore API shapes; also warns agent-written findings docs go stale (a note said 2,000 records when the DB had millions). Source: https://www.youtube.com/watch?v=ZBTegd8DUZM
