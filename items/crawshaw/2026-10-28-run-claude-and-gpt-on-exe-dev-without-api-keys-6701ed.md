# Run Claude and GPT on exe.dev Without API Keys

- source: David Crawshaw (crawshaw)
- url: https://blog.exe.dev/llms-without-api-keys
- published: 2026-10-28
- kind: post

BlogOctober 28, 2026Philip Zeyliger and Maisem Ali

# Run Claude and GPT on exe.dev Without API Keys

Connect your exe.dev VMs to Anthropic and OpenAI with Workload Identity Federation.

exe.dev integrations let you store secrets with exe.dev’s control plane so your VMs (and the agents
on those VMs) can access services without seeing the secrets themselves. The next step is to avoid
having the secret to begin with. When exe.dev and the other service both support Workload Identity
Federation (WIF), you can do just that.

If you’ve been using API keys for exe.dev’s LLM gateway, there’s now another way. Both Anthropic and
OpenAI support Workload Identity Federation. Two fewer keys to lose!

Pro tip: agents are excellent at configuring WIF on your behalf.

Newsletter

## Get the next post by email.

The exe.dev newsletter: new posts and what we’re building, now and then.
