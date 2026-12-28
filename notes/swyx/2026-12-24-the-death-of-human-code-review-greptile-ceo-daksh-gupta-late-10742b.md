---
title: "The Death of Human Code Review? — Greptile CEO Daksh Gupta — Latent Space"
url: https://www.latent.space/p/greptile/
source: swyx
kind: post
published: 2026-12-24
words: 431
tags: [review, evals, workflow]
signal: 2
read: full
---

A short page for the Greptile episode: customers built a review-and-fix loop and let the bot merge before Greptile did, and a reviewer used by agents needs different scoring.

## Ideas

- **Wire the reviewer back into the coding agent, so it fixes and gets rechecked.** Greptile's customers built this loop before Greptile shipped it as Grep Loop.
- **Score a reviewer for an agent audience on how many suggestions were worth acting on.** A human ignores a nitpick, but an agent may rewrite working code to satisfy it.
