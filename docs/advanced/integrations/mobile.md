---
title: Connect Hermes Mobile
description: Connect the Hermes Mobile app to a release through the gateway Webapp on port 9120, with HTTPS, sign-in, and push notifications.
---

| Required secret | Overlay |
| --- | --- |
| `OPENAI_API_KEY` and one sign-in provider (see below) | `values-mobile.yaml` |

The **Hermes Mobile** app (iOS and Android, published by Nous Research)
connects to the gateway's **Webapp** listener, port `9120`. It does not use the
management dashboard on port `9119`. The app's Connect screen says the same:
*"Prefer your Hermes gateway address (port 9120) over the old dashboard."*

This page was checked against Hermes `v1.0.6`. Upstream guide:
[Hermes Mobile](https://github.com/NousResearch/hermes-agent/blob/v1.0.6/apps/docs/content/en/user-guide/mobile.md).

## What the app needs

| Need | How the chart provides it |
| --- | --- |
| The Webapp listener, reachable from outside the Pod | `config.webapp` with `host: 0.0.0.0`, and a `service.ports` entry for `9120` |
| An HTTPS address with no port, for example `https://hermes.example.com` | Ingress or HTTPRoute with TLS on port 443, routed to Service port `9120` |
| A sign-in provider | `HERMES_DASHBOARD_*` variables from an external Secret through `extraEnvFrom` |
| Pairing, push keys and the connector plugin kept across restarts | `persistence.enabled: true` (the chart default) |
| Outbound HTTPS for the connector plugin and push relay | Default egress; see [Push notifications](#push-notifications) |

Never expose port `9120` as plain HTTP to the internet. The listener speaks
HTTP, so TLS must end at the Ingress, a Gateway, or a tunnel in front of it.

## 1. Create the Secret

Create `hermes-agent-mobile-secrets` in the release namespace with your model
provider key and **one** sign-in provider.

**Nous Portal OAuth (recommended).** This is the app's **Browser** sign-in.
The app detects it and selects **Browser** for you. In Nous Portal, open
`/local-dashboards`, create a client for your Webapp address, and store its ID:

```bash
kubectl --namespace hermes-agent create secret generic hermes-agent-mobile-secrets \
  --from-literal=OPENAI_API_KEY='sk-...' \
  --from-literal=HERMES_DASHBOARD_OAUTH_CLIENT_ID='agent:<id>'
```

**Username and password.** This is the app's **Password** sign-in. Upstream
discourages it outside a trusted network or VPN. Set a signing secret so the
app stays signed in when the Pod restarts:

```bash
kubectl --namespace hermes-agent create secret generic hermes-agent-mobile-secrets \
  --from-literal=OPENAI_API_KEY='sk-...' \
  --from-literal=HERMES_DASHBOARD_BASIC_AUTH_USERNAME='admin' \
  --from-literal=HERMES_DASHBOARD_BASIC_AUTH_PASSWORD='<strong password>' \
  --from-literal=HERMES_DASHBOARD_BASIC_AUTH_SECRET="$(openssl rand -base64 32)"
```

Self-hosted OIDC (`HERMES_DASHBOARD_OIDC_*`) and a deployment session token
(`HERMES_DASHBOARD_SESSION_TOKEN`) also work for the Webapp. See
[Webapp Authentication](https://github.com/NousResearch/hermes-agent/blob/v1.0.6/apps/docs/content/en/user-guide/features/webapp-auth.md).
Everyone who signs in acts as the agent's owner. Give each person their own
release.

## 2. Install

Copy `values-mobile.yaml`, then replace the hostname, Ingress class, TLS
Secret and `config.dashboard.trusted_proxies`. List the Ingress controller's
Pod IPs or a CIDR used only by those Pods. Do not trust a shared Pod CIDR.
Without a trusted proxy, sign-in cookies are not marked `Secure` behind TLS.

```bash
helm upgrade --install hermes-agent ./charts/hermes-agent \
  --namespace hermes-agent \
  -f my-values-mobile.yaml --wait
```

`helm --wait` does not check the Webapp. Check it yourself:

```bash
kubectl --namespace hermes-agent exec deploy/hermes-agent -- hermes webapp --status
curl -s https://hermes.example.com/api/status
```

`webapp --status` prints `Serving at http://127.0.0.1:9120`, the Pod's own
view. `/api/status` must show `"auth_required": true` and your provider in
`auth_providers`, for example `["nous"]` or `["basic"]`. If the Webapp is not
served, the gateway log names the reason, usually a missing sign-in provider.

For an existing release with `bootstrap.overwrite: false`, the new `webapp`
settings do not replace the persisted `config.yaml`. Set them with
`hermes config set webapp.…` in the Pod, or re-seed once, then restart.

## 3. Connect the app

1. Install **Hermes Agent by Nous Research** from the App Store or Google Play.
2. Choose **Connect to a Self-Hosted Server**, then **Direct**.
3. Enter `https://hermes.example.com` with **no port**. TLS ends on port 443
   at the Ingress.
4. Pick the **Method** that matches your Secret (**Browser** for Nous Portal,
   **Password** for username and password) and tap **Connect**.

**SSH** mode does not apply: the Pod runs no SSH server.

## Push notifications

Push goes through the `hermes-mobile-app-connector` plugin. Hermes installs it
on first start when `security.allow_lazy_installs` is true (the default) and
the Pod can reach the plugin catalog (`hermes-agent.nousresearch.com`) and
GitHub. Check it, and install it by hand if the Pod had no network at first
start:

```bash
kubectl --namespace hermes-agent exec deploy/hermes-agent -- hermes plugins list
kubectl --namespace hermes-agent exec deploy/hermes-agent -- \
  hermes plugins install hermes-mobile-app-connector
kubectl --namespace hermes-agent exec deploy/hermes-agent -- \
  hermes plugins enable hermes-mobile-app-connector
```

Then, in the app, open **Settings → Notifications**, tap your server and
**Set up notifications**. The app sends the push relay address during
pairing; the Pod then POSTs to that relay over HTTPS. With
`networkPolicy.enabled`, the default policy allows public egress. If you
narrowed egress with `extraEgress`, allow the catalog, GitHub and the relay.

The pairing, preview key and request queue are stored under
`HERMES_HOME/plugin-data/`, and the plugin under `HERMES_HOME/plugins/`. Keep
persistence on, or you must pair again after every restart.

## Other ways to reach the Pod

The app's hint about a Tailscale `100.x` address is for a computer on your
tailnet. A Pod has no tailnet address, so use one of these instead. They are
usage patterns, not chart settings:

- **Tailscale Kubernetes operator.** Use its Ingress class (`className:
  tailscale`) in place of `nginx`. Keep the phone's Tailscale app connected.
- **Cloudflare Tunnel.** Run `cloudflared` in the cluster and route the
  hostname to `http://hermes-agent.<namespace>.svc:9120`. Add the
  `cloudflared` Pod IPs to `config.dashboard.trusted_proxies`. Use a named
  tunnel, and do not put Cloudflare Access in front of the route: the app
  needs the Webapp's own sign-in.
- **Gateway API.** Route the hostname to port `9120` with an
  [HTTPRoute](httproute.md) instead of an Ingress.

## Troubleshooting

- **The app cannot connect.** Open `https://<host>/api/status` in the
  phone's browser. A 502 means the Webapp is not running: read the gateway
  log. A certificate error means the TLS Secret does not cover the host.
- **Signed in, then signed out after a restart.** With `basic`, set
  `HERMES_DASHBOARD_BASIC_AUTH_SECRET`.
- **Chat never connects.** The Ingress must forward WebSocket upgrades on
  `/api/ws` without rewriting the path.
- **Notification setup fails.** Check `hermes plugins list` for
  `hermes-mobile-app-connector` (installed and enabled), then try again.

## What was checked

On Hermes `v1.0.6`, with this chart's rendered config, behind a TLS reverse
proxy listed in `trusted_proxies`:

- `/api/status` reported `auth_required: true`, with `["basic"]` or
  `["nous"]` depending on the Secret, and the `native_pkce` flow the app uses.
- Signed-out API and plugin requests were refused. Password sign-in set
  `Secure`, `HttpOnly` session cookies, and a wrong password got `401`.
- A WebSocket on `/api/ws` upgraded after sign-in.
- `hermes-mobile-app-connector` 2.0.3 installed, mounted its routes on the
  Webapp and reported `ready`.
- The session and the plugin survived a restart.

Not checked here: a real phone signing in, Nous Portal OAuth end to end,
and push delivery through the relay.
