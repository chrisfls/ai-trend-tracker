---
title: "Testing for coding agents"
url: https://addyo.substack.com/p/testing-for-coding-agents
source: addy-osmani
kind: post
published: 2026-12-20
words: 2505
tags: [testing, harness, workflow, review, evals]
signal: 4
read: full
---

A guide to which checks an agent needs, from types and linters through unit, integration, E2E, property tests and TLA+, and how to build an E2E suite with Claude Code and protect it with hooks. The test suite decides how much work can be delegated.

## Ideas

- **Hold every agent check to five properties.** The agent runs it in one step, and it passes or fails clearly. It explains the failure ("Expected total $40, got $45"), it is deterministic so re-running cannot hide a flake, and it is fast. Turn on type checkers, linters and builds first, since they already meet these. [Testing for coding agents](https://addyo.substack.com/p/testing-for-coding-agents)
- **Give the agent concrete input/output pairs, and make it write the test first and watch it fail.** An agent that read "10% off orders over $100" as `>= 100` wrote a test that agreed with its bug. "A $100 order costs $100, a $101 order costs $90.90" removes the guess. For bug fixes, ask for a reproduction test before the fix. [Testing for coding agents](https://addyo.substack.com/p/testing-for-coding-agents)
- **Hand a big change over with an E2E test the agent may not edit.** It can rewrite the cart, state library and API and still be held to "a user can buy a product". To limit cheating such as a hardcoded response, assert at several points, such as the confirmation page and the order history. Pick journeys by asking what you would be woken up for at night. [Testing for coding agents](https://addyo.substack.com/p/testing-for-coding-agents)
- **Use two hooks plus CI to protect the suite.** One hook blocks edits to test files without asking, and another runs the test command when Claude finishes a turn. The first covers only Claude's edit tools, not `sed`, so run the suite in CI and require manual review for PRs that touch the e2e folder. If the suite is too slow per turn, run a handful of key flows. [Testing for coding agents](https://addyo.substack.com/p/testing-for-coding-agents)
- **Have Claude Code build the E2E suite in steps.** Identify the critical journeys and check the list with a human, then set up Playwright. Make the first journey, a complex one like checkout, pass with seeded data and a one-line command, then add the rest one by one. Put the test command in CLAUDE.md. When a new test fails, ask whether the test or the app is wrong before any change, and break the feature on purpose to confirm the test fails. [Testing for coding agents](https://addyo.substack.com/p/testing-for-coding-agents)
- **Make E2E tests hermetic and seeded.** Give each test its own user and data, find elements by label, and wait for a visible state, not a fixed sleep. Run the app, database and mocks locally and in parallel, and treat flaky tests as bugs because agents cannot tell flakes from real failures. [Testing for coding agents](https://addyo.substack.com/p/testing-for-coding-agents)
- **Prefer property tests that pair properties, and use real services in integration tests.** A cart total that is always zero satisfies "never below zero", so add a second property such as total equals sum of price times quantity. Use a real containerized Postgres, and mock only services you do not control. [Testing for coding agents](https://addyo.substack.com/p/testing-for-coding-agents)
- **Model concurrent protocols in TLA+ and check the spec.** Agents write and maintain the spec. Ask the agent to explain the rules in plain language, then make it break the design on purpose and confirm the checker complains. Reserve this for payments, locking, retries and sync. His example is a job queue where an expired claim lets two workers finish, so the customer is billed twice. [Testing for coding agents](https://addyo.substack.com/p/testing-for-coding-agents)
- **Convert each unwritten team rule into a test.** Agents work only from the repo and the prompt, so a rule in someone's head does not exist for them. ⚠️ The claim that about 90% of the Claude Code team's code is written and reviewed by Claude is asserted, with no source given. [Testing for coding agents](https://addyo.substack.com/p/testing-for-coding-agents)
