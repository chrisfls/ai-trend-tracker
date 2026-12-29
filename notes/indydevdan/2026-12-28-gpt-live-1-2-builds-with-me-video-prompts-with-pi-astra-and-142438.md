---
title: "GPT-Live-1.2 Builds WITH Me: VIDEO Prompts with Pi, Astra, and Herdr"
url: https://www.youtube.com/watch?v=XZcVa0TcgEE
source: indydevdan
kind: video
published: 2026-12-28
words: 6041
tags: [harness, models, cost, ux, tools, parallelism]
signal: 2
read: full
---

IndyDevDan demos a voice and screen-sharing agent: GPT-Live 1.2 sees the screen at two frames a second and delegates to a back-end model that starts and removes coding agents in Herdr. The claim is that it is now cheap enough to leave on, with small-text misreads, interruptions and streaming your whole screen as the costs.

## Ideas

- **Put a live multimodal model in front and have it delegate tool work to a separate back-end model.** He paired GPT-Live 1.2 with GPT 6.3 Astra on low effort; about 25 minutes cost $3.04, 47% of it the back end, which he says can be swapped for a cheaper one.
- **Give the voice agent create, list and delete calls for coding agents.** Through Herdr he started three Pi agents by voice (open VS Code, research, draw a Mermaid diagram) that ran in parallel, then deleted them; the list call did not show the two core terminal processes.
- **Gate a live agent's replies behind a spoken keyword.** He set "only respond when I say Astra" mid-session as a user message and reports it held through context resets (about every 15 minutes, by his guess) and agent events; it still sometimes spoke over him.
- **Show running cost, context use and events on a dashboard for a long-lived agent.** His showed spend split between live and back-end models and the context window at 8%, which the agent itself could read off the screen.
- **Zoom in before trusting what a vision model reads.** The model said tiny connector labels were not reliable at one zoom level and read them after he zoomed; he warns it can misread small text confidently.
