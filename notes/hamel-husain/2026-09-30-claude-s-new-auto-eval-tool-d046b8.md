---
title: "Claude's new auto eval tool"
url: https://hamel.dev/blog/posts/claude-auto-evals/
source: hamel-husain
kind: pinnacle post
published: 2026-09-30
words: 898
tags: [evals, tools, review, workflow]
signal: 4
read: full
---

A livestreamed trial of the `build_eval` and `hill-climb` commands in Anthropic's `claude-api` plugin on an apartment-leasing assistant's traces. The author finds good issue discovery but a workflow that asks for evals and approvals before the user has looked at data. The article's lessons apply to any auto-eval tool.

## Ideas

- **Look at the data before choosing which eval to write.** The tool suggested failures and asked the users to pick one at once, recommending call-transfer rules, before they had reviewed any conversations. The author wants error analysis to decide which failures deserve an eval, and says "if an eval tool doesn't put looking at data at the center of your workflow, it's not worth using". [post](https://hamel.dev/blog/posts/claude-auto-evals/)
- **Have the agent build an annotation web app, not markdown files and chat.** The tool wrote `inputs.md` and asked the users to skim long conversations in an editor and report wrong labels in chat. They asked Claude for a web app and used that, and the author believes most of the workflow belongs in an app. [post](https://hamel.dev/blog/posts/claude-auto-evals/)
- **Scope each evaluator to one failure, and separate code checks from LLM judges.** The generated call-transfer evaluator bundled four failures (one LLM judge and three code checks) under one `protocol_ok` score. The author prefers one error at a time. [post](https://hamel.dev/blog/posts/claude-auto-evals/)
- **Read the judge prompt or code yourself.** The tool's prose summary of its evaluator was hard to read, and the author says it "always pays to read the prompt", especially for an eval. It also showed aggregate label counts with "Would you have scored any case differently?" without evidence to judge by. [post](https://hamel.dev/blog/posts/claude-auto-evals/)
- **Credit: one-shot discovery was strong.** The plugin found human-handoff, formatting and voice-agent issues that other auto-eval approaches had missed, though iterative review with an agent is still better. The author held off adopting it, and the plugin author said they would update it. ⚠️ Based on one livestream with no counts. [post](https://hamel.dev/blog/posts/claude-auto-evals/)
