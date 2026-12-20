---
title: "An AI agent coding skeptic tries AI agent coding, in excessive detail"
url: https://minimaxir.com/2026/02/ai-agent-coding/
source: max-woolf
kind: pinnacle post
published: 2026-02-27
words: 7105
tags: [prompting, harness, evals, testing, workflow, models]
signal: 5
read: full
---

A data scientist who distrusted agents reports what changed with Opus 4.5 and Codex 5.3. He gives his AGENTS.md rules, his prompt style, and an optimisation pipeline that sped up Rust crates 2x to 100x against popular libraries, with the benchmark numbers.

## Ideas

- **Add a rule to AGENTS.md each time you see a behaviour you dislike.** His Python file starts from an Opus-written draft and has rules such as "NEVER use emoji or unicode that emulates emoji", "MUST avoid redundant comments", use `uv` and `.venv`, `polars` over `pandas`, and secrets only in `.env`. He uses caps and `MUST` for the important rules. He says Opus followed every rule despite the length, and it's "very evident" when he queries without the file. ⚠️ He suspects the file is the main differentiator between good and bad agent results.
- **Write each large prompt as a Markdown file in git, point the agent at it, and cite it in the commit.** He reviews the output manually, commits it himself, and the commit message names the prompt file, so he has a record of what asked for what.
- **Tell the agent to run the linter after each major change.** His Rust AGENTS.md, ported from the Python rules, has Opus call clippy after each change, and he says Opus implements its warnings well.
- **Give the agent a numeric target and benchmarks it can parse.** He asks for criterion benchmarks over a range of input sizes and then a target of 60% or less of the runtime (1.4x faster) on all of them, repeated until it converges, without overfitting to the inputs. He reports at least 2x-3x speedups every time, and a chain of Codex, then Opus, ended in 6x cumulative gains on two libraries.
- **Chain two models on the same optimisation.** Codex takes the benchmarks to 60% of runtime, Opus takes the result to 60% again, then Opus restores similarity to a known-good implementation with no more than a 5% speed regression. He says Codex often gets 1.5x-2x and Opus then improves on that.
- **Add a quality gate against a known-good implementation, and accuse the agent of cheating.** One of eight prompts tells the agent it may have cheated and to minimise the mean error against the reference output. His reported results: UMAP 9-30x faster than Python umap, HDBSCAN 3-10x faster than Python hdbscan, GBDT 24-42x faster fit than xgboost, all within similarity tolerance.
- **Write AGENTS.md rules against the two ways agents quietly skew benchmarks.** They are caching that makes benchmark runs dependent, and launching benchmarks in parallel on one machine. He says he added rules for both after seeing them.
- **Test an agent's work in a UI it can't see by acting as its QA.** Opus couldn't view terminal output, and miditui had many scroll-offset click bugs. He reported errors, sometimes with a screenshot, and it fixed them easily.
- **Specify exact dependency versions in the prompt.** He pins `pyo3` 0.27.2 so the Python bindings stay compatible with Python 3.10+.
- **Review the agent's technology choices against its failures.** He chose the `fontdue` renderer because a benchmark said it was fastest. Large icons showed no curves, so he asked Opus to investigate and fall back to `ab_glyph`, and the fallback fixed it. His lesson is that agents work best when you know enough to tell what should and shouldn't work.
