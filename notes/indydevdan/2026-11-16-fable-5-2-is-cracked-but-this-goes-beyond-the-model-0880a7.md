---
title: "Fable 5.2 is CRACKED but THIS goes BEYOND THE MODEL"
url: https://www.youtube.com/watch?v=hYIymEMB9x4
source: indydevdan
kind: video
published: 2026-11-16
words: 5910
tags: [subagents, parallelism, harness, prompting, models]
signal: 3
read: full
---

Lesson three of the course, on small agent teams: a lead agent fronting a few specialised durable agents, with chat rooms, a written communication contract and questionnaire-style approval requests. A short opening covers a new model release and when it is worth using.

## Ideas

- **Use a small team of specialists behind one lead agent instead of one generic agent, sub-agents or a swarm.** Each agent has its own context, model, prompt, tools and list (the pages it works on); the lead only manages the team and has no coding tools, so you talk to one agent. ⚠️ The author cites the model's system card showing a five-agent team beating a single agent and a pile of async agents; he did not run his own comparison.
- **Write a conversation contract into the team prompt.** Every agent reads the chat room but replies only when mentioned or asked, otherwise stays quiet; each message is short and links to the page of the agent's list item. Asking the lead a question produced no replies from the three members, who each logged that the message was addressed to the lead.
- **Let the lead run a multi-round discussion and then have each agent apply its own configuration.** The lead drove three rounds on settings for an image-generation build; each member then set its own thinking level, context cap and tools, and one agent downgraded itself to a cheaper model tier.
- **Queue decisions as questionnaires for the human.** The lead gathers recommendations from a specialist and presents architecture choices as a form (self-host, Postgres as queue, FastAPI); answers unblock the agents, which is the "near the loop" mechanism. Strip tools the lead does not need (coding tools, sub-agents, classifier).
- **Put a high-end model on orchestration and cheaper models underneath, at low effort settings.** The author's reading of third-party index numbers is that the new model at medium or low effort still beats most top models at a fraction of the cost; he says most people only need it for 500-line specs, hill-climbing loops or orchestration. ⚠️
