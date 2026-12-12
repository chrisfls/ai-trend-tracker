---
title: "The Pi Coding Agent: The ONLY REAL Claude Code COMPETITOR"
url: https://www.youtube.com/watch?v=f8cfH5XX-XU
source: indydevdan
kind: pinnacle video
published: 2026-02-23
words: 10953
tags: [harness, subagents, tools, mcp-vs-cli, workflow, security]
signal: 4
read: full
---

A tour of the Pi coding agent, a minimal open-source harness (about 200-token system prompt, four tools) that is customised through stackable TypeScript extensions. The author builds task gating, subagents, teams, chains and a meta-agent on top of it and recommends hedging with it alongside Claude Code.

## Ideas

- **Add a "till done" gate: block every tool call until the agent has an open task.** A Pi extension hooks tool calls so even `ls` is refused until the agent adds an item to a task list; items must be marked in progress then done, and the agent cannot clear the list without human approval. With Haiku as the model, it completed a 16-file annotate-every-file task, and unfinished tasks prompt the agent to keep going. The author says harness control can make up for weak models.
- **Build subagents, agent teams and agent chains as harness extensions.** A dispatcher tool lets the primary agent delegate to scout, planner, builder, reviewer, documenter and red-team agents; teams are defined in a YAML file; a chain runs three scouts back to back, each over the previous output. The primary agent did no work itself. Cheaper models (Gemini Flash, Haiku) drove the teams.
- **Swap the system prompt per specialist.** A `/system` command lets one harness become a browser agent (Playwright CLI skill) or any other specialist. The author argues one generic agent is worse than specialised ones.
- **Put damage control in hooks.** A damage-control extension blocked `rm -rf .claude` and any other pattern; Pi exposes over 25 lifecycle hooks (claimed) versus Claude Code's fewer.
- **Prefer CLI and skills to MCP.** Pi ships with no MCP support and only read, write, edit and bash tools; extra capabilities arrive as scripts or CLIs called from skills, and tools can be registered inside the in-loop harness. ⚠️ The ~200-token prompt versus Claude Code's ~10,000 is asserted as better ("let the model cook") without a comparison.
- **Make a meta-agent that consults domain-expert agents before editing.** Eight expert agents, one per area of Pi's docs, are prompted in parallel by a primary agent, which then makes the edit. Used to generate new Pi agents to spec.
- **Surface agent state in persistent UI widgets.** A widget showing the stated purpose, tools used so far and token counts stays on screen across turns, so you do not lose track of many agents.
- **Hedge across harnesses.** The author runs roughly 80% Claude Code and 20% Pi for experimental work, and says Claude Code stays the choice for enterprise teams. Pi can be version-pinned or forked.
