---
title: "10 Interesting Ideas from Rattle, Anthropic's New Programming Language"
url: https://alexop.dev/posts/how-would-you-design-a-programming-language-for-ai-agents/
source: alexop
kind: post
published: 2026-12-19
words: 4982
tags: [review, testing, harness, security]
signal: 3
read: full
---

The author walks through Rattle, an unmaintained research language from Anthropic where a proof checker verifies function contracts at build time, and translates each feature into what he would want when reviewing an agent's pull request. The language is not usable for him, but the review habits carry over to any stack.

## Ideas

- **Let the agent write the proof or optimization, and review the spec and the contract.** In Anthropic's zlib example a ~500-line reference decoder defines the contract. Three faster implementations, including one in assembly, must be proven to return the same bytes. A proof checker verifies the result, so the human reads the spec instead of the generated code. The closest TypeScript analog is a differential test of `fastDecode` against `referenceDecode`, possibly with fast-check. [post](https://alexop.dev/posts/how-would-you-design-a-programming-language-for-ai-agents/)
- **Ask the agent to break your contract.** Prompt: "What's the most obviously broken implementation that would still satisfy my rule?" His example is `max` specified only as at least as large as both inputs, which `return 255` satisfies. The fix is to require that the result is one of the inputs. [post](https://alexop.dev/posts/how-would-you-design-a-programming-language-for-ai-agents/)
- **Review any change to a contract or precondition separately from the implementation.** If an agent cannot finish a proof it can weaken the spec, for example by adding `x >= y` as a precondition to the broken `return x`. That rules out 32,640 of the 65,536 input pairs. He compares it to deleting the failing test. The same applies to an agent that edits a test, a lint rule or a type to make a check pass. [post](https://alexop.dev/posts/how-would-you-design-a-programming-language-for-ai-agents/)
- **State what a function requires and guarantees in the type system, so the build fails.** TypeScript branded types such as `ValidIndex` or `Even` can carry a rule, but `as` casts and later mutation defeat them. He shows Rattle's `requires`, `ensures` and `ghost` fields, which cost nothing at runtime. His own TypeScript tests are weaker: a brand can be bypassed, and an exhaustive `never` check does not confirm the formula is right. [post](https://alexop.dev/posts/how-would-you-design-a-programming-language-for-ai-agents/)
- **Check a spec by running it against a brute-force sweep of a small domain.** For `max` he enumerated all 65,536 `u8` pairs. He also checked the averaging trick in `average`: it never overflowed, but 16,384 results were off by one, whenever both inputs were odd. The post gives this as an example of why a clean build does not mean a correct function. [post](https://alexop.dev/posts/how-would-you-design-a-programming-language-for-ai-agents/)
- **Adopt strictness gradually and keep an escape hatch.** Rattle has a Rust dialect with no handwritten proofs, per-file opt-in and a `--unproved` flag that skips verification, which also drops the memory-safety guarantee. He compares it to `allowJs` and then `strict` in a TypeScript migration. ⚠️ Asserted as a design idea, with no results from using it. [post](https://alexop.dev/posts/how-would-you-design-a-programming-language-for-ai-agents/)
