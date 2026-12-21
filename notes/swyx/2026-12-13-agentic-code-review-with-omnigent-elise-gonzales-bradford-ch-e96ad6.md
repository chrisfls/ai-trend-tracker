---
title: "Agentic Code Review with Omnigent — Elise Gonzales & Bradford Chang, Databricks"
url: https://www.youtube.com/watch?v=TqWEJhxcWzk
source: swyx
kind: video
published: 2026-12-13
words: 9733
tags: [review, workflow, sandbox, security, models, parallelism]
signal: 4
read: full
---

A Databricks workshop on running PR review in CI with several harnesses on one diff, a one-line YAML change to switch focus, model or harness, and a human-triggered repair step bounded by tool policies. Omnigent, their open-source meta-harness, wraps Claude Code and Codex behind one config.

## Ideas

- **Run two different harnesses on every PR and merge their findings into one review.** In the workshop demo Claude Code (Sonnet) and Codex each reviewed the same CSV-export PR and a consolidating agent merged the results. Both flagged that the export leaked every user's notes; only Claude Code caught that the new test could not catch it. Omnigent sees about 4,400 PRs a month, which is why they review this way. ([source](https://www.youtube.com/watch?v=TqWEJhxcWzk))
- **Keep the review focus, model and harness in a YAML file, not in code.** A `focus:` line in review.yaml set "correctness and privacy with file/line evidence"; swapping it for "production readiness, backward compatibility, failure handling, missing tests, skip style-only feedback, suggest a test per finding" removed the style nits on the rerun. Switching Sonnet to Opus was a one-word edit in providers-models.yaml, followed by closing and reopening the PR to re-trigger. ([source](https://www.youtube.com/watch?v=TqWEJhxcWzk))
- **Trigger repairs from a PR comment, and make the agent add a regression test.** A comment on the PR starts a repair agent in GitHub Actions (it reacts with an eyes emoji). Its fix swapped string formatting for a parameterised `WHERE owner = ?` query and added a regression test. It is manual because the runner has no sandbox and any contributor can invoke it. ([source](https://www.youtube.com/watch?v=TqWEJhxcWzk))
- **Enforce a tool policy in a hook that applies across harnesses, and treat it as a guardrail rather than a sandbox.** The repair agent has a "no repo-wide search" policy. When a repair prompt asked it to search for other callers, the hook blocked the call and the agent finished from the diff without erroring. They say to pair policies with OS-level or throwaway-machine sandboxes for defence in depth; Databricks wanted one check for secrets pasted into any harness. ([source](https://www.youtube.com/watch?v=TqWEJhxcWzk))
- **Auto-reproduce every new issue, then hand the repro to a fixing agent.** Omnigent's own repo spins up an agent per issue that reproduces it, then passes the reproduction to a resolve agent that proposes a PR; they say reproduction alone cut time to fix. ⚠️ No numbers given. ([source](https://www.youtube.com/watch?v=TqWEJhxcWzk))
