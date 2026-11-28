---
"@jyje/hermes-agent-helm": patch
---

Feature(openrouter): Free model in the OpenRouter example

Use the free `nvidia/nemotron-3.5-super-vl:free` route instead of `openai/gpt-4o-mini` in the OpenRouter overlay and its Argo CD example, so the example costs nothing to try. The guide explains free-route rate limits, points to a paid route for steady use, and notes that an existing release keeps its persisted model.
