---
title: "The Battle for the Context Layer: Why Databricks Open-Sourced Unity Ontology — Latent Space"
url: https://www.latent.space/p/databricks-unity-ontology/
source: swyx
kind: post
published: 2026-12-18
words: 1108
tags: [context, mcp-vs-cli, memory, tools, hype]
signal: 2
read: full
---

Databricks open-sourced Unity Ontology, a governed context layer that agents reach over MCP, alongside a $4B funding round. Most of the article is vendor strategy and market comparison, with a short description of how the ontology ranks knowledge.

## Ideas

- **⚠️ Rank organizational knowledge by how much it is referenced and by the author's place in the org.** Unity Ontology's "OntoRank" scores information partly by how much it is referenced and used, and treats knowledge derived from an authoritative person (by organizational hierarchy) as authoritative. Teams can also curate "domains" and "pages" by hand. The article reports no evaluation.
- **⚠️ Expose the company's context layer to any agent through MCP.** Databricks renamed Genie Ontology to Unity Ontology because it "now goes beyond Genie to power agents from any vendor". Product lead Ken Wong says his own Genie agent drafts emails and Slack messages from three months of learned context, and claims other agents reason less well about enterprise data. This is a vendor claim.
