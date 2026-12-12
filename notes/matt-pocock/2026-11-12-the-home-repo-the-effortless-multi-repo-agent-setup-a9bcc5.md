---
title: "The Home Repo: The effortless multi-repo agent setup"
url: https://www.youtube.com/watch?v=hWe-j78vNpc
source: matt-pocock
kind: video
published: 2026-11-12
words: 1951
tags: [skills, context, harness, workflow, memory]
signal: 4
read: full
---

Pattern for multi-repo work: keep one 'home repo' holding skills, steering files, a wiki and custom CLIs, and always run the agent from it, reaching other repos by path.

## Ideas

- **Run the agent always from a single home repo that holds shared skills, settings.json, AGENTS.md and tooling, instead of duplicating them per repo or hiding them in user directories.** Author says per-repo copies drift and user-level setup is invisible and falls behind; the home repo is versioned and updates the whole team at once. Source: https://www.youtube.com/watch?v=hWe-j78vNpc
- **Link other repos by plain paths in the home repo's AGENTS.md; the agent clones missing repos on a fresh machine and uses worktrees for parallel agents.** Author reports it works for 20 to 40 repos with zero setup. Source: https://www.youtube.com/watch?v=hWe-j78vNpc
- **For hundreds of repos, add progressive disclosure: group links by front end, back end, internal tooling, and nest.** ⚠️ Author asserts it scales this way; he did not test 400 repos. Source: https://www.youtube.com/watch?v=hWe-j78vNpc
- **Grow custom CLIs in the home repo (Gmail, Slack, Discord, YouTube, GitHub, calendar, one-off HTML reports) so one session can chain a Discord message to a fix in another repo.** Author says centralising made him far more ambitious with tooling; an LLM wiki lives there too. Article includes a setup prompt that grills you about your repos. Source: https://www.youtube.com/watch?v=hWe-j78vNpc
