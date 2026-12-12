---
title: "The Meta Software Factory: Advanced Agentic Engineering"
url: https://www.youtube.com/watch?v=PuHDu3Kn8sQ
source: indydevdan
kind: video
published: 2026-11-23
words: 5641
tags: [workflow, harness, subagents, memory]
signal: 3
read: full
---

Lesson four of the course: a "meta factory" run by a small agent team that creates, changes and tracks other agent factories from reusable templates, so a feature built once is rolled out to every later factory.

## Ideas

- **Keep templates in one managed place and backport features into them.** A meta-factory agent owns the empty-factory templates (spec, links to running factories, change log), can clone one, add a feature and publish it. Adding a notes tool (save, read, delete) to a cloned template made a newly spun-up factory's three agents able to save notes straight away.
- **Wrap repeat work as re-runnable jobs made of agents plus code.** A template-change job (a TypeScript file with a plan prompt and workflow) covers spin up, graduate, check and backport. The author's claim is that 80 to 90% of daily engineering is repeat work, so encode it with code around it for determinism. ⚠️
- **Record every change in an append-only change log.** Each template and factory logs the reason, the human decision and the diff, so history is traceable and an owner agent can maintain it.
- **Hire one owner agent per running factory, with human approval.** Only the lead can hire (via meta-factory tools); the owner owns that factory's mission and change log. Each step (commit to a template, spin up, hire, go live) stopped at a questionnaire gate.
- **Give factories a small mailbox tool set for factory-to-factory messages.** Three tools (list, sent and send) let one factory's lead prompt another's, as long as each has an API. A cron job has the lead catch up on team work every minute.
