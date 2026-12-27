---
"@jyje/hermes-agent-helm": patch
---

Fix(moa): Use models that OpenRouter lists in the MoA example

Use `qwen/qwen4-max` instead of `qwen/qwen3-max`, which OpenRouter no longer lists, and `anthropic/claude-opus-5.6` instead of `anthropic/claude-opus-4.8` as the aggregator. An existing release keeps its persisted preset.
