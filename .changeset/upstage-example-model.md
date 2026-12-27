---
"@jyje/hermes-agent-helm": patch
---

Fix(upstage): Use the official Solar Mini 4.5 in the Upstage examples

Use `solar-mini-4-5` instead of the deprecated `solar-mini-4-5-preview` in the Upstage overlay, and instead of `solar-open2` in the Argo CD example. Upstage stopped serving `solar-open2` on August 12, 2026, so that example no longer worked. An existing release keeps its persisted model.
