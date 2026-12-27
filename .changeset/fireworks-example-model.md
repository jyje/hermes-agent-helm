---
"@jyje/hermes-agent-helm": patch
---

Fix(fireworks): Use GLM 5.3 Flash in the Fireworks example

Use `accounts/fireworks/models/glm-5p3-flash` instead of `glm-5p2` in the Fireworks overlay. Fireworks removed GLM 5.2 from serverless starting on September 25, 2026, so the old example needs a dedicated deployment. An existing release keeps its persisted model; the guide shows how to update it.
