---
title: "If you have a Claude sub, watch this"
url: https://www.youtube.com/watch?v=D8PikZ1KhUo
source: theo
kind: video
published: 2026-10-11
words: 14285
tags: [workflow, parallelism, cost, harness, review]
signal: 4
read: full
---

Long guide to running many agent threads on subscriptions: remote boxes, a token proxy, and a way of working where threads are tasks you fire off and review later. Much of the first half is about subscription arbitrage and avoiding provider detection, which is not an adoptable pattern.

## Ideas

- **Treat threads as tasks, not histories: send in the background (cmd-enter), do not watch, return only when marked done or waiting, and settle finished threads to reach an empty sidebar.** He runs 10-plus threads, auto-settles untouched ones after a few days (bumped to 7), and dims working threads so they pull less attention. Sources: https://www.youtube.com/watch?v=D8PikZ1KhUo
- **Hand the agent the problem, not your solution, and involve it when you start thinking rather than when you finish.** Example: a screenshot plus "fix it"; if it fails, the problem is hard and deserves human thought. He once spent three weeks on a problem an agent reduced to a simple solution on the first ask. Sources: https://www.youtube.com/watch?v=D8PikZ1KhUo
- **Derisk both sides of merge: spend most tokens on verification before you look (he estimates 85-90% of usage), and make reverting take under 15 seconds.** Prompts end with tool use that makes the PR mergeable: build, Tailscale preview, file PR, babysit; some are allowed to merge themselves, so half his threads close unseen. Sources: https://www.youtube.com/watch?v=D8PikZ1KhUo
- **Keep agent work off the laptop on cheap always-on Linux boxes reachable over Tailscale, and keep fleet setup in a repo the agent uses to configure each new box.** Setup file lists tools, harnesses, proxy settings; a new machine is a prompt plus an SSH key. Claims macOS bottlenecks parallel agents and an old 4-8 GB PC beats it. Sources: https://www.youtube.com/watch?v=D8PikZ1KhUo
- **Auto load-balance new threads across connected machines instead of choosing one.** Mentioned as a feature in his harness; any repo with the same git origin groups across machines. Sources: https://www.youtube.com/watch?v=D8PikZ1KhUo
- ⚠️ **Use spare capacity on odd chores (triage all open PRs, revive abandoned side projects, collect records), and ask agents things that seem silly.** Asserted as a habit that teaches what agents can do; no results quantified. Sources: https://www.youtube.com/watch?v=D8PikZ1KhUo
