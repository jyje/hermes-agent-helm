---
title: Upstage Solar
description: Use Upstage Solar as the model provider.
---

| Required secret | Overlay |
| --- | --- |
| `UPSTAGE_API_KEY` | `values-upstage.yaml` |

## When to use it

An Upstage API key and a Solar model are required.

## Install

```bash
helm upgrade --install hermes-agent ./charts/hermes-agent \
  --namespace hermes-agent --create-namespace \
  -f charts/hermes-agent/values-upstage.yaml \
  --set-string env.UPSTAGE_API_KEY='<real-value>' --wait
```

When an example requires more than one credential, pass every listed value with `--set-string` or use `extraEnvFrom` to reference an existing Secret.

## Adapt before deploying

Set the Solar model ID and API key for your environment.

The overlay uses [`solar-mini-4-5`](https://console.upstage.ai/docs/models/solar-mini-4-5),
the official release of Solar Mini 4.5. Its list price is $0.10 per million
input tokens and $0.40 per million output tokens (checked on December 27, 2026).
Use `solar-pro-4` for the larger hosted model. List the IDs your key can use
with `GET https://api.upstage.ai/v1/models`.

On an existing release, the default `bootstrap.overwrite: false` keeps the
PVC's `config.yaml`, so upgrading the overlay does not change a persisted
model. Run `hermes config set model.default solar-mini-4-5` in the Pod.
Earlier versions of this overlay used `solar-mini-4-5-preview`, which Upstage
now routes to the official release. The Argo CD example used `solar-open2`,
which Upstage [stopped serving on August 12, 2026](https://console.upstage.ai/docs/models/history).

[Open Raw YAML](https://github.com/jyje/hermes-agent-helm/blob/main/charts/hermes-agent/values-upstage.yaml)

## Complete overlay

```yaml title="charts/hermes-agent/values-upstage.yaml"
--8<-- "charts/hermes-agent/values-upstage.yaml"
```