---
title: "Agentic Verification"
url: https://addyo.substack.com/p/agentic-verification
source: addy-osmani
kind: pinnacle post
published: 2026-10-14
words: 2294
tags: [testing, evals, harness, workflow, review]
signal: 4
read: full
---

The bottleneck has moved from writing code to verifying it, so the work becomes building loops the agent can run itself: E2E tests, property tests and differential tests, all fast and deterministic. The loop's incentives shape what the agent learns, and the human reviews evidence rather than diffs.

## Ideas

- **Hand the agent an E2E test as its definition of done.** "Make this E2E test pass" replaces "implement this feature". The test shows only what a user sees, so a mock-based unit test that shares the agent's misunderstanding cannot fool it. It should cover only important flows and report which step failed, with screenshots or traces, rather than "Timeout after 30s". [Agentic Verification](https://addyo.substack.com/p/agentic-verification)
- **Ask the agent for properties instead of examples.** Use fast-check, Hypothesis or proptest to test round-trips, invariants, idempotency and equivalence to a simple reference. The agent must then handle inputs it did not choose, and failures shrink to a minimal case that you save as a regression test. Start with a small pure function, such as a parser, formatter or pricing calculation, and write the property in plain English first. [Agentic Verification](https://addyo.substack.com/p/agentic-verification)
- **Use the old system as the oracle in a migration.** Run old and new on random or replayed live inputs and loop on the mismatches. Normalize irrelevant differences, and keep a list of approved changes with reasons so "different" does not become acceptable. Teams reportedly moved from fixing one breakage and causing another to steady progress. ⚠️ Reported secondhand. [Agentic Verification](https://addyo.substack.com/p/agentic-verification)
- **Keep tests fast and deterministic, because the agent learns from the loop's incentives.** If retrying sometimes passes, it will retry rather than fix. If the suite takes 15 minutes, it will run less often and batch changes. Use seeded randomness, frozen clocks and isolated state, and quarantine flaky tests at once. Return short failure messages, aim for a sub-second core loop, and put the command where the agent can find it, with quiet flags. [Agentic Verification](https://addyo.substack.com/p/agentic-verification)
- **Maintain a skill or CLI that launches, drives and observes the app, plus a feature map.** The map is a user-POV inventory of features, how to reach them, selectors and shortcuts, expected outcomes and gotchas. He credits Lauren (@poteto) for this. [Agentic Verification](https://addyo.substack.com/p/agentic-verification)
- **Use a fresh-context reviewer, and have the agent restate the success criteria before it codes.** Also check whether generated tests tell correct implementations from plausible wrong ones. ⚠️ Offered as habits, without data. [Agentic Verification](https://addyo.substack.com/p/agentic-verification)
- **Model hairy concurrency and state machines in TLA+ or Lean.** He says Boris Cherny uses short prompts to build a model, find counterexamples, reproduce and fix. ⚠️ Secondhand. [Agentic Verification](https://addyo.substack.com/p/agentic-verification)
