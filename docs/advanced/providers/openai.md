---
title: OpenAI
description: A minimal provider configuration for getting started quickly with the OpenAI API.
---

| Required secret | Overlay |
| --- | --- |
| `OPENAI_API_KEY` | `values-openai.yaml` |

## When to use it

An OpenAI account and API key are required. Choose this for a first installation or a broadly compatible baseline.

## Install

```bash
helm upgrade --install hermes-agent ./charts/hermes-agent \
  --namespace hermes-agent --create-namespace \
  -f charts/hermes-agent/values-openai.yaml \
  --set-string env.OPENAI_API_KEY='<real-value>' --wait
```

When an example requires more than one credential, pass every listed value with `--set-string` or use `extraEnvFrom` to reference an existing Secret.

## Adapt before deploying

Replace the model ID and API key with the values for your environment.

The overlay uses [`gpt-6-luna`](https://developers.openai.com/api/docs/models/gpt-6-luna),
which costs $0.10 per million input tokens and $0.50 per million output tokens
(standard tier, checked on December 27, 2026). Reasoning tokens count as output.
OpenAI does not offer this model on its free usage tier.

Hermes calls OpenAI through the Responses API. Luna supports function calling
there with reasoning on, but not through Chat Completions.

On an existing release, the default `bootstrap.overwrite: false` keeps the
PVC's `config.yaml`, so upgrading the overlay does not change a persisted
model. Run `hermes config set model.default gpt-6-luna` in the Pod. Earlier
versions of this overlay used `gpt-4o-mini`, which OpenAI
[shuts down on January 14, 2027](https://developers.openai.com/api/docs/deprecations).

[Open Raw YAML](https://github.com/jyje/hermes-agent-helm/blob/main/charts/hermes-agent/values-openai.yaml)

## Complete overlay

```yaml title="charts/hermes-agent/values-openai.yaml"
--8<-- "charts/hermes-agent/values-openai.yaml"
```