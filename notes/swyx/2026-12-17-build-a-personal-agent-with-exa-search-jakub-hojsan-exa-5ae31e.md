---
title: "Build a Personal Agent with Exa Search — Jakub Hojsan, Exa"
url: https://www.youtube.com/watch?v=ENfIOhcxbWg
source: swyx
kind: video
published: 2026-12-17
words: 6814
tags: [tools, context, memory, mcp-vs-cli, workflow]
signal: 2
read: full
---

A vendor workshop assembling a personal agent from OpenRouter inference, Exa search, a Kernel browser, Mem0 memory and a messaging API, driven by prompts pasted into a coding harness. Setup was mostly API-key onboarding, and the messaging step hit a waitlist, so many attendees fell back to terminal or Telegram.

## Ideas

- **Return query-conditioned extractive highlights instead of full pages.** Setting `contents.highlights: true` makes Exa return snippets pulled from each page (no LLM summary) and chosen by the query, so one long manual yields the spark-plug passage. The aim is more conversation before compaction, so the agent should put detail into the query. ⚠️ No measurements given. ([source](https://www.youtube.com/watch?v=ENfIOhcxbWg))
- **Split the stack into model, search, browser and memory, and load memory at the start of each turn.** Static pages go through a search/contents API and JS-heavy pages through a browser service. Memory can be a tool, or be fetched and passed in at the start of every turn. ⚠️ Described, not compared. ([source](https://www.youtube.com/watch?v=ENfIOhcxbWg))
- **Run the setup as pasted prompts with a solution file as fallback.** Each slide's prompt makes the agent create keys and edit the env file; the repo holds a finished solution the agent can read for anyone who gets stuck. ([source](https://www.youtube.com/watch?v=ENfIOhcxbWg))
- **Gate proactive alerts on a relevance check against memory.** For email and calendar events, run inference on whether it matters to this user and message at most once or twice a day unless urgent (his description of Instinct). ⚠️ Sketch only, not built in the session. ([source](https://www.youtube.com/watch?v=ENfIOhcxbWg))
