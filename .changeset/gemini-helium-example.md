---
"@jyje/hermes-agent-helm": patch
---

Fix(gemini): Use Gemini Helium in the Gemini example

Use the stable `gemini-helium` model instead of `gemini-2.5-flash` in the Gemini overlay, its Argo CD example, and the README command. Google shut 2.5 Flash down on December 1, 2026 and now routes it to `gemini-3.5-flash-lite`. Helium needs Hermes v1.0.8 or later and costs more; the guide lists the price and the cheaper option. An existing release keeps its persisted model.
