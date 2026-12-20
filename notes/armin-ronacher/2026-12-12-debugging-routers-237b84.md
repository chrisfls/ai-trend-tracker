---
title: "Debugging Routers"
url: https://lucumr.pocoo.org/2026/12/12/debugging-routers/
source: armin-ronacher
kind: post
published: 2026-12-12
words: 375
tags: [tools, workflow, sandbox]
signal: 2
read: full
---

The author uses the Pi coding agent for troubleshooting a home network. Because it needs an internet connection to reach the model, he tethers a phone by USB and ranks that above Wi-Fi so the agent keeps working while it changes router settings.

## Ideas

- **Give the agent a separate network path to its model when it is allowed to change the network.** He put the iPhone USB service above Wi-Fi in macOS Service Order, so the Mac reaches the model over the phone while still talking to the router over Wi-Fi. The agent can set it up and send each request to the right network. He reports that it found router credentials in plain text on an HTML status page within a minute, diagnosed a Netgear Orbi 500 error caused by hidden inputs with bad data, and fixed his IPv6 setup. A terminal agent also runs on remote servers and in recovery consoles. [post](https://lucumr.pocoo.org/2026/12/12/debugging-routers/)
