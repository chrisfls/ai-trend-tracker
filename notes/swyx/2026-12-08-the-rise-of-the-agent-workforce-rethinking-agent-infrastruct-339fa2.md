---
title: "The Rise of the Agent Workforce: Rethinking Agent Infrastructure — Ankit Mathur, Databricks"
url: https://www.youtube.com/watch?v=1KedACPCONk
source: swyx
kind: video
published: 2026-12-08
words: 3433
tags: [parallelism, sandbox, memory, testing]
signal: 3
read: full
---

A Databricks infrastructure talk arguing that parallel agent teams need branchable everything (database, memory, file system, sandbox) so each exploration starts from a faithful copy of the working state.

## Ideas

- **Branch the whole working state per hypothesis (conversation, database, file system, sandbox) so agents can try risky fixes in parallel.** Using copy-on-write Postgres (Neon) with a local-versus-remote cache synced for files; their broken-data-pipeline agent explores about 10 fixes in parallel and reports back. Source: [The Rise of the Agent Workforce](https://www.youtube.com/watch?v=1KedACPCONk).
- **Start branched agents with the original agent's files and notes.** They found branched agents without the same files were less effective. Source: [The Rise of the Agent Workforce](https://www.youtube.com/watch?v=1KedACPCONk).
- **Consolidate shared agent memory offline and let branches propose memories that merge back.** A nightly "dreaming" job resolves conflicts and stale notes from conversations and ad hoc notes; without branchable memory, quality dropped as parallelism rose. Source: [The Rise of the Agent Workforce](https://www.youtube.com/watch?v=1KedACPCONk).
- ⚠️ **Verify agent output against a simulated copy of production, mostly after merge, instead of writing many unit tests.** Reasoning: with agents merging many PRs a minute, a branch is stale as soon as it starts. No result reported. Source: [The Rise of the Agent Workforce](https://www.youtube.com/watch?v=1KedACPCONk).
- ⚠️ **Investigate security incidents with branched agents exploring 10-20 theories in parallel.** Argued as time-critical; shown only as a design. Source: [The Rise of the Agent Workforce](https://www.youtube.com/watch?v=1KedACPCONk).
