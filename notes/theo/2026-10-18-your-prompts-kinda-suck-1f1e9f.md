---
title: "Your prompts kinda suck"
url: https://www.youtube.com/watch?v=m-B3jIMMmUE
source: theo
kind: pinnacle video
published: 2026-10-18
words: 6810
tags: [prompting, workflow, harness, skills, tools]
signal: 4
read: full
---

Theo argues engineers over-engineer features that should be prompts: ask the agent for the report, visualizer or diagnosis, and build only the primitives (data access, MCP, CLIs) that let prompts do more.

## Ideas

- **Replace a planned feature with a prompt when the output is information, not behaviour.** Theo asked an agent to break down every tool call's duration from local history (found a home-directory search running 41.7 minutes) and to visualize his context window (found a proxy adding 70k tokens to every request for two months), rather than building dashboards. If he repeats a prompt, he promotes it to a skill or CLAUDE.md.
- **Replace a scripted flow with one long playbook prompt piped into the user's own agent.** His `npx t3 triage` command writes machine facts to a context file and starts Claude Code or Codex with a markdown playbook (ask what went wrong, read facts, check for a newer playbook, clone source, investigate, check upstream, file an issue with secrets removed, prefer commenting on duplicates). He reports it shrank from thousands of lines to about 5 lines of code plus 30 of markdown and works better.
- **Put the debugging entry point in the CLI so it works when the GUI will not open.** Same triage command: it runs in the terminal precisely because the desktop app may be failing to launch.
- **Choose subagent models by prompting the orchestrating agent, not by adding a picker.** Theo told one model to "spin up two Opus 5.5 delegates, summarize, then start a new thread on Grok 4.7 to implement", on a chosen machine, and it did. The point: the model already chooses subagents, so a UI setting adds nothing.
- **Ask the agent what it can and cannot access, then use the answer as a spec.** He asked Codex to describe its computer-use capabilities in detail, pasted the answer into another agent with "clone as much as you can", and got a PR; he also asks "why didn't you attach a screenshot, what tool would help?" and "is the data available to debug rendering issues, and how should we expose it?".
- **Spend engineering on primitives that let prompts do more: expose the app over MCP, add inline visualizer output, log the data agents will need.** Examples: a T3 Code MCP so Codex can start Claude threads, web MCP on a dashboard, and a gap he names (agent-generated visualizers should render inside the app, not a separate HTML page).
- ⚠️ **Connect the inbox to the agent and let it watch for events and trigger work.** Theo says linking email to ChatGPT cut his inbox checks from about 10 a day to about 1, and an agent can see an AWS bill email, investigate the dashboard and spawn threads; asserted, no measurements.
- ⚠️ **Replace a meta-dashboard of buttons with a chat thread connected to all environments.** He stopped building a thread-management dashboard with per-action buttons and instead plans a meta-thread that can rename, close, merge and re-categorize across machines on request; asserted, not shipped.
- ⚠️ **Let long background runs finish rather than optimizing for speed.** He says latency matters less once work runs in the background and pops up when ready.
