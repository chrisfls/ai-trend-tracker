---
title: "Earning Autonomy: From Missions to Workstreams — Luke Alvoeiro, Factory"
url: https://www.youtube.com/watch?v=PEkRWqhBbl4
source: swyx
kind: video
published: 2026-12-12
words: 3020
tags: [harness, parallelism, review, memory, evals, workflow]
signal: 4
read: full
---

Factory moved from Missions (plan everything first, then run for days) to Workstreams: standing goals with an orchestrator, shared memory and sandboxes, and an autonomy level the owner raises as the work proves out. The talk also covers code mode, a risk judge that reads policy from the mainline branch, and the regret-free merge rate as the bar. All numbers are Factory's own.

## Ideas

- **Let the model write one program for many tool calls.** Programmatic tool calling ("code mode"): moving 150 Linear tickets between projects took about 30 inference requests and a million tokens the normal way, and about 60k tokens as one generated program that prints only what is relevant. ([swyx](https://www.youtube.com/watch?v=PEkRWqhBbl4))
- **Replace a rigid agent DAG with a standing goal and a short-instruction orchestrator.** The DAG recreated Missions' problems: too rigid, too expensive and poor at generalizing. A workstream has a goal, identity, environment and memory, and the orchestrator's instructions are short: "delegate first, give each agent an area of ownership", delegating to existing areas. ([swyx](https://www.youtube.com/watch?v=PEkRWqhBbl4))
- **Climb an autonomy ladder one checkpoint at a time.** At L1 the workstream pauses for human review at spec, PR and merge, and at L4 it auto-merges. The owner sets the level, and accurate proposed changes or PRs merging at the expected quality are the cue to move up. His advice: pick the signal you waste the most time on and give it to a workstream at L1. ([swyx](https://www.youtube.com/watch?v=PEkRWqhBbl4))
- **Use the rate of merges without revert as the promotion bar.** The "regret-free merge rate" is the share of changes that merge and need no revert or follow-up fix, measured for agent and human PRs side by side. The L4 bar is AI changes breaking things less often than human ones. ([swyx](https://www.youtube.com/watch?v=PEkRWqhBbl4))
- **Have the risk judge read its policy from the mainline branch.** After code, security and QA reviews and a live preview, a judge gets the exact diff and a checkout to build and test, but takes its policy from main so the change cannot rewrite the rules it is judged by. ([swyx](https://www.youtube.com/watch?v=PEkRWqhBbl4))
- **Feed review guidelines and failure signals back automatically.** Weekly, an agent mines review comments for which ones authors acted on and writes them into guidelines. Daily, agents trace reverts, hotfixes and new Sentry errors back to the PRs that caused them. ([swyx](https://www.youtube.com/watch?v=PEkRWqhBbl4))
- **Give workstream agents a shared folder for memory, skills and findings.** Agents version skills there, pull in colleagues' PRs and review comments, and write findings per agent for the orchestrator to merge, so nothing starts cold. ([swyx](https://www.youtube.com/watch?v=PEkRWqhBbl4))
- **Don't run adversarial review at every milestone boundary.** It grew a mission from about 60 features to over 200, with a matching token bill and timeline. ([swyx](https://www.youtube.com/watch?v=PEkRWqhBbl4))
- ⚠️ **Standardize the process, not the output.** The talk gives Factory's own figures: in one October week about 800 PRs, 99% written by the agent, 52% from workstreams, and a Slack bug-report workstream that merges 53 PRs a week at full autonomy. No quality measure beyond the merge rate is shown. ([swyx](https://www.youtube.com/watch?v=PEkRWqhBbl4))
