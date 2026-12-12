---
title: "Agent Design Is Still Hard"
url: https://lucumr.pocoo.org/2025/11/21/agents-are-hard/
source: armin-ronacher
kind: pinnacle post
published: 2025-11-21
words: 2683
tags: [harness, context, subagents, models, evals, cost, tools]
signal: 5
read: full
---

Lessons from building a production agent: skip high-level SDK abstractions, manage cache points explicitly, reinforce inside the loop, isolate failures, use a shared virtual file system, and expect evals to remain the hardest part.

## Ideas

- **Drive the agent loop with the provider's own SDK instead of a unifying abstraction like the Vercel AI SDK.** His team adopted only its provider layer and would not again: provider-side tools such as Anthropic web search routinely corrupted message history, and cache control and error messages were clearer with the native SDK.
- **Manage cache points yourself.** Layout: one cache point after the system prompt, two at the start of the conversation with the last moving up with the tail; keep system prompt and tools static and send dynamic info (current time) in a later message. He now prefers explicit caching for predictable cost and for splitting a conversation into two branches.
- **Use reinforcement after every tool call: remind the agent of the objective and task status, hint how a failed call might succeed, report background state changes, and tell it to back off steps when recovery runs on broken data.** Claude Code's todo tool is an echo tool that works as self-reinforcement.
- **Isolate failures: run iterating work in a subagent and report only success plus a short note of what did not work.** Context editing could do this in-loop, but he has had little success and it invalidates the cache.
- **Give tools a shared virtual file system so there are no dead ends (an image tool's output must be readable by the code tool).** `ExecuteCode` and `RunInference` both take paths on the same file system.
- **If the agent communicates through an output tool, track whether it was called and inject a reminder if the loop ends without it.** Having a cheap second model rewrite tone made output worse and slower.
- **Choose models by tool-calling quality, not token price.** Haiku and Sonnet are best tool callers in his experience, GPT less successful for the main loop, Gemini 2.5 for PDFs and images; cheaper models are not necessarily cheaper in a loop.
- **Evals for agents need observability data or instrumented real runs; he reports no satisfying solution yet.** Plus: give interactive systems tmux skills, and a CLI-in-bash approach in place of MCP (links Mario's post).

Sources: https://lucumr.pocoo.org/2025/11/21/agents-are-hard/
