---
title: "Build Your Own Agent Harness with eve and Vercel — Owen Kephart, Vercel"
url: https://www.youtube.com/watch?v=8ySD9XA19_Y
source: swyx
kind: video
published: 2026-12-08
words: 9932
tags: [harness, security, sandbox, evals, skills, workflow]
signal: 4
read: full
---

A Vercel engineer walks through the problems of moving a local agent to a company-wide Slack agent (permissions, durability, sandbox isolation, testing) and how the open framework eve handles them, then builds a bot live.

## Ideas

- **Run tools with the asking person's permissions, enforced by the framework, not a shared service account.** An OAuth card appears at framework level when a tool needs a connection; a bystander in the thread cannot borrow someone else's access. Source: [Build Your Own Agent Harness with eve and Vercel](https://www.youtube.com/watch?v=8ySD9XA19_Y).
- **Enforce approval policies outside the model.** The tool call pauses for human approval at framework level and the model cannot bypass it; the card shows the tool input. Source: [Build Your Own Agent Harness with eve and Vercel](https://www.youtube.com/watch?v=8ySD9XA19_Y).
- **Keep the harness (holding credentials) apart from the sandbox that runs model-written code, and inject credentials through a proxy outside the sandbox.** Putting the whole agent loop and secrets in one sandbox exposes them to any bash command; a proxy adds the token to calls to GitHub so the model never sees it, plus network policies. Source: [Build Your Own Agent Harness with eve and Vercel](https://www.youtube.com/watch?v=8ySD9XA19_Y).
- **Use a durable event log and serverless compute instead of an always-on VM per agent.** A session releases all compute while awaiting an approval and resumes days later from the log; crashes resume on another machine. Many turns need no sandbox. Source: [Build Your Own Agent Harness with eve and Vercel](https://www.youtube.com/watch?v=8ySD9XA19_Y).
- **Test tool and skill changes with evals before shipping.** A new skill with an overzealous description, or going from 10 to 60 tools, can degrade unrelated workflows; evals assert which skill loaded or tool was called, plus LLM judge. Their flow: unit tests, evals, a simulated Slack, then production. Source: [Build Your Own Agent Harness with eve and Vercel](https://www.youtube.com/watch?v=8ySD9XA19_Y).
- **Define the agent as a file layout (agent file, one file per tool, skills folder) with docs bundled in the package.** The dev agent can modify itself and read the bundled docs, which they author evals for. Source: [Build Your Own Agent Harness with eve and Vercel](https://www.youtube.com/watch?v=8ySD9XA19_Y).
- **Decide whether to reply in a thread with a model call for relevance instead of requiring an @mention; wrap errors before users see them.** Default is silence; customer-facing agents should never forward raw errors. Source: [Build Your Own Agent Harness with eve and Vercel](https://www.youtube.com/watch?v=8ySD9XA19_Y).
