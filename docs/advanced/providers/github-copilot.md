---
title: GitHub Copilot
description: Complete GitHub Copilot device login through Discord or Telegram.
---

| Required secret | Overlay |
| --- | --- |
| `DISCORD_BOT_TOKEN` | `values-github-copilot.yaml` |
| `TELEGRAM_BOT_TOKEN`, with `auth.deviceFlow.notify: telegram` | `values-github-copilot.yaml` plus the override below |

## When to use it

A Discord or Telegram bot, GitHub Copilot access, and persistent storage are required so login tokens can be reused.

In Hermes v0.23.0, the `copilot` provider moved to the
[GitHub Copilot Labs plugin](https://github.com/NousResearch/hermes-labs-plugins/pull/34).
Hermes installs it automatically for profiles that select Copilot. If you
restrict outbound traffic, allow the plugin catalog and its GitHub source
to be reached on first startup, in addition to the Copilot API.

Keep `config.model.provider: copilot`. The chart's device login still writes
`COPILOT_GITHUB_TOKEN` to the Hermes volume, and the plugin still reads that key.
A login stored only by the GitHub or Copilot CLI on another machine is not
available to the plugin. Use the chart's device login in that case.

## Install

```bash
helm upgrade --install hermes-agent ./charts/hermes-agent \
  --namespace hermes-agent --create-namespace \
  -f charts/hermes-agent/values-github-copilot.yaml \
  --set-string env.DISCORD_BOT_TOKEN='<real-value>' --wait
```

When an example requires more than one credential, pass every listed value with `--set-string` or use `extraEnvFrom` to reference an existing Secret.

## Adapt before deploying

Approve the device code from the initial pod logs or Discord prompt in GitHub.

## Model

The overlay uses `mai-code-2-flash` (MAI Code 2 Flash). On 2026-11-29, with
Hermes `v0.23.5` and a Copilot Pro account, it answered a chat turn and ran a
terminal tool call. No other model was called. It was not checked on Copilot
Free.

The same account's model list returned 55 entries, 16 of them in the Hermes
model picker. A selection, with list prices in USD per million input / output
tokens before any promotion:

| Model ID | Category | Price | Listed for Free |
| --- | --- | --- | --- |
| `mai-code-2-flash` | lightweight | 0.10 / 0.50 | yes |
| `gpt-6-luna` | lightweight | 0.10 / 0.50 | yes |
| `claude-haiku-5.5` | lightweight | 0.10 / 0.50 | no |
| `mai-code-2` | powerful | 1.00 / 5.00 | no |
| `gemini-3.8-flash` | versatile | 0.75 / 3.75 | no |
| `claude-sonnet-5.5` | versatile | 2.00 / 10.00 | no |

"Listed for Free" is what the catalog reports, not a test result, and a catalog
entry does not guarantee that a call succeeds. `gpt-4o`, the earlier example
model, is no longer in the picker for this Pro account. On Copilot Free it
answered with Hermes `v0.23.2` on 2026-11-18 (see [#447](https://github.com/jyje/hermes-agent-helm/issues/447)).

To change the model, set `config.model.default`. On an existing release, the
default `bootstrap.overwrite: false` keeps the PVC's `config.yaml`, so
upgrading the overlay does not change a persisted model. Update it through
Hermes or by editing that file.

## Later starts

The token is stored in `HERMES_HOME/.env` on the persistent volume. On a later
start the init container checks it against `https://api.github.com/user` and
skips the login when it still works. If the validation endpoint returns HTTP 401
or 403, the init container starts a new device login. The check does not depend
on your Copilot plan. Chart versions up to 1.18.0 checked
`copilot_internal/v2/token` instead, which answered 403 for
a valid token on a Copilot Free account and asked for a new code on every
restart ([#349](https://github.com/jyje/hermes-agent-helm/issues/349)). If you
override `validateUrl`, use an endpoint that returns 200 for a usable token and
reserves 401 or 403 for cases that require signing in again.

## Telegram instead of Discord

Set `auth.deviceFlow.notify: telegram` and give the release the Telegram bot
token and home channel (`TELEGRAM_BOT_TOKEN`, `TELEGRAM_HOME_CHANNEL`, and
`TELEGRAM_ALLOWED_USERS`) in place of the Discord ones. The code then arrives in
the Telegram chat, and `readyNotify.enabled: true` posts a line there when the
agent is up. An earlier live check on a Copilot Free account completed the login, posted
the ready message, and answered with `gpt-4o`. Which models work follows your
GitHub plan.

[Open Raw YAML](https://github.com/jyje/hermes-agent-helm/blob/main/charts/hermes-agent/values-github-copilot.yaml)

## Complete overlay

```yaml title="charts/hermes-agent/values-github-copilot.yaml"
--8<-- "charts/hermes-agent/values-github-copilot.yaml"
```
