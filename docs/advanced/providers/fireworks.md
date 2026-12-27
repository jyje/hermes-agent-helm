---
title: Fireworks AI
description: Use Fireworks AI through its OpenAI-compatible provider endpoint.
---

| Required secret | Overlay |
| --- | --- |
| `FIREWORKS_API_KEY` | `values-fireworks.yaml` |

## When to use it

A Fireworks API key and a supported model are required.

## Install

```bash
helm upgrade --install hermes-agent ./charts/hermes-agent \
  --namespace hermes-agent --create-namespace \
  -f charts/hermes-agent/values-fireworks.yaml \
  --set-string env.FIREWORKS_API_KEY='<real-value>' --wait
```

When an example requires more than one credential, pass every listed value with `--set-string` or use `extraEnvFrom` to reference an existing Secret.

## Adapt before deploying

Check the available model catalog before changing `config.model.default`.

The overlay uses [GLM 5.3 Flash](https://fireworks.ai/models/fireworks/glm-5p3-flash),
which supports serverless requests and function calling. It costs $0.15 per
million input tokens and $0.50 per million output tokens (standard serverless
tier, checked on December 27, 2026). For the larger model, set
`config.model.default` to `accounts/fireworks/models/glm-5p3`, at $1.40 and
$4.40. See [Fireworks pricing](https://fireworks.ai/pricing).

On an existing release, the default `bootstrap.overwrite: false` keeps the
PVC's `config.yaml`, so upgrading the overlay does not change a persisted
model. Run `hermes config set model.default accounts/fireworks/models/glm-5p3-flash`
in the Pod. Earlier versions of this overlay used GLM 5.2, which Fireworks
[removed from serverless](https://fireworks.ai/models/fireworks/glm-5p2) starting on September 25, 2026.

[Open Raw YAML](https://github.com/jyje/hermes-agent-helm/blob/main/charts/hermes-agent/values-fireworks.yaml)

## Complete overlay

```yaml title="charts/hermes-agent/values-fireworks.yaml"
--8<-- "charts/hermes-agent/values-fireworks.yaml"
```