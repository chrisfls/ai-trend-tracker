---
title: "Build Your First Kiro Crew App — Arundeep Nagaraj & Dan Kiuna, AWS"
url: https://www.youtube.com/watch?v=5jxA7FRxFso
source: swyx
kind: video
published: 2026-12-16
words: 6645
tags: [workflow, subagents, parallelism, review, ux, harness]
signal: 3
read: full
---

An AWS workshop on building a Kiro Crew "app" (a plugin of skills, MCP servers, cron jobs and memory plus a custom UI bundle) that turns an issue backlog into a triage board with reproducer, fixer and reviewer subagents. Mostly product walkthrough; the pattern is the workflow, not the tool.

## Ideas

- **Replace a chat UI with a board when the work is a queue of items.** Their argument is that long triage chats lose older cards from context and force you to poll the agent; a board shows state per issue and survives session length. ⚠️ Asserted. ([source](https://www.youtube.com/watch?v=5jxA7FRxFso))
- **Build the triage flow as stages with a human decision point.** Issues route to bug, feature request or needs-your-opinion; you press agree, reject or park, and a re-run re-analyses the list. The Kiro Crew repo itself gets about 195 issues a day. ([source](https://www.youtube.com/watch?v=5jxA7FRxFso))
- **Add a reproducer agent that attaches the real failing command and output to each bug card.** The workshop's lab two does this for a small CLI called `jot`, so the maintainer judges from evidence. ([source](https://www.youtube.com/watch?v=5jxA7FRxFso))
- **Loop a fixer and a reviewer subagent until green, then stop at a human merge.** On "agree", the two run in a loop and the card lands in ready-to-merge with a diff; the agent never merges, though they note you could auto-merge on conditions. Subagents run in parallel, queued when memory is tight. ([source](https://www.youtube.com/watch?v=5jxA7FRxFso))
- **Build the app by prompting the harness itself.** Each lab step is a prompt to Kiro, which then uninstalls and reinstalls the app with its new configuration; apps share via a GitHub repo and a manifest. ⚠️ Shown on a small mock backlog of about 100 issues. ([source](https://www.youtube.com/watch?v=5jxA7FRxFso))
