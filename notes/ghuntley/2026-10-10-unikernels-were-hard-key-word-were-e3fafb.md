---
title: "unikernels were hard. key word: were."
url: https://ghuntley.com/unikernels/
source: ghuntley
kind: post
published: 2026-10-10
words: 1083
tags: [security, sandbox, testing, workflow]
signal: 3
read: full
---

Podcast write-up arguing that unikernels' old friction is gone because agents can port missing libraries, and that a tiny attack surface blocks drive-by shell exploits.

## Ideas

- **Port a missing library with a loop, using the original as a golden oracle.** Example: an agent wrote `mkfs.xfs` in Rust with byte-for-byte identical output, reverse-engineering on-disk formats with tests across block sizes, in a few hours; generate with both, diff, port the tests.
- **Remove the shell and interpreter from production images, so a compromise needs your source rather than generic model knowledge.** Argued that model weights know what to do with a shell; asserted, no incident data.
- **Test machine fleets with NixOS machine tests, and fix upstream breakage or supply-chain problems with an overlay.** A guest reports an agent built tests into flakes unprompted; no numbers.
- ⚠️ **Use S3 as primary storage with a local NVMe cache for cloud-shaped workloads.** Passing remark.

Sources: https://ghuntley.com/unikernels/
