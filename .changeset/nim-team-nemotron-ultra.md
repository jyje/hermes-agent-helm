---
"@jyje/hermes-agent-helm": patch
---

Fix(team): Replace the retired GLM 5.2 model in the NIM team examples

Use `nvidia/nemotron-3-ultra-550b-a55b` in the Discord and Telegram team leader and member overlays, because NVIDIA NIM retired `z-ai/glm-5.2` on 2026-08-21. Existing teams keep the model stored on each agent's volume; the team guide explains how to update it.
