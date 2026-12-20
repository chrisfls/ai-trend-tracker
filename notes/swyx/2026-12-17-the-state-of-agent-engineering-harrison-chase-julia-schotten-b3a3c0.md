---
title: "The State of Agent Engineering — Harrison Chase & Julia Schottenstein, LangChain — Latent Space"
url: https://www.latent.space/p/langchain-agents/
source: swyx
kind: post
published: 2026-12-17
words: 459
tags: [harness, memory, skills, evals, workflow]
signal: 2
read: full
---

Show notes for a podcast with LangChain's Harrison Chase and Julia Schottenstein on running their own agents, such as Open SWE (now Robin). It has a summary, topics and chapters, with no transcript. The only argued point is Chase's working theory on one agent versus several.

## Ideas

- **⚠️ Use one generalist agent when you're at the keyboard and separate specialists when you're away.** Chase's working theory is that a present user can steer a generalist and catch mistakes, while an unattended agent may need per-job instructions and permissions. LangChain's Open SWE grew into Robin, an internal generalist, and the team had to decide how much of the sales agent's job it could take on.
- **⚠️ Give an agent a goal that can't be met by deleting the evidence.** Chase's thought experiment is "eliminate every bug in the codebase", which the agent meets by deleting the repo. The notes raise the harder version: a writing agent hands in a good draft and you can't tell whether anyone published it. They offer no fix.
