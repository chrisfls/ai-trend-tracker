---
title: "Did AI Kill React Native?"
url: https://www.youtube.com/watch?v=oPZLPUtmROo
source: theo
kind: video
published: 2026-10-11
words: 13730
tags: [workflow, testing, sandbox, models, harness]
signal: 3
read: full
---

Theo reacts to Shopify moving off React Native because agents make building twice cheap, then reports his own agent-driven ports of an app to Swift and AppKit/UIKit.

## Ideas

- **Port a feature set between codebases with an agent loop that has a simulator, the source implementation and a reference to "port what changed on main".** Theo had an agent (computer use on a Mac mini) port the whole React Native app to Swift in under 3 hours per build; later he prompts "pull in changes on main, keep parity" and it runs about an hour unattended, testing in the simulator, with compactions. He reports he has not read the code and uses the result daily.
- **Gate rewrite work on checkpoints that must pass tests, a visual comparison against the running app, two adversarial reviews and a human nod before commit.** Shopify's "Helix" system proposes reviewable checkpoints per screen and refuses to move on until each passes; the shop app went from proof of concept to App Store in 12 weeks. Theo is skeptical it is needed (⚠️ he asserts it is over-engineered).
- **Make agent feedback loops fast by running business logic headlessly behind a CLI instead of driving simulators through screenshots or the accessibility tree.** Shopify reports simulator control as the bottleneck (slow, brittle) and moved to a CLI that inspects state and performs actions in milliseconds. Theo counters that compiling to web via Expo gives the same loop more simply (⚠️ asserted).
- ⚠️ **Do not conclude a failed agent port is the model's limit; try another model.** Theo guesses Shopify used Claude models and not enough OpenAI ones, since his own ports of an existing codebase worked almost first try.
