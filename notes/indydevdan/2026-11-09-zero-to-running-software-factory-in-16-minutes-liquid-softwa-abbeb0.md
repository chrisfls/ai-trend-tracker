---
title: "ZERO to RUNNING Software Factory In 16 Minutes (LIQUID Software)"
url: https://www.youtube.com/watch?v=GRlcm3wmOqs
source: indydevdan
kind: video
published: 2026-11-09
words: 3813
tags: [subagents, harness, skills, workflow, cost]
signal: 3
read: full
---

Lesson two of the same course: mount an empty agent-factory template into a codebase with one skill, then configure it from a 150-line plan into an analytics agent. New features shown are tool-call summaries and budgeted, specialised subagents.

## Ideas

- **Summarise tool calls with a lightweight model for readable observability.** Every N tool calls (set live from 1 to 3) a cheap model writes a sentence summary shown in the UI, with a changeable prompt and visible-lines setting. The author's stance is to "engineer and measure" rather than look away as tool calls get denser.
- **Give subagents their own model tier, system prompt, tools, and hard time and spend caps.** Defaults were 25 cents and 10 minutes with up to four agents; the demo launched three async subagents (server, client, skill) with a lightweight model, 1 minute and 15 cents each, and every run is traced with prompt in, synthesis and output. The answer did not need to be perfect, so he downscaled the models.
- **Install a template with one meta-skill, then specialise it with a written plan.** Step one: one skill and one command copy the template into the target repo; step two: pass a plan (150 lines here) to the configure skill, run by an in-loop agent, which turned the template into a product analytics agent in the video's 16 minutes. Plan contents were not shown in detail.
- **Let the agent retune its own settings.** One prompt reset subagent defaults, tool-summary frequency, cron pulse, a new theme and the navbar. ⚠️ Shown as a demo with no failure cases.
