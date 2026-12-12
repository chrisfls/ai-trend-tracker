---
title: "Opus 5.5 is proof that we do need smarter models"
url: https://www.youtube.com/watch?v=3OshsLm3_OQ
source: theo
kind: video
published: 2026-11-11
words: 6456
tags: [models, workflow, harness, career, prompting]
signal: 3
read: full
---

Theo argues that each model jump unlocks a different group of people, and that developers' ingrained assumptions now hold them back; he draws on game-port mashups, a Rust TypeScript compiler and an agent-first OS.

## Ideas

- **Build the environment for the agent's strengths, not your preferences.** Theo's agent-focused Ubuntu image ships headless, uses Bash instead of Zsh (his audit found over 30% of Claude's errors on his machines came from Zsh newline handling in ripgrep commands), and spins up a per-thread GUI for computer use. He also found agents weaker on Arch than on Ubuntu.
- **Try the "impossible" rewrite as a cheap bet, and accept throwing the result away.** His Rust port of the TypeScript compiler went from a joke to working in about 20 hours of agent time, reportedly 2-3x faster than TS Go and passing 99.99% against the reference on projects he cares about; he says devs guilt-merge PRs and should feel less bad closing large agent output.
- **Ask "why not?" and challenge inherited rules before encoding them for agents.** His example is committing environment files; his claim is that outsiders without the assumptions move faster than experienced devs (⚠️ asserted).
- **Pick the technical option that gets the goal fastest with agents even when you prefer another.** He keeps React Native over a SwiftUI port because agent speed and over-the-air updates matter more than his taste (⚠️ asserted).
