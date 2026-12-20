---
title: "Why Agents Are Soon Only Going to Have 1 Tool"
url: https://www.philschmid.de/code-mode
source: phil-schmid
kind: pinnacle post
published: 2026-11-01
words: 1301
tags: [tools, mcp-vs-cli, harness, context, sandbox, cost]
signal: 4
read: full
---

Schmid argues that harnesses are replacing their tool catalogs with one `exec(code)` tool ("Code Mode"). The model writes a short TypeScript or Python script that chains typed tool calls in a sandbox and returns only a summary. Evidence is one vendor result and his own experience.

## Ideas

- **Give the model one `exec(code)` tool and compile the tool schemas into typed declarations.** The harness turns, for example, 80 JSON Schema tools into `declare namespace tools { ... }`, and the model writes scripts that call `await tools.<server>.<tool>(args)`. Scripts can chain dependent calls, use `Promise.all` for fan-out, and branch on a verification result in one turn. He gives research filtering, multi-file edits with a check, browser loops and parallel sub-agent calls as cases.
- **Return only a one-line summary to the model's context.** In his example the sandbox runs 55 API calls, filters the payloads in memory and sends back `text()` with "Archived 42 unassigned issues across 12 projects". A PR-review script lists files, scans only the matching `.ts` files and posts the comment, with no intermediate objects in context.
- **Ship `outputSchema` with `inputSchema` on MCP tools.** The model then knows return types up front and can chain Tool A into Tool B in one script before it has seen any runtime output.
- **Reach the catalog through tool search or an `ALL_TOOLS` map inside the sandbox.** This avoids exposing every tool directly, so a large catalog costs little context.
- **Choose a JS/Python sandbox over `bash` for orchestrating tools.** He lists typed functions in place of string escaping, no "CLI exploration tax" from `--help` and source reading, `image()` and `audio()` helpers that attach media to the next turn, a bridge where the host injects OAuth tokens and pauses for confirmation on destructive calls, and a KV store so state lives outside the context window.
- **Switching to Code Mode helped in a reported case.** He says Factory moved Droid 1.0 to Code Mode and gained 3.5 points on Terminal-Bench 4 accuracy while cutting model spend by 15%. He adds that Pi, Droid and Codex now ship or default to Code Mode. ⚠️ He cites no source for either claim.
- **Audit your tools, CLIs and skills before moving to Code Mode.** Many are tuned for `bash` and human-readable output, and may not fit typed code execution.
