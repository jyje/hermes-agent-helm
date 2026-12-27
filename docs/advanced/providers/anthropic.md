---
title: Anthropic
description: Configure Claude as Hermes Agent’s default model provider.
---

| Required secret | Overlay |
| --- | --- |
| `ANTHROPIC_API_KEY` | `values-anthropic.yaml` |

## When to use it

An Anthropic API key and access to a Claude model are required.

## Install

```bash
helm upgrade --install hermes-agent ./charts/hermes-agent \
  --namespace hermes-agent --create-namespace \
  -f charts/hermes-agent/values-anthropic.yaml \
  --set-string env.ANTHROPIC_API_KEY='<real-value>' --wait
```

When an example requires more than one credential, pass every listed value with `--set-string` or use `extraEnvFrom` to reference an existing Secret.

## Adapt before deploying

Keep the provider set to `anthropic` and inject the Anthropic key through a Secret.

The overlay uses `claude-sonnet-5-6`, which costs $2 per million input tokens
and $10 per million output tokens ([pricing](https://platform.claude.com/docs/en/about-claude/pricing),
checked on December 27, 2026). Thinking tokens count as output, and Sonnet 5.6
does not let you turn thinking off. For a lower price, set
`config.model.default` to `claude-haiku-5-5`, from $0.10 and $0.50.

On an existing release, the default `bootstrap.overwrite: false` keeps the
PVC's `config.yaml`, so upgrading the overlay does not change a persisted
model. Run `hermes config set model.default claude-sonnet-5-6` in the Pod to
switch. Earlier versions of this overlay used `claude-sonnet-4-6`, which still
works. Anthropic will retire it
[no sooner than February 17, 2027](https://platform.claude.com/docs/en/about-claude/model-deprecations).

[Open Raw YAML](https://github.com/jyje/hermes-agent-helm/blob/main/charts/hermes-agent/values-anthropic.yaml)

## Complete overlay

```yaml title="charts/hermes-agent/values-anthropic.yaml"
--8<-- "charts/hermes-agent/values-anthropic.yaml"
```