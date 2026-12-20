---
title: "So which model should I use for what?"
url: https://blog.fsck.com/2026/12/09/model-capabilities/
source: jesse-vincent
kind: post
published: 2026-12-09
words: 806
tags: [models, subagents, harness, prompting, cost]
signal: 3
read: full
---

Models are poor at picking which other model to give a subagent, because they only know the models that existed when they were trained. Vincent had Gemini Carbon compile a model-to-task capability catalogue from public evals, published as a markdown file that agents can read.

## Ideas

- **Give the agent a capabilities file to read when it picks a model for a subagent, in place of its own sense of which model is good at what.** Vincent says models don't know about models trained at the same time or after them. He built `capabilities.md` (primeradiant.com/model-capabilities) in one overnight chat with Gemini Carbon, then spot-checked it and asked for more filters. ⚠️ He reports no measured result from using it.
- **Tell the agent the current model lineup in the system prompt, with a link to details.** Claude Code agents kept building software against old Claude versions. Vincent says Anthropic fixed it by listing the four current Claude models in the system prompt with a link. The same fix applies to any harness that hands out models.
- **Put model hints for the task inline in the prompt while no routing file exists.** Vincent says he often tells agents which model to use for a given task. He chose this over running example tasks through every model, which is slow, costly and has to be redone whenever the model set changes.
