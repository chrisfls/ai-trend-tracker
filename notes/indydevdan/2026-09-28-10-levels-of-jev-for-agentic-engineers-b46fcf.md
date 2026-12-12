---
title: "10 Levels of Jev For Agentic Engineers"
url: https://www.youtube.com/watch?v=_U-O5lYhJ7Q
source: indydevdan
kind: video
published: 2026-09-28
words: 8133
tags: [tools, harness, security, cost, context]
signal: 4
read: full
---

Ten escalating uses of a small, cheap classifier model ("Jev", called with a JSON payload of state, questions and allowed answers) next to a coding agent: yes/no checks, scoring, confidence gating, routing, harness guardrails, compaction decisions and reading files without loading them. The product is vendor-specific; the placement patterns carry over to any cheap fast model.

## Ideas

- **Gate bash and write tool calls with a cheap classifier in the pre-tool hook.** Ask whether the command is irreversible or destructive and block on the answer, instead of a command denylist. In a Pi harness it blocked `rm -rf` on node_modules, a force push to main and a write to `.env`; the author's argument is that it generalises to commands nobody listed, such as `find -delete`.
- **Gate on classifier confidence, and send low confidence to a human.** Every answer returns a probability; the author uses it to decide when a decision needs a gate or review instead of trusting the label (prompt-injection checks ranged from 99% to 64%).
- **Add an "ask the cheap model about a file" tool so the agent never reads the file.** The agent passes a path and a yes/no, choice or score question; the tool reads the file in harness code. In one run the agent answered credential and layer-classification questions at 2K tokens without reading the files. Extend to many files or a recursive glob in parallel as a prefilter, then give the survivors to the big model.
- **Route requests to an agent, model or workflow with one cheap decision up front.** A choice question picks browser, fast or desktop agent from the prompt, with probabilities.
- **Score with weights kept in code.** The classifier returns per-criterion scores (ticket severity, code review risk) and your code applies the weights, so tuning is a number change, not a prompt change.
- **Let a small model decide when to compact.** It sees the current task, the previous work and the token count and answers whether this is a good boundary; used with the self-compacting harness with notice, recommend and request levels.
- **Let the agent use the classifier to classify failing tests and check its own fix.** Prompted to use it as much as useful, the agent classified a failure, asked whether the fix was a simple rounding fix, then scored risk. ⚠️ Cost claims (about $20 per million calls versus about $11,000 for a frontier model) are the vendor's pricing as quoted; accuracy was only spot-checked.
