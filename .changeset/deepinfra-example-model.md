---
"@jyje/hermes-agent-helm": patch
---

Fix(deepinfra): Use DeepSeek V4.1 Flash in the DeepInfra example

Use `deepseek-ai/DeepSeek-V4.1-Flash-1214` instead of `deepseek-ai/DeepSeek-V4-Flash` in the DeepInfra overlay. It is newer and costs slightly more; the guide lists both prices. An existing release keeps its persisted model.
