---
title: "Hunting Bugs? Look at Commits"
url: https://blog.exe.dev/commits-not-files
source: crawshaw
kind: post
published: 2026-10-23
words: 107
tags: [review, prompting, testing]
signal: 3
read: full
---

Two-line tip: search for bugs commit by commit, asking whether each commit's bugs still exist at HEAD, instead of file by file.

## Ideas

- **Drive bug hunts by iterating over commits: "analyze $c for important bugs; validate that they still exist at HEAD", rather than "look for bugs starting from $f".** The author found it more effective because it focuses the agent's attention on changes. ⚠️ Asserted, no numbers. Source: [Hunting Bugs? Look at Commits](https://blog.exe.dev/commits-not-files)
