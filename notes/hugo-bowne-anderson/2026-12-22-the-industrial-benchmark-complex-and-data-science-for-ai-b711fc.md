---
title: "The Industrial Benchmark Complex and Data Science for AI"
url: https://hugobowne.substack.com/p/the-industrial-benchmark-complex
source: hugo-bowne-anderson
kind: post
published: 2026-12-22
words: 873
tags: [evals, models, harness]
signal: 3
read: full
---

Show notes for an episode arguing that public leaderboards say little about your own task, so you need evals built from it, and need to check the eval itself.

## Ideas

- **Have agents log everything they hardcode.** Chris Albon's Wikipedia summarizer silently cut its input at word 300; Albon now asks for this log and says it catches a decision every time.
- **⚠️ Pick long agent traces to read by tool-call count, turns and latency.** Hamel Husain uses these to find a starting point when a run is too long to read through.
- **⚠️ Open failed eval runs to check the grader.** Husain finds bugs in the answer key, the grading logic and how the benchmark hands the agent its tools.
- **⚠️ Judge consistency, not only the pass rate.** Two agents at 70% differ: one that reliably handles the same tasks needs less checking than one that can fail on any.
- **⚠️ Set a decision model's threshold from a confusion matrix.** A missed failure and a false alarm cost different amounts.
- **⚠️ Build model-choice tests around your own tasks and languages.** A leaderboard score may say little about the languages Wikipedia needs, so Albon's team is building its own tests.
