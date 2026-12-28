---
title: "Genie Session Recap: Using Google’s Antigravity to Search for Beauty"
url: https://newsletter.kentbeck.com/p/genie-session-recap-using-googles
source: kent-beck
kind: post
published: 2026-12-22
words: 533
tags: [workflow, review, ux]
signal: 2
read: full
---

A recap of a sponsored live session: tools should adapt to human needs such as experiencing beauty, shown by using an agent to find the best and worst parts of a Rust B+ tree.

## Ideas

- **Ask the agent for the ugliest code left, then have it restructure it.** It pointed to nested drop guards in `drop_nodes` and `clone_tree`, which two small top-level functions replaced, relying on Rust's drop order.
- **Confine all unsafe code to one module and forbid it elsewhere.** The author's B+ tree keeps raw-pointer math in a single `node` module.
