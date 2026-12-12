---
title: "Enforce Tailwind CSS Design Tokens in Vue with @shadcn/lint"
url: https://alexop.dev/posts/enforce-tailwind-design-system-shadcn-lint/
source: alexop
kind: post
published: 2026-09-27
words: 2049
tags: [testing, harness, review, prompting]
signal: 4
read: full
---

Shows turning design-system rules into ESLint checks (`@shadcn/lint`) whose errors name the allowed variant or token, so an agent can fix and re-run without prose instructions.

## Ideas

- **Replace "follow the design system" prose with lint rules whose messages list the allowed alternatives and point to the component file.** `no-raw-colors` and `no-restyle` flagged `bg-red-500` on `<BaseButton>` in his Vue lab, listing variants (primary, secondary, ghost, danger); the corrected fixture had zero findings. Static analysis only, no AI judge.
- **Give each component a contract of what callers may change (`allow: ["layout"]`, with per-pattern overrides like CardContent allowing spacing).** Preferable to banning `class` outright. Add the check to lint scripts and CI; roll out on a few shared components first, as a thousand ignored warnings enforce nothing.
- **Review new theme tokens and disabled rules, because an agent can pass the check by adding a token per exception.** Limits stated by the author: lint does not check screenshots, contrast or layout, so browser tests and visual review remain.
- **Use semantic token names (`primary`, `danger`, `surface`) that describe a role.** ⚠️ Recommended; demonstrated only with a theme switch demo.

Sources: https://alexop.dev/posts/enforce-tailwind-design-system-shadcn-lint/
