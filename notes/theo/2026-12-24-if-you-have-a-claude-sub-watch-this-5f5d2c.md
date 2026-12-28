---
title: "If you have a Claude sub, watch this"
url: https://www.youtube.com/watch?v=vndWIXZtD1A
source: theo
kind: video
published: 2026-12-24
words: 8570
tags: [workflow, parallelism, evals, review, context, cost]
signal: 4
read: full
---

Theo uses Anthropic's holiday doubling of Claude limits to show how to run many more agent threads and keep the output mergeable: manage threads like an inbox, give long tasks a clear bar, let agents verify and cross-review, and mine session history.

## Ideas

- **Have an agent audit your session history for slow or blocked work.** Theo often prompts for the last 30 days, or the whole machine fleet, asking where agents took longer than expected or tool calls were slow, then goes through the cases to fix them. They report getting a lot of value from it, with no numbers.
- **Turn recurring failures from history into evals, then tune the skills, tools and prompts against them.** The prompt rebuilds each failure with its skills, tools, system prompt and CLAUDE.md/AGENTS.md, confirms it still fails, iterates until the score rises, trims context while the score holds, and commits the evals as regression checks. Theo says T3 Code's use of its orchestration tools improved after they and Gabriel spent months on this.
- **State a measurable bar in the task prompt rather than relying on `/goal`.** A prompt to cut bytes over the wire by 50%, making PRs as it went, ran 3 hours and yielded a handful of merged PRs among some poor ones. Theo says `/goal` often makes a model wake, check and stop again in a loop.
- **Give every PR from one swarm a shared title prefix.** Theo asked for a label such as "NBR" (Neon byte reduction) on each PR, so a run that goes too long can be found and closed all at once.
- **Have other models review and simplify each change, with a loop cap.** Theo asks two other models to verify soundness and find simplifications, and reports that often only one of three caught a serious problem. They recommend at most five loops, having once set off 40-plus rounds by accident.
- **Give agents the data and compute they need to verify their own work.** For a database overhaul that cut stored data by 80%, Theo put database snapshots on a NAS reachable from every machine and told the lead thread to spread threads so no machine was overloaded. They also say a repo must allow several dev servers on one machine.
- **Triage an old backlog with one subagent per item, and tell it to be bolder about closing.** A first pass over 100 PRs and issues found 10 to close, and after Theo said code is cheap and to be more willing, 25. A run with one agent per PR reviewed 900 and closed 385 of the oldest 1,000.
- **Run a repo-wide slop audit with many subagents before deleting.** The prompt researches examples of LLM-added junk, searches the code for them, and returns an itemized plan of what to delete. Theo landed a PR deleting 324,000 lines and says nobody on the team noticed.
- **⚠️ Raise the session history retention of each coding agent.** Theo says Claude Code and Codex keep only 30 days by default. They keep history indefinitely so audits, evals and spend analysis have data.
- **⚠️ Test which high-effort tasks would have done as well at low or medium effort.** Theo proposes turning at least 10 past high, xhigh and max requests into evals and rerunning them lower. They had not run it yet.
