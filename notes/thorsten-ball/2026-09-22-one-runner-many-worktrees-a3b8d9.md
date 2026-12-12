---
title: "One Runner, Many Worktrees"
url: https://ampcode.com/news/one-runner-many-worktrees
source: thorsten-ball
kind: post
published: 2026-09-22
words: 348
tags: [workflow, parallelism, harness]
signal: 3
read: full
---

Release note: Amp runners can create a Git worktree per thread and clean it up, and can inject workspace secrets into thread environments.

## Ideas

- **Start each agent thread in a fresh sibling worktree named after the branch, and remove worktree and branch when the thread is archived.** The runner creates `~/code/amp-fix-flaky-login-test` on branch `fix-flaky-login-test` off `HEAD`, leaves uncommitted changes in the main checkout, and offers "Archive and Remove Worktree" that runs `git worktree remove` and deletes the branch. Source: [One Runner, Many Worktrees](https://ampcode.com/news/one-runner-many-worktrees)
- **Fetch secrets per thread start and put them in the environment of shell commands, MCP servers and plugins, layered personal then project then workspace.** Opt-in via `--amp-env`; changing a variable takes effect on the next thread with no restart. Source: [One Runner, Many Worktrees](https://ampcode.com/news/one-runner-many-worktrees)
