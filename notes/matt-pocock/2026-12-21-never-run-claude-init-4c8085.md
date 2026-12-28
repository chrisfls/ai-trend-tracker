---
title: "Never Run Claude /init"
url: https://www.aihero.dev/never-run-claude-init
source: matt-pocock
kind: post
published: 2026-12-21
words: 883
tags: [context, prompting, skills, cost]
signal: 3
read: full
---

The author argues that a generated `CLAUDE.md` wastes context and goes stale, and that the file should hold almost nothing. The research mentioned is not cited.

## Ideas

- **⚠️ Keep in CLAUDE.md only what is both undiscoverable and relevant to every session.** The author's whole file is "you are on WSL on Windows".
- **⚠️ Delete command lists, architecture summaries and file maps from it.** The agent can read `package.json` and the code, and a renamed file makes the summary mislead.
- **⚠️ Move conditional preferences into skills.** A React rule in the global file is paid for by every backend and docs session.
- **⚠️ Count each sentence against an instruction budget.** The author puts it at about 300 to 400 instructions, maybe 500 for bigger models.
