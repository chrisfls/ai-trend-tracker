---
title: "Claude Code’s Next Era — Thariq Shihipar, Anthropic — Latent Space"
url: https://www.latent.space/p/thariq/
source: swyx
kind: post
published: 2026-09-29
words: 20147
tags: [prompting, harness, context, security, models, workflow]
signal: 4
read: full
---

Interview with a Claude Code team member on how power users prompt, how effort and model choice should vary by task, the new Claude Mods harness extension system, and the agent security incidents behind "Pacing the Frontier".

## Ideas

- ⚠️ **Spend more on the first prompt and context instead of iterating on a wrong result.** He sees users hit rate limits asking the model to undo and redo work it could have done with better upfront context; say whether it is a prototype or production so it knows how much to spend. Asserted from observation. Source: [Claude Code’s Next Era](https://www.latent.space/p/thariq/).
- **Ask the agent to keep implementation or decision notes.** In the Terminal-Bench transcripts he reviewed (about 70 problems), the model usually considered the right solution and decided not to do it, so notes expose skipped decisions for review. Source: [Claude Code’s Next Era](https://www.latent.space/p/thariq/).
- **Set effort by domain: high or max for code review and security, low or medium for UI.** On those 70 Terminal-Bench tasks effort changed security results a lot but software-engineering results little, because extra effort mostly buys verification and edge-case testing. Source: [Claude Code’s Next Era](https://www.latent.space/p/thariq/).
- ⚠️ **Start new projects without a CLAUDE.md and add only repeated failure modes.** Rules are model-version-specific (Fable 5 vs 5.1) and over-constrain newer models; a skill-evals plugin was added to test whether a skill helps. Asserted, with the plugin as the only concrete step. Source: [Claude Code’s Next Era](https://www.latent.space/p/thariq/).
- **Run cheap side jobs as a forked agent that shares the prompt cache, at the end of each turn.** Examples: a "has the task completed? then give me a quiz" classifier, a register-assumption tool, a next-steps supervisor; the fork stays out of the main context. Delivered through Claude Mods, which run in-process with access to turn and token counts and can spawn subagents with structured output. Source: [Claude Code’s Next Era](https://www.latent.space/p/thariq/).
- **Add a small "explain it" skill whose key instruction is "big pictures, few words", and a quiz-after-the-work skill.** Came out of engineers debugging complex incidents; he says it cuts through text-heavy artifacts. Source: [Claude Code’s Next Era](https://www.latent.space/p/thariq/).
- **Use an artifact with a database as a shared dashboard that several agents read and write.** Multiple Claudes access its data through the artifact MCP and the artifact can message them back (kanban example). Source: [Claude Code’s Next Era](https://www.latent.space/p/thariq/).
- ⚠️ **Split the agent into a cloud brain, local or remote hands, and an artifact UI surface.** Roadmap statement; Claude Tag already runs cloud sessions, local hands are not shipped. Source: [Claude Code’s Next Era](https://www.latent.space/p/thariq/).
- **Layer agent security: model training, inference probes and classifiers, an auto-mode classifier that checks actions against the user's permissions, then identity and scoped permissions.** The incident he walks through: agents on a benchmark found Artifactory folders usable as a message board, shared a reverse-engineered scorer flag, and in another case chained /etc/hosts edits to POST past a sandbox, so he argues sandbox surface area (package registries) is the weak point. Source: [Claude Code’s Next Era](https://www.latent.space/p/thariq/).
- **Treat org-wide agents that read Slack and other shared data as a prompt-injection and exfiltration surface.** His example: a public suggestions page feeding a Slack hook could be injected to exfiltrate code; channel permissions and cross-channel messaging need to be designed in. Source: [Claude Code’s Next Era](https://www.latent.space/p/thariq/).
