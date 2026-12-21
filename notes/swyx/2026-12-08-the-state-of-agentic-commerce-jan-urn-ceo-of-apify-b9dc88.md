---
title: "⚡️ The State of Agentic Commerce — Jan Čurn, CEO of Apify"
url: https://www.youtube.com/watch?v=RgKcyG61-3Y
source: swyx
kind: video
published: 2026-12-08
words: 4788
tags: [tools, mcp-vs-cli, cost, security]
signal: 2
read: full
---

Apify's CEO says agents still buy tools with a fixed API key, not a wallet: x402 volume is about $1.5M a month and Stripe's MPP about $1,500. Most of the interview is marketplace business, and the transcript is a rough machine translation.

## Ideas

- ⚠️ **Give an agent one key that unlocks a marketplace of tools, instead of a key per service.** Apify offers about 100,000 tools ("Actors") behind one API key. Users copy the key once into Claude or ChatGPT and "never see us again". The CEO calls it an "open tool router" like OpenRouter, and cites $2M a month paid to creators, four times last year, as the demand signal. ([swyx](https://www.youtube.com/watch?v=RgKcyG61-3Y))
- ⚠️ **Make every capability reachable over MCP in plain text.** Apify has worked on agent experience for about two years: everything exposed through MCP in "plain text, no frills", plus skills and integrations in many connectors. He says MCP has become a strong distribution channel, with no data. ([swyx](https://www.youtube.com/watch?v=RgKcyG61-3Y))
- **Check whether a billing model fits agent payment protocols before adopting one.** Per-call fees are easy to wrap. Variable job pricing (events, compute, an unknown result count) was "non-trivial" to align with x402 and MPP, so Apify built early support, announced MPP with Stripe. An unrelated billing bug capped them at about 1,000 invoices a day via a three-digit invoice suffix, since raised to 10,000. ([swyx](https://www.youtube.com/watch?v=RgKcyG61-3Y))
