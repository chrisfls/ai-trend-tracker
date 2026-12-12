---
title: "FORGET Loop Engineering. Agentic Engineering is about THIS"
url: https://www.youtube.com/watch?v=VQy50fuxI34
source: indydevdan
kind: pinnacle video
published: 2026-07-13
words: 6439
tags: [workflow, harness, sandbox, parallelism, testing]
signal: 4
read: full
---

Argues "loop engineering" is too narrow a name for what is really an AI developer workflow (ADW): deterministic code, agents and engineers composed into plan, build, test, review, ship pipelines, scaled up to a ticket-driven "software factory". Ends with practical advice for building them.

## Ideas

- **Run validators as code outside the agent and feed failures back into the same session.** Use the agent SDK: run the build agent, run lint, format, type check and tests as plain code, and on failure pass the output back with the same session ID. Do not write one skill that ends with "now run lint". The author says that gives separation of concerns and avoids untestable big skills, from "hundreds of ADWs" (asserted, no numbers).
- **Show up only at planning and review.** The human writes the prompt or plan at the start and reviews at the end; everything between (scout, plan, build, test, CI, fix) is code plus agents. Advanced teams skip hand-translating tickets into prompts.
- **Give each parallel agent its own sandbox instead of a worktree.** Worktrees isolate files and let agents run in parallel; per-agent sandboxes give full isolation, and the engineer can enter a sandbox to inspect the app, tests or web page during review.
- **Route tickets to different workflows and model tiers.** A router (an LLM call or code) classifies a ticket as chore, bug, feature or hotfix and picks the workflow. A chore gets one workhorse or lightweight agent plus lint and CI; heavy workflows use state-of-the-art models for scout and planner and a workhorse for build. Code moves ticket status between stages.
- **Race several sandboxed agents on a hotfix.** After a human approves the hotfix agent's approach (a specialised agent that does only the fastest safe fix), start 3 to 10 sandboxes in parallel and take the first that passes; failures return to the hotfix agent.
- **Design a workflow by doing it yourself first.** Run it end to end with an agent in the terminal, step into each node, then diagram it (Mermaid) and encode it. Start with the simplest loop and add nodes only for real problems.
- **Move steps from skills into code once in production.** Code costs no tokens, behaves the same each time and is fast. Keep nodes isolated, decoupled and single-interface so each handoff (plan to build, build to test) can be tested.
