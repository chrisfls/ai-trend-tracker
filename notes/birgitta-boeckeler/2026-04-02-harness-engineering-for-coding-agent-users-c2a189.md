---
title: "Harness engineering for coding agent users"
url: https://martinfowler.com/articles/harness-engineering.html
source: birgitta-boeckeler
kind: pinnacle post
published: 2026-04-02
words: 2636
tags: [harness, review, testing, skills, workflow]
signal: 4
read: full
---

A mental model for the outer harness a team builds around a coding agent: guides that steer it before it acts and sensors that let it self-correct after, each either computational or inferential. The human's job is to iterate on the harness whenever a mistake repeats. It is a framework with examples, not measured results.

## Ideas

- **Pair every feedforward guide with a feedback sensor.** Guides such as AGENTS.md, skills and bootstrap scripts raise the chance of a right first attempt. Sensors observe afterward. With feedback only, the agent repeats mistakes, and with feedforward only, it never learns whether the rules worked. [article](https://martinfowler.com/articles/harness-engineering.html)
- **Write linter messages for the agent.** A custom linter message that carries self-correction instructions is "a positive kind of prompt injection". [article](https://martinfowler.com/articles/harness-engineering.html)
- **Split controls into computational and inferential, and run them by cost.** Tests, linters, type checkers and structural analysis run in milliseconds to seconds and fit every change. LLM review and LLM-as-judge are slower and non-deterministic, so use them sparingly with a suitable model. Examples: an ArchUnit hook for module boundaries, an OpenRewrite recipe tool for code mods. [article](https://martinfowler.com/articles/harness-engineering.html)
- **Spread checks across the lifecycle.** Run fast checks before commit, such as linters, quick tests and a basic review agent. Run mutation testing and broader review after integration. Run continuous sensors outside the change flow for dead code, test-coverage quality, dependency scans and degrading SLOs. [article](https://martinfowler.com/articles/harness-engineering.html)
- **Fix the harness when an issue recurs.** The steering loop is that a repeated issue triggers a better guide or sensor. Agents can draft structural tests, rules from observed patterns, custom linters and how-to guides from codebase archaeology. [article](https://martinfowler.com/articles/harness-engineering.html)
- **Treat behaviour as the weak spot.** Most high-autonomy teams use a functional spec plus an AI-written test suite that is green with high coverage, which she says puts too much faith in generated tests. Some colleagues report good results with the approved-fixtures pattern where it fits. ⚠️ No numbers given. [article](https://martinfowler.com/articles/harness-engineering.html)
- **Sensors catch structure reliably and miss misdiagnosis, overengineering and misunderstood instructions.** She maps failure modes to sensor types. Duplicate code, complexity, coverage gaps, architectural drift and style are computational. Semantic duplicates, redundant tests and brute-force fixes are partly caught by LLMs, expensively. [article](https://martinfowler.com/articles/harness-engineering.html)
- **Pick stacks and boundaries for harnessability.** Strong types give a free sensor, and clear module boundaries allow architecture rules. She suggests harness templates, bundles of guides and sensors per service topology, and warns that they drift from upstream like service templates do. ⚠️ Speculative. [article](https://martinfowler.com/articles/harness-engineering.html)
- **Evaluate harness coverage the way you evaluate tests.** If sensors never fire, it is unclear whether quality is high or detection is poor, so she asks for a measure like coverage or mutation testing. Outside examples include OpenAI's custom linters, structural tests and recurring drift scans, and Stripe's pre-push hooks that pick linters by heuristic. [article](https://martinfowler.com/articles/harness-engineering.html)
