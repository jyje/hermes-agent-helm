---
"@jyje/hermes-agent-helm": patch
---

Fix(codex): Use GPT-6 Luna in the OpenAI Codex example

Use `gpt-6-luna` instead of `gpt-5.6-terra` in the OpenAI Codex overlay. It is the model that this chart's live Codex checks ran. An existing release keeps its persisted model; the guide shows how to switch.
