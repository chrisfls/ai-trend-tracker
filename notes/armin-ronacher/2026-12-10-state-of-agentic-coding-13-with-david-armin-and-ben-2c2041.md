---
title: "State of Agentic Coding #13 with David, Armin, and Ben"
url: https://www.youtube.com/watch?v=f2myfCwnxg4
source: armin-ronacher
kind: video
published: 2026-12-10
words: 24795
tags: [harness, security, cost, workflow, sandbox, hype]
signal: 4
read: full
---

A monthly podcast in which David Cramer (Sentry), Armin Ronacher and Ben Vinegar mostly argue that much agent output is entertainment, and that attention and cost limit how many projects anyone can actually run. The concrete engineering comes from David's account of "Junior", Sentry's Slack and web coding agent: just-in-time steering, a second agent pass on destructive tools, per-PR cost tracking and a fully ephemeral sandbox. The rest is news and bubble talk (Cursor becoming Grok, subscription subsidies, math proofs).

## Ideas

- **Steer the agent with instructions bundled into each event payload.** Junior funnels GitHub webhooks into the session as user messages. Each carries the payload plus what to do with it ("you are responsible for verifying and addressing"), which is how it keeps CI green. David calls this "just-in-time steering", keeps precision by putting it in the payload rather than the system prompt, and says it works across the harness. His claim that it works a year ago too is unmeasured. ([armin-ronacher](https://www.youtube.com/watch?v=f2myfCwnxg4))
- **Run a second agent pass on every tool that does a destructive mutation.** This is how Junior guards against leaking data; David says the same technique worked a year ago. His setup also has no customization, full sandbox, fully ephemeral with no persistent disk and no VMs, and service accounts to every core service, so the agent opens PRs as itself with no per-task OAuth. ([armin-ronacher](https://www.youtube.com/watch?v=f2myfCwnxg4))
- **Track cost per PR and roll it up.** Sentry attributes the cost of every PR Junior creates. Single PRs look fine ($20 here, $50 there), but a feature that needed 20 follow-up PRs can total $5,000, which only shows up in the rollup. David's own spend is about $2,500 a week of cash tokens, plus subscriptions. ([armin-ronacher](https://www.youtube.com/watch?v=f2myfCwnxg4))
- **Delete a sub-agent coordinator if the results get worse.** David built a lead-coordinator system that farmed every task to sub-agents, found the results worse and the token cost "absurd", and deleted it. He cites that as the kind of self-criticism most people skip because they don't measure end to end. ([armin-ronacher](https://www.youtube.com/watch?v=f2myfCwnxg4))
- ⚠️ **Hold an internal harness to a "would anything change without it" test.** David's rule is that the internal harness must ship more software for the rest of the company than itself, with a measurable positive effect. He has no numbers, but cites builders who make the "wood shop" and never build anything. ([armin-ronacher](https://www.youtube.com/watch?v=f2myfCwnxg4))
- **Cap the number of projects to the attention you have.** Armin's data from his AI Engineer talk: about 150 projects started in a year, but only 10-15 that he could keep committing to at any time. A friend turned off a fully automated issue-to-PR factory after three days because the tokens weren't worth it for a project he no longer cared about. ([armin-ronacher](https://www.youtube.com/watch?v=f2myfCwnxg4))
- ⚠️ **Aim agents at migrations and rewrites that have reference tests.** Armin and David call these the most reliable use because the output is easily verifiable. They also note many weekend rewrites in Rust have zero users, and the maintenance cost afterwards is the real cost. ([armin-ronacher](https://www.youtube.com/watch?v=f2myfCwnxg4))
- **Post an automatic weekly changelog of the internal harness.** Every Monday a prompt-driven job posts what changed in Sentry's internal harness to the engineering team. David says it is concise and useful, though building the system around it cost a lot. ([armin-ronacher](https://www.youtube.com/watch?v=f2myfCwnxg4))
