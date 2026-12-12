---
title: "Don't Build Agents, Build Skills Instead – Barry Zhang & Mahesh Murag, Anthropic"
url: https://www.youtube.com/watch?v=CEvIs9y1uog
source: swyx
kind: pinnacle video
published: 2025-12-08
words: 2655
tags: [skills, harness, mcp-vs-cli, evals, memory]
signal: 4
read: full
---

Anthropic's skills authors argue that a thin general agent (bash plus a filesystem) plus folders of procedural knowledge beats building a bespoke agent per domain.

## Ideas

- **Package expertise as a skill folder: a SKILL.md plus scripts, loaded by progressive disclosure.** Only name and description sit in context at runtime, the rest is read when needed, so hundreds of skills fit. Source: [Don't Build Agents, Build Skills Instead](https://www.youtube.com/watch?v=CEvIs9y1uog).
- **Save scripts the agent keeps rewriting into the skill as tools.** Their example: Claude repeatedly wrote the same Python to style slides, so they had it save the script inside the skill for its future self, which made runs more consistent and cheaper. Source: [Don't Build Agents, Build Skills Instead](https://www.youtube.com/watch?v=CEvIs9y1uog).
- **Keep the scaffolding thin (bash and a filesystem) and put domain knowledge in skills, with MCP supplying connectivity.** They report new vertical offerings (financial services, life sciences) shipped as an MCP server set plus a skill set. Source: [Don't Build Agents, Build Skills Instead](https://www.youtube.com/watch?v=CEvIs9y1uog).
- ⚠️ **Treat skills like software: evaluate that they trigger at the right time, measure output quality, version them and declare dependencies.** Presented as the roadmap, not as something yet built. Source: [Don't Build Agents, Build Skills Instead](https://www.youtube.com/watch?v=CEvIs9y1uog).
- ⚠️ **Let the agent write and refine its own skills as procedural memory (skill-creator skill).** Claimed goal that Claude on day 30 beats day one; no data given. Source: [Don't Build Agents, Build Skills Instead](https://www.youtube.com/watch?v=CEvIs9y1uog).
