---
title: "Evals Skills for Coding Agents"
url: https://hamel.dev/blog/posts/evals-skills/
source: hamel-husain
kind: pinnacle post
published: 2026-03-02
words: 414
tags: [skills, evals, subagents, prompting]
signal: 3
read: full
---

Release of a set of eval skills for coding agents, built from the authors' work with 50+ companies. The set has a router skill and skills for auditing a pipeline, discovering errors in traces, writing and validating judges, and building review interfaces.

## Ideas

- **Ship a router skill as the entry point.** `evals-start` looks at the user's situation and routes to `eval-audit` (an existing pipeline) or `error-discovery` (traces not yet analyzed). Experts can skip it and pick a skill directly. [post](https://hamel.dev/blog/posts/evals-skills/)
- **Audit with one subagent per diagnostic area, then synthesize.** The suggested prompt tells the agent to run `evals-start`, and if it picks `eval-audit`, to investigate each diagnostic area in a separate parallel subagent and merge the findings into one report. The authors say the audit catches common problems but is not a complete solution. [post](https://hamel.dev/blog/posts/evals-skills/)
- **Split eval work into narrow skills.** The set has `generate-synthetic-data` (dimension-based tuples), `write-judge-prompt`, `validate-evaluator` (calibrate judges against human labels with data splits, TPR/TNR and bias correction), `evaluate-rag` and `build-review-interface`. The aim is to avoid generic off-the-shelf metrics and automation before looking at data. ⚠️ No results reported, and the authors say to tune the skills to your data and domain. [post](https://hamel.dev/blog/posts/evals-skills/)
