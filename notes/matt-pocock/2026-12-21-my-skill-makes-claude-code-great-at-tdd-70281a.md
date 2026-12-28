---
title: "My Skill Makes Claude Code GREAT At TDD"
url: https://www.aihero.dev/skill-test-driven-development-claude-code
source: matt-pocock
kind: post
published: 2026-12-21
words: 1085
tags: [testing, skills, workflow]
signal: 3
read: full
---

A TDD skill that forces one test and one implementation at a time, because agents that write all tests first test imagined behaviour.

## Ideas

- **⚠️ Require one failing test, then one implementation, then repeat.** The author says bulk tests end up checking mocks, not running properly, or being rewritten to pass when context runs low.
- **⚠️ Test observable behaviour through public interfaces.** A test that breaks on a rename with unchanged behaviour is testing the implementation; avoid internal mocks and direct database checks.
- **⚠️ Settle interfaces and priority behaviours before the first test.** The skill asks what interfaces change, which behaviours matter, and whether modules can be deep and take their dependencies.
