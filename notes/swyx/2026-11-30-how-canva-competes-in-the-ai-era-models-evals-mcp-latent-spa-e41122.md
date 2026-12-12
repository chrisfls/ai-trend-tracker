---
title: "How Canva Competes in the AI Era: Models, Evals & MCP — Latent Space"
url: https://www.latent.space/p/canva/
source: swyx
kind: post
published: 2026-11-30
words: 1270
tags: [evals, models, mcp-vs-cli, tools]
signal: 2
read: full
---

Interview write-up on Canva's in-house image models, Craft and Brush, and its decision to expose the same product functionality through MCP and an API.

## Ideas

- **Build the evaluation rubric as part of building the model.** Canva scores each generated image against a nine-part design rubric (readability, contrast and so on) and feeds that back into training; the head of AI research says evals are "an integral part" and a constant feedback loop. Source: [How Canva Competes in the AI Era](https://www.latent.space/p/canva/).
- **Plan structure before generating output.** Craft first plans a layout (a scene graph of hierarchical and spatial relations) and only then renders pixels; Reve and Ideogram do likewise. No result is quoted for the planning step itself. Source: [How Canva Competes in the AI Era](https://www.latent.space/p/canva/).
- ⚠️ **Give MCP and the API exactly the capabilities of the UI.** Stated as policy ("no difference in functionality") so customers can build custom workflows on top; no outcome reported. Source: [How Canva Competes in the AI Era](https://www.latent.space/p/canva/).
