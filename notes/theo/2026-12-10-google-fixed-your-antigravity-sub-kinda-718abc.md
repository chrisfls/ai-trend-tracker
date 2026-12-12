---
title: "Google Fixed Your Antigravity Sub (Kinda)"
url: https://www.youtube.com/watch?v=2cVnzx6ztJo
source: theo
kind: video
published: 2026-12-10
words: 4291
tags: [cost, harness, security, workflow]
signal: 2
read: full
---

Theo criticises a 30-day pilot letting third-party coding tools use a Gemini subscription with only a small monthly quota (about $200), and walks through why labs restrict subscriptions to their own harnesses and to one person each. Mostly policy news with a couple of reusable cost tips.

## Ideas

- **Use the free monthly API credit that comes with a top subscription for evals and CI jobs, via a limited API key.** He uses one provider's $200 credit for all evals and another's as a $200-capped key in CI that writes the release-notes summaries for each build; API keys carry no harness or sharing restrictions, unlike subscription sign-in.
- **Keep CI under the prompt-cache TTL so blocked agents do not re-pay for uncached context.** He says CI waits over about 5 minutes make agents miss cache TTLs and burn extra tokens; he keeps releases under 10 minutes versus an estimated 25 to 30 on stock runners. ⚠️ Estimate from a CI-vendor sponsor segment; no token numbers shown.
- **Use only supported hooks (ACP, SDK, app server, headless CLI) when wrapping a vendor's agent with your own UI, and never let someone else prompt your subscription.** He lists the practical line: you may paste a user's report into your own agent, but sharing a login via SSH or pooling subscriptions across employees breaks the one-person-per-subscription rule at most labs. ⚠️ His reading of terms, not legal advice.

