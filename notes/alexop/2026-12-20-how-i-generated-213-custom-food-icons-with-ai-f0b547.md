---
title: "How I Generated 213 Custom Food Icons with AI"
url: https://alexop.dev/posts/how-i-used-ai-to-create-213-custom-food-icons-for-my-app/
source: alexop
kind: post
published: 2026-12-20
words: 670
tags: [workflow, tools, prompting]
signal: 3
read: full
---

The author replaced per-category food icons in a fitness app with per-product icons by having Codex drive an image model from a product photo plus two existing icons as style references, and by letting the app's own diary decide which icons to make next. The post is cut off before the barcode-matching section.

## Ideas

- **Pass the image model a content reference and separate style references.** For the Dr. Oetker pudding, Codex got one photo and sent the image model three images: the product photo, and two existing Eisen icons marked "visual style only", which kept the soft matte 3D look consistent across 213 icons. ([alexop](https://alexop.dev/posts/how-i-used-ai-to-create-213-custom-food-icons-for-my-app/))
- **Generate assets in sheets and let the agent write the cutter.** The first 42 icons came from seven sheets of six foods, and the agent wrote its own small Python script to split each sheet. The next 52 products went through in batches, with the product photos laid out in exact reading order on the reference sheet. ([alexop](https://alexop.dev/posts/how-i-used-ai-to-create-213-custom-food-icons-for-my-app/))
- **Drive the work queue from the app's own usage data.** A Food pictures screen in Settings lists diary foods that have a generic or no icon, one row per food even if eaten ten times. The author pastes the list into Codex, which took the library from 161 to 213 icons. ([alexop](https://alexop.dev/posts/how-i-used-ai-to-create-213-custom-food-icons-for-my-app/))
- ⚠️ **Run a weekly agent that makes icons for the most-picked products and opens a PR.** The author only proposes this for after launch, ranking by how often users pick a product that still shows the generic picture, with a human reviewing the images before they ship. ([alexop](https://alexop.dev/posts/how-i-used-ai-to-create-213-custom-food-icons-for-my-app/))
