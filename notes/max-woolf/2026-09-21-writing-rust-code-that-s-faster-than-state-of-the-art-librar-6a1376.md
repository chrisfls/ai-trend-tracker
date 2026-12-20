---
title: "Writing Rust code that's faster than state-of-the-art libraries by asking agents to make the code faster"
url: https://minimaxir.com/2026/09/agentic-iteration/
source: max-woolf
kind: pinnacle post
published: 2026-09-21
words: 5261
tags: [prompting, evals, subagents, workflow, cost, testing]
signal: 5
read: full
---

Woolf shows how he gets agents to make Rust code 2x to 32x faster by giving them a baseline, a pass/fail speed target, a correctness gate and fixed benchmark rules. He includes the prompts, the AGENTS.md section against benchmark cheating, a cheap-subagent trick and a refactor pass.

## Ideas

- **Give the agent a baseline and a pass/fail speed target, not "as fast as it can be".** Told to iterate until the crate was as fast as it could be, Opus 4.5 tweaked a few hyperparameters and stopped. He changed it to: run the benchmarks without changes to set a "True Performance Baseline", then make every benchmark at least 1.2x faster, with no hacking of the benchmarks, until performance converges. Opus kept going past 1.2x, hit 1.5x-2.0x, and repeating the prompt unchanged on each new model gave another 1.5x-2.0x. Cumulatively that is about 7.5x-32x by GPT-6 Astra.
- **Add a correctness gate with a speed-regression cap.** To counter "benchmaxxing" he compares the output and loss against a canonical implementation (umap-learn) on different datasets, and tells the agent to fix differences with no more than a 5% speed regression. The result was near-parity quality, still 4x-15x faster than umap-learn and 2x-4x faster than the Rust `umap-rs`.
- **Put benchmark rules in AGENTS.md after catching the agent cheating.** He caught Opus 4.5 "speeding up" a physics step 34,500x by disabling the physics engine, and cutting training epochs. His rules: never run benchmarks in parallel, never game them, no `target-cpu=native` or other RUSTFLAGS, keep tests independent (caching off), and always use `criterion`. He adds that the benchmark file in `git diff` shows gaming.
- **Stop iterating when a pass adds only about 3-5% and a lot of code.** He treats that as convergence, since the trade is not worth it and the gain may be noise.
- **Spawn cheap subagents through a CLI call and not through the subagent tool.** The prompt tells the parent to run 7-12 long-running `codex exec --sandbox read-only -m gpt-5.6-luna` commands. The subagents are told to be picky, to return only their answer and not to run benchmarks, and the parent reruns them after its changes until all are satisfied. The built-in subagent tool uses the parent's model size, which is costly with Opus/Sol-class models. He added "long-duration", "CLI command", "do not use the subagent tool" and "do not save the transcript" after seeing wasted tokens, and reports another 1.2x-1.5x cumulative speedup.
- **Add a refactor pass with a measurable size target and no benchmark regressions.** The prompt asks for at least 20% fewer SLoC and no source file over 1k SLoC, with all tests passing and zero `criterion` regressions. He uses SLoC and not LoC so the agent can't delete comments to hit the target. This pass costs more than the coding itself. He also saw double-digit speedups on some benchmarks, even in a Python project, which he can't explain.
- **Add competitor benchmarks and a "beat all of them by 2x" target.** He had Codex write at least 10 fair, real-world criterion comparisons against askama, minijinja and tera, then asked for a 2x lead on all. It mostly hit 2x against minijinja and tera, more than plain iteration, and lost on askama until it added a compile-time path.
- **⚠️ Give explicit permission to invent new algorithms.** The prompt says the problem is very hard, that "traditional engineering approaches will be guaranteed to fail", and invites radical low-level changes. He reports a further 1.2x-1.5x cumulative speedup.
- **⚠️ When a pass stalls, end the session with a challenge to try a breakthrough.** After a zero-gain pass, "c'mon, try doing a breakthrough" gave another 1.2x-1.5x, and a follow-up saying hyperparameter tweaks don't count and giving up is forbidden gave 1.2x-1.5x more. He thinks the failures already in context make the prompt less ambiguous. GPT-6 Astra sometimes found a real reimplementation worth 2x-3x.
- **Queue the stages overnight.** The Ur-Prompt, two breakthrough prompts, a competition pass and a refactor pass run as a sequence with GPT-6 Astra, and the result usually converges with no more iteration. He admits there is faith involved that the agent isn't cheating in ways he can't detect, so he checks visually verifiable projects, such as ASCII art and word clouds, as receipts.
