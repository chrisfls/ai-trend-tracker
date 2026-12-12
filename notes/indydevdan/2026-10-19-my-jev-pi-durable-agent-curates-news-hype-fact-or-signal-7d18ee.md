---
title: "My Jev Pi Durable Agent CURATES News: HYPE, FACT, or SIGNAL"
url: https://www.youtube.com/watch?v=OLqP8jxJ0Wc
source: indydevdan
kind: video
published: 2026-10-19
words: 5250
tags: [workflow, harness, cost, tools, memory]
signal: 3
read: full
---

A walkthrough of a cron-driven durable news agent: a cheap classifier filters, dedupes, fact-checks and ranks items before a small model decides what to show, and a thumbs-up/down plus chat loop tunes the preferences. The point is the proactive-agent architecture, not the news.

## Ideas

- **Put a cheap classifier at every stage of a scheduled agent pipeline.** The tick runs every minute: gather, gate for relevance, dedupe (is this the same story, after a hash check), verify claims across sources, rank, then the long-lived agent picks up to seven cards. Each classifier call is under half a second, and the author says cost stayed nearly flat over more than a day of continuous runs.
- **Build a proactive agent as a durable agent plus a trigger in a sandbox.** Cron calls an API in front of SQLite-backed Pi Durable sessions, and the browser UI, TUI, CLI and cron all use one SDK as thin clients. The same app also ran in a cloud sandbox with a separate feed.
- **Keep taste in an editable preferences file the agent can change from chat.** Voting on cards and telling the agent "increase the weight of Gemini, add the keyword if missing" edited the file (keyword weight 1.2 to 1.3) and applied to later runs. The same chat lets the agent ask the user questions.
- **Give a product agent purpose-built tools and no file or code tools.** The news agent has only tools for candidate lists, item reading, web search, URL scanning, classification, presenting and preference requests.
- **Score each item for hype, fact and signal separately.** A new model announcement scored mostly signal with 66 of 100 hype; ⚠️ the split is the author's heuristic, not validated.
