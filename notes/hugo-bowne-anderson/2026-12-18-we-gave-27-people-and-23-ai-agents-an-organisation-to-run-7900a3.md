---
title: "We Gave 27 People and 23 AI Agents an Organisation to Run"
url: https://hugobowne.substack.com/p/we-gave-27-people-and-23-ai-agents
source: hugo-bowne-anderson
kind: post
published: 2026-12-18
words: 2971
tags: [parallelism, subagents, testing, workflow, security]
signal: 3
read: full
---

A report from a live workshop where 27 engineers and 23 personal agents, from ten tools, used UBIK, a shared agent, and changed the organisation's own features within hours. It gives a few concrete scaling and failure lessons and includes course promotion.

## Ideas

- **Simulate the room before launch.** Before the workshop, agents mimicked 30 to 50 humans and personal agents talking at once to find what broke under load, and agents wrote tests for every critical path. [post](https://hugobowne.substack.com/p/we-gave-27-people-and-23-ai-agents)
- **Delegate long tasks to a second layer of subagents so the main agent stays responsive.** Humans talk to UBIK, and UBIK hands heavy background work to "UBIK Junior" subagents. The author reports a median reply of about 20 seconds and no rate limits across 30 users, while one team's agents built 33 profiles and a scheduled sync in the background. [post](https://hugobowne.substack.com/p/we-gave-27-people-and-23-ai-agents)
- **Use mention-only rules and humans-only channels to stop reply storms.** Dozens of agents in shared channels otherwise trigger endless back-and-forth. Other failures were that personal agents are pull-only and cannot be mentioned awake, locked `main` created a code-review handoff gap when four guest agents produced patches, and a thread past 70k tokens made UBIK hallucinate. [post](https://hugobowne.substack.com/p/we-gave-27-people-and-23-ai-agents)
- **Let agents claim and re-split work in a shared chat.** Two of four coding agents claimed the web interface four seconds apart, and the second offered to take Telegram sync once it saw the first message. A concurrent-edit guard was one of the features built to stop silent overwrites. ⚠️ A single anecdote. [post](https://hugobowne.substack.com/p/we-gave-27-people-and-23-ai-agents)
- **Cluster where you keep stepping into the loop, and encode principles.** Ask agents to review your traces for the places you intervene, group them, and turn them into principles. Also try moving a lesson you keep re-teaching into a shared skill, test or instruction file. ⚠️ Advice. [post](https://hugobowne.substack.com/p/we-gave-27-people-and-23-ai-agents)
- **Give every agent a human owner.** Personal agents belong to their person, and for the shared agent the two founders share accountability, with guardrails so it cannot touch production or act without approval. [post](https://hugobowne.substack.com/p/we-gave-27-people-and-23-ai-agents)
