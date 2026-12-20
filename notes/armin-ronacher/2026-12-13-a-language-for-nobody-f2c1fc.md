---
title: "A Language For Nobody"
url: https://lucumr.pocoo.org/2026/12/13/a-language-for-nobody/
source: armin-ronacher
kind: post
published: 2026-12-13
words: 1426
tags: [models, testing, workflow, hype]
signal: 2
read: full
---

The author describes a shift from Go to Rust for agent-written code and the rise of agent-built Rust forks and languages. They are viable because a known-good implementation gives agents an oracle to climb against. The post is mostly commentary on communities and the future of languages.

## Ideas

- **Rebuild or optimize a tool against the original as an oracle, and let an agent hill-climb.** Astral's Ohm fork of the Rust toolchain reportedly compiles more than twice as fast and uses about half the disk. The Blood language reimplements fd, du, jq and awk against the originals' tests. Astral had Codex write a CPython bytecode compiler in Rust whose output is identical on the top 10,000 PyPI packages. He built a non-GPL lineread by running tests generated from a readline binary. ⚠️ Reports of others' projects, not verified by him. [post](https://lucumr.pocoo.org/2026/12/13/a-language-for-nobody/)
- **Prefer a language whose compiler verifies more of the agent's code.** He says teams move from Go to Rust because the type system and borrow checker check more before the program runs, citing Anthropic's reported move of its API server to Rust, mostly automated. The cost he names is slow compiles and heavy disk use under many parallel agents. ⚠️ Asserted, with secondhand evidence. [post](https://lucumr.pocoo.org/2026/12/13/a-language-for-nobody/)
