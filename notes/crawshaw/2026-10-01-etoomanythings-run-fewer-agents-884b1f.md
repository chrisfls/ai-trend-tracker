---
title: "ETOOMANYTHINGS? Run Fewer Agents"
url: https://blog.exe.dev/etoomanythings
source: crawshaw
kind: post
published: 2026-10-01
words: 1102
tags: [ux, parallelism, models, workflow, context]
signal: 4
read: full
---

Argues against running many agents to hide latency; instead keep concurrency low by improving human input and output with a fast chat model, screen and DOM recording, and HTML artifacts.

## Ideas

- **Put a fast, tool-less model with a short, human-focused context in charge of live conversation about a running task, and let the strong model resume with the richer feedback.** Worked "reasonably well" but chat was a narrow pipe. Source: [ETOOMANYTHINGS? Run Fewer Agents](https://blog.exe.dev/etoomanythings)
- **Take feedback as screen plus voice recording, with word-level timestamps correlated to a contact sheet of video frames.** The author finds this gives deeper, longer engagement than chat, especially for UI work. Source: [ETOOMANYTHINGS? Run Fewer Agents](https://blog.exe.dev/etoomanythings)
- **Have the agent answer as a standardized HTML artifact (decisions, open questions, examples, diffs) with a record button that logs DOM state: viewed element, scroll, pointer, selected text, clicks, timestamped with audio.** Cheaper and more precise than video; unshipped prototype. ⚠️ No numbers. Source: [ETOOMANYTHINGS? Run Fewer Agents](https://blog.exe.dev/etoomanythings)
- **Hide latency by sending prefixes of your feedback to the agent while still recording and streaming replies into the same artifact tab, so questions have answers when you finish reading.** Still experimental; author says one or two agents are not yet as productive as many. ⚠️ Source: [ETOOMANYTHINGS? Run Fewer Agents](https://blog.exe.dev/etoomanythings)
- **Do not treat task-management UIs (kanban, ticket boards) as the software factory; they hide agent latency behind concurrency, which strains humans.** ⚠️ Opinion from conference demos. Source: [ETOOMANYTHINGS? Run Fewer Agents](https://blog.exe.dev/etoomanythings)
