---
title: "You're using AI agents wrong"
url: https://www.youtube.com/watch?v=q1D90-uGvBg
source: theo
kind: pinnacle video
published: 2026-09-08
words: 10590
tags: [workflow, parallelism, review, sandbox, skills, prompting]
signal: 5
read: full
---

A live walkthrough of how the author lands about 50 PRs a week part-time: fire many remote threads, spend tokens to cut his own friction, and de-risk the merge button with preview builds, babysitting skills and a fast nightly channel.

## Ideas

- **Run agent threads on a remote always-on box, never on the laptop in use, with one worktree per thread.** He picks a Linux machine from the thread composer; reports 40-plus agents at under 5% CPU on Linux, and treats Macs as one or two tasks at a time. Sources: https://www.youtube.com/watch?v=q1D90-uGvBg
- **Start a thread and ignore it until it reports done; treat the thread list as an inbox with settle and snooze, auto-settling when the linked PR merges.** He keeps about seven threads open, links an existing PR to a thread by right-click so merge closes it, and snoozes what he cannot act on. Sources: https://www.youtube.com/watch?v=q1D90-uGvBg
- **Spend tokens to cut your own friction: ask for an audit before you do the work, and ask "explain like I'm five" when a plan is hard to parse.** Examples: audit a contributor PR for risks and compare to similar open-source implementations before setting up a test environment; ask a cheap model to triage all open PRs into merge, close, or needs-work. The audit found real issues (a 60s polling interval versus a community floor near 180s, fabricated limit windows). Sources: https://www.youtube.com/watch?v=q1D90-uGvBg
- **Write prompts with the goal, the priorities, what you do not know, permission to push back, and permission to stop early with a confident path.** He marks one sentence as the non-negotiable line, says "in my opinion" on the rest so the model can disagree, and asks for a plan not code. Sources: https://www.youtube.com/watch?v=q1D90-uGvBg
- **Use a babysit skill that loops: watch the PR, evaluate each automated review comment against the source, fix real ones, push, and stop only when review bots have nothing left.** Skill is about one and a half paragraphs; one run handled 12 comments, then 4, then 1 before the PR was approved. Sources: https://www.youtube.com/watch?v=q1D90-uGvBg
- **Give agents a skill for posting on your behalf that marks the comment as written by an agent, and have them draft first for your approval.** The comment-drafting skill labels the author; he approves the draft, then tells the agent to post. Sources: https://www.youtube.com/watch?v=q1D90-uGvBg
- **Make "try it before merge" cheap: an agent command that starts the dev server on the remote box and returns a Tailscale URL with a pairing code; a PR label that builds a desktop preview; installable mobile preview builds.** He reworked bundling because dev server load took 20 to 30 minutes on hotel wifi, and made preview downloads work without GitHub sign-in. Reports throughput more than doubled once verification was easy. Sources: https://www.youtube.com/watch?v=q1D90-uGvBg
- **Ask the agent to audit its assumptions against its own history on the machine (previous sessions) when it asserts something uncertain.** He says it prevented many bugs; here it was unavailable, so he supplied the facts himself. Sources: https://www.youtube.com/watch?v=q1D90-uGvBg
- **Keep a fast safety net instead of only guardrails: nightly builds every 3 hours to a few thousand opt-in users, so regressions surface before stable.** Claims stable releases almost never regress; pairs with the rule that nothing should reach him until agents have high confidence. Sources: https://www.youtube.com/watch?v=q1D90-uGvBg
- ⚠️ **Use a different model for different jobs: a cheap fast model for PR triage fanned out to subagents, a stronger one for exploration.** He rejected one model's triage as wrong and archived it; the claim that models differ is shown only by two samples. Sources: https://www.youtube.com/watch?v=q1D90-uGvBg
