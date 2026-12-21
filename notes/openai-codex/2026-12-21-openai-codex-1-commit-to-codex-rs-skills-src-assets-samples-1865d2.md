---
title: "openai/codex: 1 commit to codex-rs/skills/src/assets/samples/, codex-rs/prompts/, codex-rs/core/templates/"
url: https://github.com/openai/codex/compare/0519eb6b0480...e22a98b11ee8
source: openai-codex
kind: repo changes
published: 2026-12-21
words: 76
tags: [skills, prompting, harness]
signal: 1
read: full
---

The one commit ("Let models select which additional context keys to inject eagerly") changes only a Rust test fixture, adding `injected_additional_context_keys: None` to `test_model` in `model_instructions_tests.rs`. No skill or prompt text changed.

## Skip reason

Test fixture only, no skill or prompt text.
