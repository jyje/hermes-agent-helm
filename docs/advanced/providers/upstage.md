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

The overlay uses `solar-mini-4-5-preview` (Solar Mini 4.5). It is a preview
model, so Upstage can rename or retire it; list the IDs your key can use with
`GET https://api.upstage.ai/v1/models`. Use `solar-pro4` for the larger hosted
model.

On an existing release, the default `bootstrap.overwrite: false` keeps the
PVC's `config.yaml`, so upgrading the overlay does not change a persisted
model. Update `model.default` through Hermes or by editing that file.

[Open Raw YAML](https://github.com/jyje/hermes-agent-helm/blob/main/charts/hermes-agent/values-upstage.yaml)

## Complete overlay

```yaml title="charts/hermes-agent/values-upstage.yaml"
--8<-- "charts/hermes-agent/values-upstage.yaml"
```