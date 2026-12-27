---
"@jyje/hermes-agent-helm": minor
---

Fix(openai): Use GPT-6 Luna as the default model and in the OpenAI examples

Use `gpt-6-luna` instead of `gpt-4o-mini` as the chart default, in every OpenAI-backed example, the Argo CD examples, and the README command. OpenAI shuts `gpt-4o-mini` down on January 14, 2027. An existing `config.yaml` keeps the old model with `bootstrap.overwrite: false`, so follow the upgrade note before that date.
