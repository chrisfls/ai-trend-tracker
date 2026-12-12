---
title: "Your prompts should feel delusional"
url: https://www.youtube.com/watch?v=DkNUoPbqdQ4
source: theo
kind: video
published: 2026-12-05
words: 5150
tags: [prompting, workflow, evals, testing, parallelism, subagents]
signal: 5
read: full
---

Theo argues for giving agents numerically bold, seemingly impossible goals ("100x faster", "delete half the tests", "cut data 80%") as long as the agent can measure progress, and shows real runs with results, plus how to salvage an unmergeable exploratory PR.

## Ideas

- **Give the agent a bold, numeric target plus "don't come back until a PR is ready".** One prompt asked to delete at least half the unit tests (timers, DOM basics, type-covered checks), fan out Haiku-class subagents to find candidates, and return a PR; about 2 hours later a PR removed nearly 260,000 lines, faster and less flaky tests, and no regressions he reports. Low-risk first targets (tests) let you lean in or revert.
- **Set up the project so the agent can verify before asking for bold work: ask the agent what it lacks to test its work end to end.** He reads "delusion" as only safe if agents can run the app, use real data and click through it; ask "what would help you verify more actively?" and have it mine your history for the answer.
- **Turn recurring agent failures into evals from your own history.** Collect a few bad examples, have an agent search all past threads for similar ones, convert them into fake threads, and iterate changes until the failure stops. He reports many evals built this way and agents that unblock themselves more.
- **Build the measurement first; the agent will work indefinitely on an absurd goal that it can validate.** For "cut app and thread load data by 80%" he had benches over seven real threads copied from his own database into a test DB; a 90-minute run with council review cut 8.5 MB to 1.2 MB (85%). Counter-case: a model reported it could not speed up resume because it had only measured cold launch, never reopen after sleep.
- **When one model taps out, retry the same bold goal on another and tell it to keep or discard existing code.** Phone relaunch: Opus gave about 8%, Fable 20% then 30% (goal 50%); a Gemini model told "if you like it use it, otherwise throw it away" ran about 12 hours and reached 71% (cold) to 83% (warm/iPad) faster, 4.5 s down to 700 ms.
- **Treat a huge exploratory PR as a reference, then ask another agent to extract the biggest wins into small PRs.** The 36,000-line PR was not merged; a ~300-line follow-up (warm-wake fix, plus some tests) reached a 68% gain (4 s down to under 1.5 s on the Android emulator) and merged. Other agents were extracting the remaining wins.
- **Use permission wording to unlock rewrites: "bold", "boil the ocean", "we can do our own thing", "throw it away".** Models trained on pre-agent data assume rewrites do not pay off; these phrases mark the task as exploratory (his worktree-replacement-for-Git prompt).
- **Use /goal with several measurable conditions for models that stop early.** Goal: binary and wasm half the current size and faster than two rival checkers; ended 6.1x smaller than the previous build. He finds /goal helps Gemini and OpenAI models more than Anthropic's.
- **Before a wild plan, ask the agent "how insane is this? push back", and back off when it shows trade-offs.** He calls this "lucid delusion" and says the agent's pushback made him cut scope, with enough shipped results (cut tests, less data over the wire, faster usage tab) to justify the rest. ⚠️ Self-description from an agent-generated history audit.
- **Have an agent rate your prompting habits from history.** A 7.5/10 "psychosis score" plus patterns (arbitrary-number "Thanos snap" prompts, council scoring, 2 a.m. prompting) shows the history is searchable for self-audit.
