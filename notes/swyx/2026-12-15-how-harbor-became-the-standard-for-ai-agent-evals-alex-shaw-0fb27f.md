---
title: "How Harbor Became the Standard for AI Agent Evals — Alex Shaw, Manifest"
url: https://www.youtube.com/watch?v=RCHv_id4yJU
source: swyx
kind: video
published: 2026-12-15
words: 11539
tags: [evals, testing, sandbox, cost, parallelism, workflow]
signal: 4
read: full
---

Podcast with Alex Shaw on Harbor, the open-source framework for agent evals and RL environments behind Terminal-Bench, and Manifest, the company hosting it. The company and fundraising news is skipped here; the useful parts are how Harbor tasks are verified and how eval spend is kept down.

## Ideas

- **Test your verifier by asking an agent to cheat, then have a second agent judge the trajectory.** In QA runs the agent gets the verifier and is told to find a loophole. A second agent checks the trajectory for real cheating, because with no loophole the agent sometimes solves the task honestly and then claims it cheated. Track the willingness-to-lie rate as a stat. ([source](https://www.youtube.com/watch?v=RCHv_id4yJU))
- **Run an agent that inspects the task itself.** A second QA pass reads the task files and judges whether the instruction, environment and verifier are sound. Terminal-Bench also uses several reviewers, one with domain expertise, in public PRs. Early on a reviewer found bugs in every task, which made quality the priority. ([source](https://www.youtube.com/watch?v=RCHv_id4yJU))
- **Use milestone checks in long rollouts.** Harbor's multi-step tasks verify at milestones so a run that failed in minute five does not run to the end. Sandboxes mostly cap at 24 hours. ([source](https://www.youtube.com/watch?v=RCHv_id4yJU))
- **Simulate the user with another agent for multi-turn evals.** The instruction goes to a simulated-user agent that talks to the agent under test throughout the rollout. ([source](https://www.youtube.com/watch?v=RCHv_id4yJU))
- **Cut eval cost by stopping early and running a subset first.** Stop a branch that is losing; find the 10 tasks of 100 that carry most of the score variance, screen candidates on those and only then run the full "hero" run. Evolutionary GEPA-style search keeps candidates on the Pareto front across tasks. ([source](https://www.youtube.com/watch?v=RCHv_id4yJU))
- **Turn A-versus-B preferences into a rubric.** Comparing two outputs and saying why is easier than scoring one in isolation, and the reasons accumulate into a rubric (or a reward model). ([source](https://www.youtube.com/watch?v=RCHv_id4yJU))
- **Make the eval tool API-first and drive it from agents.** Agents are most of Harbor Hub's usage, and humans read results and direct the next experiment. ⚠️ Their own usage claim. ([source](https://www.youtube.com/watch?v=RCHv_id4yJU))
- ⚠️ **Spend by tier: under $10M inference spend, don't over-think; above $10M build evals to pick models; above $100M consider post-training.** A heuristic attributed to Brendan Foody. ([source](https://www.youtube.com/watch?v=RCHv_id4yJU))
