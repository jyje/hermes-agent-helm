---
"@jyje/hermes-agent-helm": patch
---

Fix(anthropic): Use Claude Sonnet 5.6 in the Anthropic examples

Use `claude-sonnet-5-6` instead of `claude-sonnet-4-6` in the Anthropic, Anthropic and Discord, and shared knowledge examples, and in the matching Argo CD examples. The price per token is lower. Sonnet 4.6 still works, and an existing release keeps its persisted model.
