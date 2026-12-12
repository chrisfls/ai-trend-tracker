---
title: "Agentic Coding Recommendations"
url: https://lucumr.pocoo.org/2025/6/12/agentic-coding/
source: armin-ronacher
kind: pinnacle post
published: 2025-06-12
words: 2662
tags: [tools, harness, mcp-vs-cli, testing, parallelism, workflow]
signal: 5
read: full
---

Armin Ronacher's practical setup for agentic coding: run with permissions off, prefer plain tools over MCP, choose languages and code styles agents handle well, and make tools fast, safe and observable.

## Ideas

- **Prefer plain scripts and existing CLIs over MCP; add an MCP server only when the alternative is unreliable.** He barely uses MCP (Playwright MCP for browsers) and lets the agent use `psql` for databases; his custom tools are normal scripts.
- **Write tools for an LLM chaos monkey: fast, clear error messages on misuse, protected against being used wrongly, observable.** Example: a `make dev` using a shoreman fork with a pidfile that errors "services already running" so the agent does not start a second server, plus a `make tail-log` because output is always logged to a file.
- **Log what the agent needs to complete flows autonomously.** In debug mode sign-in emails are logged to stdout and CLAUDE.md says so, so the agent finishes sign-in with a remote-controlled browser by reading the log.
- **Keep the agent's tool loop fast; for slow-to-boot apps, vibe-code a daemon that watches a folder, imports and runs dropped modules, and writes output to a log.** He did this for a slow-to-restart app; balance log verbosity or give knobs.
- **Pick agent-friendly stacks: Go for new backends (test caching, explicit context, structural interfaces, low churn); avoid Python magic like pytest fixtures.** Reported from his own evaluations; no numbers. Tanstack file names with `$` confuse shell interpolation.
- **Write the dumbest thing that works: long function names over classes, plain SQL over an ORM, permission checks kept local and visible.** Hidden checks in another file make agents forget them on new routes.
- **Be conservative about dependency upgrades and prefer generating code over adding dependencies.** Cheap upgrades tempt you to merge them on green tests, which he says loses decisions recorded in comments.
- **Make work parallelizable by segmenting shared state (second checkout, containers) and refactor when total size passes a threshold, such as extracting a component library once tailwind classes span 50 files.** Parallelism tooling still immature in his view.
- **Run Sonnet on the $100 plan with permissions disabled (`claude-yolo` alias), ideally in Docker.** ⚠️ Preference stated; risks acknowledged.

Sources: https://lucumr.pocoo.org/2025/6/12/agentic-coding/
