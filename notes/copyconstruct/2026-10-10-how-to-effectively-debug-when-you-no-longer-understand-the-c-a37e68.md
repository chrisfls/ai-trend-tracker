---
title: "How to effectively debug when you no longer understand the code"
url: https://copyconstruct.medium.com/how-to-effectively-debug-when-you-no-longer-understand-the-code-bd3dcb2c5f7b?source=rss-87c8c84f24b1------2
source: copyconstruct
kind: post
published: 2026-10-10
words: 15961
tags: [evals, testing, workflow, subagents, review, context]
signal: 5
read: full
---

Long practitioner essay on debugging code you no longer understand with agents: gather facts first, use a control to find strong signals, and test hypotheses against every fact, illustrated by three production bugs.

## Ideas

- **Start debugging from evidence, not from reading the code: collect facts (logs, profiles, telemetry, DNS, packet captures, kernel data) first and let the agent read code only to explain them.** In the latency and memory-leak bugs the agent's first wrong answer came from reading code ("code tells you what can happen, not what did happen"); a wrong cert-reloading diagnosis for a 9,000-line feature would have shipped. Source: [How to effectively debug when you no longer understand the code](https://copyconstruct.medium.com/how-to-effectively-debug-when-you-no-longer-understand-the-code-bd3dcb2c5f7b?source=rss-87c8c84f24b1------2)
- **Give the agent a control (same code, flag off, or a different but loud failure) and keep only data points that differ from it; treat anything in both as noise.** The control (flag disabled) exposed DNS lookups returning about 400 addresses versus 5, which pinned the bug to a one-line client choice (sharded versus non-sharded client); "the hang" used users' loud auth failures as a "sad path" control. Source: [How to effectively debug when you no longer understand the code](https://copyconstruct.medium.com/how-to-effectively-debug-when-you-no-longer-understand-the-code-bd3dcb2c5f7b?source=rss-87c8c84f24b1------2)
- **Have the agent build a hypotheses-by-facts matrix, prefer signals that only one hypothesis satisfies, and when no row is all-pass split coarse hypotheses, merge fine ones or combine complementary ones before inventing new ones.** The P99 signal fit all 7 hypotheses, the DNS signal fit 1; the memory leak needed two combined causes (a process-wide cache re-entering a single-use state machine). If every signal is weak, descend one data layer (the hang took four layers down to kernel IPC tables) rather than generating more hypotheses. Source: [How to effectively debug when you no longer understand the code](https://copyconstruct.medium.com/how-to-effectively-debug-when-you-no-longer-understand-the-code-bd3dcb2c5f7b?source=rss-87c8c84f24b1------2)
- **Use adversarial subagent reviews to eliminate, not confirm, and require citations to facts.** A same-model reviewer with the same context counts one opinion twice and cannot know about missing facts (the cert theory survived until the trace was gathered); about a third of challenged claims in "the hang" lacked citations and were culled. Source: [How to effectively debug when you no longer understand the code](https://copyconstruct.medium.com/how-to-effectively-debug-when-you-no-longer-understand-the-code-bd3dcb2c5f7b?source=rss-87c8c84f24b1------2)
- **Treat an agent's repro as a hypothesis: check that it produces the same top signal as the real reports before accepting it.** A coworker's clock-skew repro matched symptoms but not the packet sequence or the unanswered kernel reply right of real hangs. Source: [How to effectively debug when you no longer understand the code](https://copyconstruct.medium.com/how-to-effectively-debug-when-you-no-longer-understand-the-code-bd3dcb2c5f7b?source=rss-87c8c84f24b1------2)
- **Log the facts agents need by default and give them read-only, time-limited, auditable production access; do not rely on aggregated dashboards or "full stack in a box".** Aggregation (P99) destroys signal for agents; the strongest signal (DNS lookup count) would have been at layer 1 had the app logged it; pre-deploy gates could compare such signals. The author counts human interventions per bug as the measure of an agent-native factory. ⚠️ Prescriptive, no tested implementation. Source: [How to effectively debug when you no longer understand the code](https://copyconstruct.medium.com/how-to-effectively-debug-when-you-no-longer-understand-the-code-bd3dcb2c5f7b?source=rss-87c8c84f24b1------2)
