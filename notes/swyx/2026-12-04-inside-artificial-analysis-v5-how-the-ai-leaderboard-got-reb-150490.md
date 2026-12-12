---
title: "Inside Artificial Analysis v5: How the AI Leaderboard Got Rebuilt — Latent Space"
url: https://www.latent.space/p/inside_artificial_analysis_v5_how_the_ai_leaderboard_got_rebuilt/
source: swyx
kind: post
published: 2026-12-04
words: 444
tags: [evals, cost, models, harness]
signal: 3
read: full
---

Write-up of an interview about rebuilding a public model leaderboard so labs cannot train to the test, with an emphasis on cost per task and agent runs.

## Ideas

- **Weight private or held-out evals heavily so tests cannot be trained against.** In Intelligence Index v5, 60% of the weight comes from evaluations with private test sets or held-out answers, split equally across coding, science, knowledge work and general capability. Source: [Inside Artificial Analysis v5](https://www.latent.space/p/inside_artificial_analysis_v5_how_the_ai_leaderboard_got_rebuilt/).
- **Compare models by cost of a whole task (turns, context reuse, output quality), not token price.** The notes say cheaper tokens can make a more expensive agent run; in one investment-deck run the agent took about two hours and hundreds of steps before there was anything to grade. Source: [Inside Artificial Analysis v5](https://www.latent.space/p/inside_artificial_analysis_v5_how_the_ai_leaderboard_got_rebuilt/).
- **Route to the cheapest model above a benchmark-score floor.** Their open-source Tokedex gateway sets a quality floor from benchmark scores; launched after recording, no results given. Source: [Inside Artificial Analysis v5](https://www.latent.space/p/inside_artificial_analysis_v5_how_the_ai_leaderboard_got_rebuilt/).
- ⚠️ **Benchmark on your own workload and with a fixed reference harness.** Listed as episode topics ("custom evals", "why the harness matters when comparing two models"); no detail on the page. Source: [Inside Artificial Analysis v5](https://www.latent.space/p/inside_artificial_analysis_v5_how_the_ai_leaderboard_got_rebuilt/).
