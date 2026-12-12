---
title: "No Vibes Allowed: Solving Hard Problems in Complex Codebases – Dex Horthy, HumanLayer"
url: https://www.youtube.com/watch?v=rmvDxxNubIg
source: swyx
kind: pinnacle video
published: 2025-12-02
words: 4535
tags: [context, subagents, planning, review, workflow, harness]
signal: 5
read: full
---

Dex Horthy explains the research-plan-implement workflow his team built to make coding agents work in brownfield codebases without slop, organised around keeping the context window small and the human reading the plans.

## Ideas

- **Compact on purpose: have the agent write its context into a markdown file (exact files and line numbers that matter), review it, then start a fresh session from it.** Done whether or not the run is on track; he says an agent that gets yelled at repeatedly learns a "do wrong so the human yells again" trajectory, so restart instead of re-steering. Source: [No Vibes Allowed](https://www.youtube.com/watch?v=rmvDxxNubIg).
- ⚠️ **Stay in the "smart zone": keep usage below roughly 40% of a ~168k window and avoid many MCP servers that dump JSON.** The 40% line is a guideline ("your mileage may vary"), attributed to Jeff Huntley's research. Source: [No Vibes Allowed](https://www.youtube.com/watch?v=rmvDxxNubIg).
- **Use subagents to control context, not to play roles.** A subagent does the reading and searching in its own window and returns a short "the file you want is here" message. He explicitly rejects frontend/backend/QA subagent personas. Source: [No Vibes Allowed](https://www.youtube.com/watch?v=rmvDxxNubIg).
- **Run research, plan, implement as three phases with compaction between each, using open-sourced prompts.** Plans name files, include code snippets and spell out the test after each change, so "the dumbest model" can execute them. Result: a fix to a 300k-line Rust codebase (BAML) shipped the next morning and the CTO accepted it; 35,000 lines shipped in 7 hours with one PR merged a week later. Limit: removing Hadoop from Parquet Java failed and forced a restart at the whiteboard. Source: [No Vibes Allowed](https://www.youtube.com/watch?v=rmvDxxNubIg).
- **Generate codebase context on demand (research subagents slicing vertically through the code) instead of keeping in-repo docs.** Docs go stale ("the y-axis is the amount of lies"), so each task produces a snapshot of what the code actually does. Source: [No Vibes Allowed](https://www.youtube.com/watch?v=rmvDxxNubIg).
- **Review the plan and research, not only the diff, to keep the team mentally aligned; attach the agent thread to the pull request.** His team reads plans rather than 1,000 lines of Go; he cites Mitchell attaching Amp threads to PRs so reviewers see prompts and the final build. A bad research line sends the whole run wrong, so human effort goes to the highest-leverage step. Source: [No Vibes Allowed](https://www.youtube.com/watch?v=rmvDxxNubIg).
- **Scale the process to the task: skip research and plan for a button colour, run one research plus plan for a medium feature, do the full loop for hard cross-repo work.** Learned by repetition: pick one tool and get reps. Source: [No Vibes Allowed](https://www.youtube.com/watch?v=rmvDxxNubIg).
- ⚠️ **Do not outsource the thinking: plan length trades reliability against readability, so find the length your team will actually read.** Asserted from experience, not measured. Source: [No Vibes Allowed](https://www.youtube.com/watch?v=rmvDxxNubIg).
