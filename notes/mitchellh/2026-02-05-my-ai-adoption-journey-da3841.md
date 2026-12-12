---
title: "My AI Adoption Journey"
url: https://mitchellh.com/writing/my-ai-adoption-journey
source: mitchellh
kind: pinnacle post
published: 2026-02-05
words: 2398
tags: [workflow, harness, parallelism, planning, testing]
signal: 5
read: full
---

Mitchell Hashimoto's six-step path from chatbot to agent: reproduce your own work with agents, run end-of-day triage agents, outsource slam-dunk tasks, and engineer the harness so each mistake is prevented permanently.

## Ideas

- **Engineer the harness: whenever an agent makes a mistake, add a line to AGENTS.md or a programmed tool so it never repeats.** Each line of Ghostty's AGENTS.md maps to a past bad behaviour and "almost completely resolved them all"; tools include scripts for screenshots and filtered test runs, paired with an AGENTS.md note.
- **Give the agent a way to verify its work.** Learned from doing the same commits twice (by hand and with the agent, without seeing his solution); verifiable tasks mostly self-correct and regressions are prevented.
- **Split vague work into planning and execution sessions and break big tasks into small actionable ones.** Same learning from the reproduce-your-work exercise.
- **Run end-of-day agents in the last 30 minutes: deep research, parallel agents on vague ideas, and issue/PR triage via `gh`, with no permission to respond.** Gives a "warm start" next morning; most runs finish in under 30 minutes.
- **Each morning, filter the triage results to tasks an agent will almost surely solve, and run them one at a time in the background while you do other work.** Turn off agent desktop notifications; you decide when to check. He argues it keeps skill formation on tasks you still do by hand.
- **Aim to always have one agent running, with slower deeper models (30+ minutes per small change).** He reports reaching only about 10 to 20 percent of a working day so far, and deliberately runs one agent, not many.
- **Know when not to reach for an agent.** Part of the efficiency gain came from avoiding tasks it will likely fail; revisit priors as models change.

Sources: https://mitchellh.com/writing/my-ai-adoption-journey
