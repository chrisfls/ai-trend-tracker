---
title: "What's a \"software factory\" anyway?"
url: https://newsletter.pragmaticengineer.com/p/what-is-a-software-factory
source: gergely-orosz
kind: pinnacle post
published: 2026-12-08
words: 3112
tags: [workflow, hype, review, harness]
signal: 2
read: full
---

A history of "software factories" from 1968 through Ralph loops and the 2026 wave of company-built agentic tooling. The author argues that most of it is better developer tooling than a new kind of factory. The cached item ends at the paywall, before the sections on vendors, Lauren Tan's 10,000 PRs a month and the author's recommendations.

## Ideas

- **Use "dark loops" instead of a dark factory.** Dex Horthy says a code-review agent that finds a problem and loops it back to the builder agent is a dark loop needing no human, while a fully dark factory where nobody reads code is the failure. Horthy's own factory worked for a few months until the codebase was too complex to understand and bugs could not be fixed, so it was thrown away. [post](https://newsletter.pragmaticengineer.com/p/what-is-a-software-factory)
- **The Ralph loop is a plan with success criteria per item, one item per pass and a fresh context each time.** Huntley's pure form is `while :; do cat PROMPT.md | claude-code ; done`. The author reports that Codex and Claude Code now package this behind a simple command, so "loop engineering" faded within months. ⚠️ A report about the trend, with no measurements. [post](https://newsletter.pragmaticengineer.com/p/what-is-a-software-factory)
- **Expect more review load, so look at formal verification.** The author's reading of company "factories" (cloud coding harnesses, AI code review, agentic rollouts, production monitoring) is that they are better tooling that generates much more code. That makes human review look doomed and renews interest in verifying agent output formally. ⚠️ Opinion. [post](https://newsletter.pragmaticengineer.com/p/what-is-a-software-factory)
