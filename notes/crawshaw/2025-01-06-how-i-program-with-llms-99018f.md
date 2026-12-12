---
title: "How I program with LLMs"
url: https://crawshaw.io/blog/programming-with-llms
source: crawshaw
kind: pinnacle post
published: 2025-01-06
words: 4556
tags: [prompting, context, testing, harness, tools, workflow]
signal: 4
read: full
---

A year of practical use: LLM chat works best on exam-style, well-contained, easy-to-verify requests, and tool errors should be fed back automatically (the basis of sketch.dev).

## Ideas

- **Give the model a self-contained "exam question": clear objective plus all needed background, in a clean context, not a messy repo-wide IDE chat.** The author gets poor results from IDE chat because the workspace is large and distracting, so uses a blank browser chat to craft a well-contained request. Source: [How I program with LLMs](https://crawshaw.io/blog/programming-with-llms)
- **Ask for work that is cheap to verify and cheap to redo.** Requests no human would take, such as rewriting all new tests around an intermediate concept, finish in 60 seconds. Ideal task: many common libraries, to an interface you designed, with readable tests. Source: [How I program with LLMs](https://crawshaw.io/blog/programming-with-llms)
- **Compile and run tests before reading generated code, and paste the error back.** Better models recover from compiler errors on their own. Source: [How I program with LLMs](https://crawshaw.io/blog/programming-with-llms)
- **Feed tool errors (compiler, gopls, test failures) back to the model automatically instead of acting as messenger.** In his chat history, over 80% of tooling errors let the model make progress without him and about half were fully resolved without anything of note from him; sketch.dev wires goimports, gopls, `go get`, `go build` and `go test` into an edit loop. Source: [How I program with LLMs](https://crawshaw.io/blog/programming-with-llms)
- **Do not trust model-written expected values: have the model implement the simplest reference version and compare the real code against it, structured so a fuzz test can reuse it.** The first tests used made-up numbers (models are weak at arithmetic); the reference-comparison prompt produced a comparison helper plus a fuzz test, whose argument types were then fixed from a gopls error. Source: [How I program with LLMs](https://crawshaw.io/blog/programming-with-llms)
- **Prefer more, smaller packages: isolated context per task and independent compile/test cycles.** Extra structure is cheaper to write with an LLM and helps it. ⚠️ Argued, no measurement. Source: [How I program with LLMs](https://crawshaw.io/blog/programming-with-llms)
- **Write thin custom wrappers for the slice of an API you use instead of the official client.** His Gemini wrapper was 200 lines (one method, three types) versus 1,155 lines of package docs for the official one. Source: [How I program with LLMs](https://crawshaw.io/blog/programming-with-llms)
- **Build an environment designed for the LLM (editable package, sandboxed shell, formatter and language-server signals), not a chat bolted onto a human IDE; do not spew drafts on your branch.** ⚠️ Early prototype. Source: [How I program with LLMs](https://crawshaw.io/blog/programming-with-llms)
