---
title: "Everything I Hate About T3 Code"
url: https://www.youtube.com/watch?v=8m89zd891xo
source: theo
kind: video
published: 2026-12-20
words: 10844
tags: [harness, sandbox, ux, security, parallelism, tools]
signal: 3
read: full
---

Theo lists what is wrong with T3 Code, his multi-machine agent harness: weak thread groups for orchestration, no shared settings across machines, no cloud sandboxes, GitHub rate limits and app-store delays. Mostly product talk; the reusable parts are how he orchestrates and runs sandboxes under subscription terms.

## Ideas

- **Keep agents local and let them SSH into on-demand sandboxes, instead of provisioning your subscription's CLI in the cloud.** He says cloud provisioning of a logged-in Claude or Codex breaks terms of service, while an agent on your machine using SSH does not. He runs a 24/7 box that shells out to Blacksmith-style VMs (about $1,600 usage, 55 running at once, 1.8 TB RAM across swarms). He is an investor in the provider. [theo](https://www.youtube.com/watch?v=8m89zd891xo)
- **Give the agent a tool to message you separately instead of replying only in its final message.** A parent thread that mixes user questions and child updates gets a garbled transcript, because it weights both equally. Theo calls the thread model wrong for orchestration; this is his plan, not shipped. ⚠️ Asserted. [theo](https://www.youtube.com/watch?v=8m89zd891xo)
- **Run a separate dashboard thread beside the captain thread.** While the captain orchestrates, a second thread reports what is happening. Reported from his performance swarm. [theo](https://www.youtube.com/watch?v=8m89zd891xo)
- **Use an agent-controllable browser CLI rather than a Chrome extension or generic computer-use driver.** He found the Ardia CLI more reliable than extensions for agents, though unstable (crashes). ⚠️ Preference, no measurement. [theo](https://www.youtube.com/watch?v=8m89zd891xo)
- **Route GitHub traffic through a GitHub App and trim GraphQL queries.** An app gets up to 15,000 points an hour against 5,000 for a user; he costed each GraphQL layer and fell back to REST when cheaper. With about 3,300 open PRs and 150 to 400 merges a day, GitHub limits starve the team more than model limits. [theo](https://www.youtube.com/watch?v=8m89zd891xo)
- **Share a thread with a guest as proposed messages the owner approves.** The guest proposes, the subscription owner clicks send, which he reads as within the terms of service. ⚠️ His reading, after brief talks with the labs. [theo](https://www.youtube.com/watch?v=8m89zd891xo)
- **Ship a fix in the JS layer when the native fix would wait on app review.** For an iOS flicker bug he merged a JS workaround for an over-the-air update rather than a +17/-7 native change that needs Apple review (2 days to 3 weeks). [theo](https://www.youtube.com/watch?v=8m89zd891xo)
