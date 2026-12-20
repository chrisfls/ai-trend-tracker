---
title: "openai/codex: 21 commits to codex-rs/skills/src/assets/samples/, codex-rs/prompts/, codex-rs/core/templates/"
url: https://github.com/openai/codex/compare/4a7cc49a2350...0519eb6b0480
source: openai-codex
kind: repo changes
published: 2026-12-20
words: 6826
tags: [skills, harness, prompting, tools, context]
signal: 3
read: full
---

Codex's prompt and skill code now lets each model override its own prompt text, with size limits and bundled fallbacks. Prompt text is also conditioned on what tools and sandbox the session has. The `create-statusline` skill got a machine-readable version manifest. The commits give titles but no explanations, so the reasons below come from code comments. The diff was cut at 60,000 of 62,969 characters, in a generated JSON manifest.

## Ideas

- **Replace "check the client version" prose in a skill with a version field and a manifest.** `create-statusline/SKILL.md` used to say to check `app.cli_version` before using `spacer` or `maxLines`, and to return a literal string if support was unknown. It now has a Versioning section: the TUI sends an integer `app.ui_extensions_version` on every read (read it as `?? 1`), and a bundled `references/ui-extensions-versioning.json` gives the first version that supports each element, property and named value. The skill says an unsupported feature makes Codex reject the whole response. A provider for one version can read the TypeScript reference, and a shared provider bundles the manifest and checks it on each read.
- **Don't hard-code a tool name in a prompt template when the tool's exposure varies.** `persistent_mode.md` changed `functions.send_user_message_async` to `{{ async_message_tool }}`. This goes with commit "Defer async user messaging tools until discovered".
- **Tell the model when tools become deferred or return.** `incremental_tools.rs` adds update headers: "The following tools are now deferred. Find them in ALL_TOOLS:" (or "...available through tool_search:"), "Restored direct tool namespaces (call directly again):" and "Removed direct tool namespaces (disabled, don't search):". Each header can be overridden per model.
- **Cut sandbox-escalation guidance when the session has no sandbox.** In `permissions_instructions.rs`, a session with full disk access, network enabled and approval policy `never` now gets the one line `Approval policy is currently never.` in place of the full approval text. A new test keeps the full "do not provide `sandbox_permissions`" warning when network is restricted.
- **Show collaboration-tool guidance only when it is true for the session.** `multi_agent_instructions.rs` moves the "collaboration tools cannot be called from inside `functions.exec`" paragraph into `DIRECT_ONLY_USAGE_HINT`. It is included only for multi-agent V2 when the model's `multi_agent_tools_in_code_mode` is false.
- **Let the model catalog override prompt text, with size limits and bundled fallbacks.** `model_messages.rs` treats a blank or over-32 KiB "intelligent UI" guide as absent, and requires both async-compaction framing messages to be non-blank and at most 512 bytes. The comments say the whole guide is rejected because truncation can leave the model with incomplete component instructions. Tests use a multibyte string to check bytes rather than characters.
- **Make skill listing configurable per model.** `ModelInfo` gained `skill_catalog_layout`, `defer_skill_tools`, `short_skill_tool_descriptions`, `compress_skill_paths` and `pathless_host_skills`. The diff shows the fields in test fixtures, all `None`, so it doesn't show what the models are set to.
