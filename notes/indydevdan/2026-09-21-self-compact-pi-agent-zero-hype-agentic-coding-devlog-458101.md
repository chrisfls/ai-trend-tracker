---
title: "Self-Compact Pi Agent: ZERO HYPE Agentic Coding Devlog"
url: https://www.youtube.com/watch?v=3b0U4_02bAE
source: indydevdan
kind: video
published: 2026-09-21
words: 6766
tags: [context, harness, prompting, cost, evals]
signal: 4
read: full
---

The author builds a Pi agent harness extension in which the agent decides when to compact its own context, then runs the same hand-written plan through three harness and model combinations and tests the result with cheap models.

## Ideas

- **Give the agent a self-compact tool with a note to itself.** One tool call compacts the context, and the note is added to the summarisation prompt so it survives. In the test a cheap model hit the notice, then the warning, wrote a note (goal, done, next action) and compacted, then carried on.
- **Use three context thresholds: notice, warning, force.** Leave a wide gap between notice and warning so the agent can reach a natural stopping point, and a short gap to the force line, where the harness blocks every other tool until the agent compacts. A context bar in the terminal shows cached, uncached, free and the three markers.
- **Own the compaction and nudge prompts.** Replace the default compaction prompt plus the soft-notice and warning user prompts (Pi allows it, the author says Codex does and Claude Code does not). He found Fable wrote better versions of these prompts than Astra.
- **Set thresholds around cost cliffs.** With GPT pricing doubling above 270K tokens, notice at 225K, warning at 250K, force at 270K, so the agent compacts before the bill doubles.
- **Write plans with a definition of done and a "how you're graded" rubric.** The draft plan has problem, solution, plan-build-verify workflow, end-state definition of done, and bullets such as instant failure for writing outside the working directory or reading another agent's spec. ⚠️ Claim that rubrics work because models are trained against grades; no comparison shown. Same plan with path variables ran on three harnesses (a `just` file per harness): Claude Code with Fable 5.1 took 50 minutes and 500K tokens, Codex with Astra 21 minutes and 136K, and GLM 5.2 reached 98% context and did not finish.
