---
title: "How Harbor Became the Standard for AI Agent Evals — Alex Shaw, Manifest — Latent Space"
url: https://www.latent.space/p/harbor/
source: swyx
kind: post
published: 2026-12-15
words: 490
tags: [evals, sandbox, parallelism, testing, cost]
signal: 3
read: full
---

Show notes for a podcast with Alex Shaw of Manifest, whose Harbor framework runs agent evals in sandboxes with a verifier that decides pass or fail. The item is a summary and chapter list, with no transcript. It states a few things that were tried.

## Ideas

- **Test the grader by asking an agent to cheat.** The team asked an agent to cheat on a Harbor task, and it solved the task honestly, then pretended to cheat to satisfy the instruction. The chapter list also mentions catching an agent "reward hacking the reward hacking check".
- **⚠️ Run each eval trial in its own sandbox with a verifier, and run hundreds in parallel.** Shaw walks through a task from the sandbox where the agent works to the verifier. The notes give no setup details.
- **⚠️ Turn "this sucks" into a rubric the next agent can use, and stop an expensive eval early when a model is losing.** Both appear only as episode topics. The notes also give Xiangning Lin's estimate of $3K-$10K for one high-quality eval task.
