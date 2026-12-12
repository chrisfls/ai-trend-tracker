---
title: "Pi Durable PROACTIVE Agents: Jev Triggers My ON-CALL Pi Agent"
url: https://www.youtube.com/watch?v=DNDYYHsypZg
source: indydevdan
kind: video
published: 2026-10-12
words: 7886
tags: [harness, workflow, sandbox, parallelism, tools]
signal: 3
read: full
---

Demo of Pi Durable, an experimental layer that detaches Pi agents from the terminal so they persist through crashes and can be reached from several clients. The centrepiece is a proactive on-call agent triggered by a cheap classifier watching a log stream.

## Ideas

- **Trigger an incident agent from events rather than a prompt.** A cheap classifier labels every event in a live log stream; on an incident it starts an agent with the error payload and location, which follows a standard operating procedure (detect, investigate, find root cause, fix) and stops at a review step. In the demo it fixed a bad null check, and the human approved the deploy. Classifying about 6,000 events cost about 16 cents. The data was a mock stream.
- **Keep agents detached from the UI and reachable by several clients.** The agent lives on a device or cloud sandbox (device, workspace, agent hierarchy); a TUI, a browser app and curl can attach to the same sessions, which survive a refresh, killed process or restart and resume from the last checkpoint.
- **Make human review a pause, not a seat in the loop.** Tasks are resumable phased jobs, and a sub-agent can ask for approval mid-task; irreversible calls like deploy are non-replayable and run once. The author calls this "human near the loop".
- **Share one JSON application state across all sessions on a device.** Agents get read-state and update-state tools, so one session can pick up what another recorded.
- **Treat every harness step as a task so tools and extensions can change mid-session.** He switched an agent to a read-only tool set live (the model noticed and corrected its tool list) and toggled a safety extension on and off. Background compaction forks the session and compacts once a mark is crossed.
- **Track "how many agents are doing useful work for you right now, without you" as the KPI.** ⚠️ Asserted; no measurement.
