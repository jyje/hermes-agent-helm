---
title: Google Gemini
description: Use the Google AI Studio Gemini API as the model provider.
---

| Required secret | Overlay |
| --- | --- |
| `GOOGLE_API_KEY` | `values-gemini.yaml` |

## When to use it

A Google AI Studio API key is required.

## Install

```bash
helm upgrade --install hermes-agent ./charts/hermes-agent \
  --namespace hermes-agent --create-namespace \
  -f charts/hermes-agent/values-gemini.yaml \
  --set-string env.GOOGLE_API_KEY='<real-value>' --wait
```

When an example requires more than one credential, pass every listed value with `--set-string` or use `extraEnvFrom` to reference an existing Secret.

## Adapt before deploying

Adjust the Gemini model ID and API key for your environment.

The overlay uses [`gemini-helium`](https://ai.google.dev/gemini-api/docs/models/gemini-helium),
a stable model that Google released on December 18, 2026. It needs Hermes
v1.0.8 or later, the first version that knows its thinking levels.

Helium costs $1.50 per million input tokens and $7.50 per million output tokens
(standard paid tier, checked on December 22, 2026). Thinking tokens count as
output. For a lower price, set `config.model.default` to
`gemini-3.5-flash-lite`. See [Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing).

On an existing release, the default `bootstrap.overwrite: false` keeps the
PVC's `config.yaml`, so upgrading the overlay does not change a persisted
model. Update `model.default` through Hermes or by editing that file. Earlier
versions of this overlay used `gemini-2.5-flash`, which Google
[shut down on December 1, 2026](https://ai.google.dev/gemini-api/docs/deprecations).
Google now sends those requests to `gemini-3.5-flash-lite` at its rates.

[Open Raw YAML](https://github.com/jyje/hermes-agent-helm/blob/main/charts/hermes-agent/values-gemini.yaml)

## Complete overlay

```yaml title="charts/hermes-agent/values-gemini.yaml"
--8<-- "charts/hermes-agent/values-gemini.yaml"
```