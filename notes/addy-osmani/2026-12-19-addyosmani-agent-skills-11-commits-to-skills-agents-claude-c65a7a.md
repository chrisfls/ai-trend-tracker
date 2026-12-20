---
title: "addyosmani/agent-skills: 11 commits to skills/, agents/, .claude/"
url: https://github.com/addyosmani/agent-skills/compare/57d90c8b288b...6d9652ef3c1d
source: addy-osmani
kind: repo changes
published: 2026-12-19
words: 2872
tags: [skills, harness, security, workflow]
signal: 3
read: full
---

The project fixed skill examples and commands that did not work as written, such as a gate that exits 0 on a circular import and a perf command that never produced a performance score. The changes are corrections to examples and tool names, with no new pattern in how skills are written.

## Ideas

- **Check that a gate actually fails before relying on it.** In `skills/constraint-driven-development/SKILL.md` the architecture gate said "any violation" with `npm i -D dependency-cruiser`. It now adds `npx depcruise --init oneshot` and says to set `no-circular` to `error`, because the generated config only warns. The size-limit row now installs `@size-limit/preset-app` (or `preset-small-lib` for a library). The release note says a circular import exited 0 before. [compare](https://github.com/addyosmani/agent-skills/compare/57d90c8b288b...6d9652ef3c1d)
- **Name the tool that actually produces the metric.** `.claude/commands/webperf.md` and `agents/web-performance-auditor.md` told the agent to capture Core Web Vitals with `lighthouse_audit`. They now use `performance_start_trace`, and say `lighthouse_audit` covers only accessibility, SEO and best practices. [compare](https://github.com/addyosmani/agent-skills/compare/57d90c8b288b...6d9652ef3c1d)
- **Replace real handles, dates and unverified commands in templates with placeholders.** The constraints template used `@addy` and expired dates, and now uses `<YYYY-MM-DD>` and `@<owner>`. The deprecation template ran `npx migrate-check`, a reserved npm placeholder name, and now says `<your migration check command>`. [compare](https://github.com/addyosmani/agent-skills/compare/57d90c8b288b...6d9652ef3c1d)
- **Tell the agent that a fresh checkout lacks gitignored fixtures.** A line added to `skills/ci-cd-and-automation/SKILL.md` says to provision `.env`, seed data and generated content before the quality gate runs, or the gate validates a different environment. [compare](https://github.com/addyosmani/agent-skills/compare/57d90c8b288b...6d9652ef3c1d)
- **Pass paths to helper scripts as arguments, not interpolated into code.** `skills/accessibility-engineering/scripts/audit-a11y.sh` replaced `'$TEMP_DIR/...'` inside `node -e` strings with `process.argv`. The release note says quotes and spaces in paths now work. [compare](https://github.com/addyosmani/agent-skills/compare/57d90c8b288b...6d9652ef3c1d)
- **Fix security examples that agents copy.** The access-control example in `hardening-patterns.md` now parses `req.body` with a zod schema rather than passing it through, which let an owner set `ownerId`. A rate-limiter note says to set `trust proxy` to a hop count, not `true`. The safe-delete example now calls `realpath` on its allowed roots. [compare](https://github.com/addyosmani/agent-skills/compare/57d90c8b288b...6d9652ef3c1d)
