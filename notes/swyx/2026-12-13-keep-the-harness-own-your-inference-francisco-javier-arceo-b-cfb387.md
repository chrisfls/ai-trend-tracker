---
title: "Keep the Harness, Own Your Inference — Francisco Javier Arceo, Baseten"
url: https://www.youtube.com/watch?v=8qaJcrhTraA
source: swyx
kind: video
published: 2026-12-13
words: 7291
tags: [harness, context, tools, models, cost, memory]
signal: 3
read: full
---

The vLLM Agentic API maintainer shows Codex and Claude Code running against open models, with the agent loop's server half (state, tool execution, retrieval, compaction) handled by an open server. The talk is a walk through the Responses API surface and the infrastructure behind it, with demos on one DGX Spark rather than measured results.

## Ideas

- **Keep your coding harness and move the server half of the loop to an open server.** vLLM Agentic API translates the OpenAI Responses and Anthropic Messages contracts, runs server-side tools (web search, file search, shell), stores state in SQLite or Postgres, and fronts vLLM, SGLang or Dynamo. In the demo Codex, against a model on a DGX Spark, ran a failing test, found the L1 and L2 terms flipped in an Elastic Net penalty and fixed the code without editing the test. ([swyx](https://www.youtube.com/watch?v=8qaJcrhTraA))
- **Send only the new turn plus a response ID.** The server rehydrates the history, which cuts network payload and gives KV and prompt-cache hints. He says OpenAI does this over WebSockets and Anthropic recently added message threads; he cites both without showing figures. ([swyx](https://www.youtube.com/watch?v=8qaJcrhTraA))
- **Decide what must survive compaction.** His list: task constraints, unfinished work, retrieved source documents and execution calls, while compressing superfluous log output. In the demo the task and the Jira ticket survived, and the full pre-compaction history stays on the server for audit. ([swyx](https://www.youtube.com/watch?v=8qaJcrhTraA))
- **Use server-side file search in place of client-side RAG.** One call creates a vector store, uploads a file, and the server chunks, embeds and searches (hybrid, with re-rank options). He says his default settings were on par with OpenAI on NFCorpus, SciFact and ArguAna, but the numbers are only in a slide. ([swyx](https://www.youtube.com/watch?v=8qaJcrhTraA))
- **Disaggregate the agentic API server from GPU inference.** State rehydration and tool calls are CPU work, so run that server on CPU and route prefill and decode to separate GPU pods (via llm-d's router), looping back for tool calls. Shown with two pods on one machine. ([swyx](https://www.youtube.com/watch?v=8qaJcrhTraA))
- ⚠️ **Branch swarms from a shared prefix to reuse the cache.** His guess is that large agent fleets use containers, uploaded skills and a common starting checkpoint, with each branch given an isolated task. He says this is speculation about what the frontier labs do. ([swyx](https://www.youtube.com/watch?v=8qaJcrhTraA))
