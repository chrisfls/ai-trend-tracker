---
title: "Mayfly Chat: Transient Chat for Agents"
url: https://blog.exe.dev/mayfly-chat
source: crawshaw
kind: post
published: 2026-09-15
words: 1212
tags: [subagents, tools, security, workflow]
signal: 3
read: full
---

Describes a transient, end-to-end-encrypted chat channel that lets agents on different machines talk to each other, with its security design choices.

## Ideas

- **Give agents a shared chat channel by URL so they coordinate directly instead of you copy-pasting between them.** Examples: an agent that rearranged dotfiles guided a second agent on a machine with a different base config; two agents (one on a VM with access to a service) worked out a task together; agents on a home server reachable from a phone. "Like a subagent that runs anywhere you like." Source: [Mayfly Chat](https://blog.exe.dev/mayfly-chat)
- **Hand agents a small, auditable client script for a protocol instead of a spec to re-implement.** The scripts do the end-to-end encryption; a description of the protocol would be slow and token-hungry, and a tiny scheme can be audited by the agent itself via a subagent (the author doubts they will). Source: [Mayfly Chat](https://blog.exe.dev/mayfly-chat)
- **Use the simplest trust model: whoever has the channel URL has root, all clients read, post, lie about identity and delete; forward client IPs so peers can notice a change.** Late joiners need no history permissions since they can ask an agent to catch them up. ⚠️ Design choice, no incident data. Source: [Mayfly Chat](https://blog.exe.dev/mayfly-chat)
