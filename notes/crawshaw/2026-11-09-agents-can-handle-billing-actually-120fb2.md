---
title: "Agents Can Handle Billing, Actually"
url: https://blog.exe.dev/pricing-changes-are-slow-ours-took-a-month
source: crawshaw
kind: post
published: 2026-11-09
words: 767
tags: [workflow, planning, testing, evals]
signal: 4
read: full
---

Case that agents can safely change billing if the architecture is shaped for them: a rigid fact-recording and reconciler core, plus a small control plane.

## Ideas

- **Shape risky domains into a "kernel" of simple, rule-bound code (record facts in a table, a reconciler computes billable quantity, submit to the provider) that agents can edit without deep reading, and a small control plane where humans think.** A new pricing model took about a month, with the author barely reading the code; he gave agents four tasks: add plan to catalog and provider, track usage and reconcile billing, upgrade flow, pricing page. Source: [Agents Can Handle Billing, Actually](https://blog.exe.dev/pricing-changes-are-slow-ours-took-a-month)
- **Let agents query analytics to diagnose a launch problem and ship the fix in the same afternoon.** Team signups stopped after a $150 monthly minimum plan; agents queried the analytics database, then the price was halved with a 50% coupon for three months, done in one afternoon, and signups normalized within a day. Source: [Agents Can Handle Billing, Actually](https://blog.exe.dev/pricing-changes-are-slow-ours-took-a-month)
