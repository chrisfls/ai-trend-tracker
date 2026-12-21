---
title: "Dark Factories Are Total Bullshit — Atlassian CEO Mike Cannon-Brookes"
url: https://www.youtube.com/watch?v=5AC_gIAjrtg
source: swyx
kind: video
published: 2026-12-18
words: 11870
tags: [context, memory, mcp-vs-cli, review, cost, workflow]
signal: 3
read: full
---

Atlassian's CEO argues that agent work needs a typed, pre-indexed context layer (the Teamwork Graph) and that "dark factories" with no human review will fail, while some changes can safely skip review. Most numbers are vendor claims; the useful parts are the cost and review habits.

## Ideas

- **⚠️ Serve agents a pre-indexed, typed context graph through a CLI rather than letting them crawl links.** Atlassian says its Teamwork Graph (250B+ objects and connections) hands the harness only the relevant fragment of work items, PRs and docs, and reports 20 to 40%+ token savings on equal tasks, with the CLI saving more than the MCP server. Vendor claim, no benchmark shown. [swyx](https://www.youtube.com/watch?v=5AC_gIAjrtg)
- **⚠️ Turn finished agent sessions into memories through a hook.** The CLI registers hooks that send each session to the graph; Atlassian extracts the links, builds memories and feeds them into the next context query. Described, not demonstrated. [swyx](https://www.youtube.com/watch?v=5AC_gIAjrtg)
- **Run a small test before sending an agent on a "do this times a thousand" task.** The CEO spent "a few thousand bucks" on an overnight run; a step that is 90 to 99% accurate gives garbage over a thousand loops, so he now shares such mistakes internally and checks small first. [swyx](https://www.youtube.com/watch?v=5AC_gIAjrtg)
- **Decide per change class whether it needs human review, instead of all or none.** He rejects both "review everything" and "dark factory", says the split (80/20 or 20/80) is still unknown, and wants the factory itself to keep evolving. ⚠️ Asserted. [swyx](https://www.youtube.com/watch?v=5AC_gIAjrtg)
- **Pick the agent mode per task: pair, delegate, ask for options, or autonomous loop; and have the agent quiz you before it starts.** He asks coding agents to question him on his own thinking first, and for exploratory work asks for a few options to choose from. ⚠️ Asserted. [swyx](https://www.youtube.com/watch?v=5AC_gIAjrtg)
- **Run only a subset of tests per merge and the full suite repeatedly in the background, backing out a broken merge.** Atlassian says CI wait is its main bottleneck as merges grow; teams are experimenting with this split. ⚠️ Experiments, no result given. [swyx](https://www.youtube.com/watch?v=5AC_gIAjrtg)
