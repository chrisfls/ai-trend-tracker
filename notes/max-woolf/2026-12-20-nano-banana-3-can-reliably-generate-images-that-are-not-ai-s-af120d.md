---
title: "Nano Banana 3 can reliably generate images that are not “AI Slop”"
url: https://minimaxir.com/2026/12/nano-banana-3/
source: max-woolf
kind: post
published: 2026-12-20
words: 4461
tags: [prompting, evals, workflow, models]
signal: 4
read: full
---

Woolf tests Nano Banana 3 with his usual hard prompts, then adds a `noslop` option to his gemimg library: a rule document of image "AI slop" smells appended after the user prompt. He had Opus 5.5 tune those rules in a loop against its own test suite. The same smell-list approach is reported to work for UI slop in coding agents, but that part is promised for a later post.

## Ideas

- **Append a list of named slop smells after the prompt, each with a cause and a fix.** `noslop` adds a preamble ("you are EXPRESSLY FORBIDDEN from returning images containing AI slop", request takes precedence) and four top rules: render only the requested text, never invent numbers, every light has a source, show the actual subject plainly. A 30+ smell doc follows, with entries such as color cast, unrequested mockups and generic commercial slop. On the tote-bag-design prompt, the plain run added unrequested text and showed a bag. The `noslop` run produced the flat design asked for. Across the post's seven test prompts the author reports most images came on the first try, with no cherry-picking. ([max-woolf](https://minimaxir.com/2026/12/nano-banana-3/))
- **Let the model optimize the rules, not the prompts, against its own eval.** Woolf had Opus 5.5 port the UI-slop rule structure to images. He then told it to build its own test and scoring suite from prompts designed to trigger each rule, generate and judge images, and edit only the rules until everything passed with no regressions, with revert as the fallback. He reports it did not need reverting. ([max-woolf](https://minimaxir.com/2026/12/nano-banana-3/))
- **Force high thinking level when the model must verify rules before returning.** `noslop=True` sets Thinking to High, because in his tests the model's agentic thinking checked the rules and the extra time helped it validate them. The same prompt reaches ChatGPT Images, which also thinks, but he warns it hurts diffusion models. ([max-woolf](https://minimaxir.com/2026/12/nano-banana-3/))
- ⚠️ **Port a "slop smell" list into coding-agent rules.** A viral Hacker News list of AI slop tells in UI design was meant to be fed to a coding agent as "don't do this". The list's author called it "stunningly effective". Woolf says it worked "beyond stunningly effectively" on his projects where Opus 5.5 and Fable 5.2 kept producing the Claude design look, and defers the evidence to a future post. ([max-woolf](https://minimaxir.com/2026/12/nano-banana-3/))
- **Pack a huge, unambiguous spec into one long-context prompt, then check what was dropped.** A 70k-token room-description JSON (about $5 of Claude API cost to generate) was passed to the model with "follow EACH AND EVERY DETAIL". The sun-ray geometry and object list came out mostly right, with nothing truncated, but fine detail on some objects was weak. The `noslop` pass cleaned the image up but did not fully fix object consistency. ([max-woolf](https://minimaxir.com/2026/12/nano-banana-3/))
