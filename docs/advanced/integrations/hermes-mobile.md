---
title: Connect Hermes Mobile
description: Connect the Hermes Mobile app to the Hermes gateway Webapp running on Kubernetes.
---

# Connect Hermes Mobile

[Hermes Mobile](https://github.com/NousResearch/hermes-agent/blob/v1.0.7/apps/docs/content/en/user-guide/mobile.md)
is the iOS and Android app published by Nous Research. It connects to the
gateway **Webapp** on port 9120, not to the management dashboard on port 9119.
If you use `dashboard.enabled`, move to the Webapp first.

Every account that can sign in acts as the owner of the agent: it sees the same
chats and memory and can run the same tools. For several people, install one
release per person.

## 1. Publish the Webapp over HTTPS

The app needs an HTTPS address **without a port number**, such as
`https://webapp.example.com`. Terminate TLS on port 443 with an
[Ingress or HTTPRoute](listeners.md#webapp-behind-an-https-ingress). Never
expose plain HTTP on port 9120 to the internet.

Set `config.webapp.public_url` to that address, and list only the proxy in
`config.dashboard.trusted_proxies`. Without a trusted proxy the session cookies
are not marked `Secure`. The chart can fill in both from its
[`webapp` values](listeners.md#webapp-values).

## 2. Choose a sign-in method

The app offers **Browser** and **Password**.

### Nous Portal OAuth (Browser, recommended)

Create a client ID (`agent:<instance_id>`) at
[Portal local dashboards](https://portal.nousresearch.com/local-dashboards) for
`https://webapp.example.com/auth/callback`. Put `OPENAI_API_KEY` (or your
provider key) and `HERMES_DASHBOARD_OAUTH_CLIENT_ID` in a Secret named
`hermes-agent-webapp-oauth`, then install
[`values-webapp-oauth.yaml`](https://github.com/jyje/hermes-agent-helm/blob/main/charts/hermes-agent/values-webapp-oauth.yaml)
after replacing the hostname, Ingress class, TLS Secret and proxy address.

```bash
helm upgrade --install hermes-agent ./charts/hermes-agent \
  --namespace hermes-agent \
  -f charts/hermes-agent/values-webapp-oauth.yaml --wait
```

Upstream also offers `hermes auth add nous` followed by
`hermes webapp register --public-url https://webapp.example.com`, run inside the
Pod. It stores the registration in `HERMES_HOME`, so it needs
`persistence.enabled: true`, and with `bootstrap.overwrite: true` a restart
replaces `config.yaml`, so keep `webapp.public_url` in your values. This chart
has not tested that path. Prefer the client ID in a Secret.

### Self-hosted OIDC (Browser)

Register a public PKCE client with the same callback URL, then set:

```yaml
config:
  dashboard:
    oauth:
      provider: self-hosted
      self_hosted:
        issuer: "https://auth.example.com/application/o/hermes/"
        client_id: "hermes-webapp"
```

Hermes cannot tell how many accounts your identity provider lets in, and each
one is an owner. Restrict the application to yourself in the identity provider.
This chart has not tested an OIDC sign-in with the Webapp or the app.

### Password (trusted network only)

[`values-webapp-ingress.yaml`](https://github.com/jyje/hermes-agent-helm/blob/main/charts/hermes-agent/values-webapp-ingress.yaml)
configures a single username and password. Upstream discourages this, and it
must not face the public internet. Set `HERMES_DASHBOARD_BASIC_AUTH_SECRET` to
a long random value, or every restart signs the app out.

## 3. Reach it from your phone

The app's screen suggests a Tailscale `100.x` address. A Pod has none. These are
common alternatives. They are usage patterns, not chart defaults, and were not
tested here.

- **Tailscale Kubernetes operator:** publish the Webapp Service with a
  `tailscale` class Ingress, which terminates HTTPS. The app then uses the
  `https://<name>.<tailnet>.ts.net` address.
- **Cloudflare Tunnel:** run `cloudflared` as its own Deployment with a named
  tunnel routing to `http://hermes-agent:9120`. Put its Pod IPs, or a CIDR used
  only by it, in `config.dashboard.trusted_proxies`. Do not put Cloudflare
  Access in front of this route, and do not use a quick tunnel.

In the app, choose **Connect to a Self-Hosted Server**, then **Direct**. **SSH**
does not apply, because the Pod runs no SSH server.

## 4. Push notifications

Push uses the `hermes-mobile-app-connector` plugin.

- Hermes installs it at first start when `security.allow_lazy_installs` is
  `true` (the default) and the Pod can reach the plugin catalog and PyPI. If you
  restrict egress with `networkPolicy`, keep those reachable, and also the push
  relay that the Pod posts to after pairing.
- To install it by hand:

    ```bash
    kubectl exec -n hermes-agent deploy/hermes-agent -- \
      hermes plugins install --enable hermes-mobile-app-connector
    kubectl rollout restart -n hermes-agent deploy/hermes-agent
    ```

- Pairing data lives under `HERMES_HOME`, so keep `persistence.enabled: true`.
- Then, in the app, open **Settings → Notifications**, tap your server under
  **Instances** and choose **Set up notifications**.

## Check it

```bash
curl -s https://webapp.example.com/api/status
```

The response should show `"auth_required": true` and the provider you chose in
`auth_providers`.

## What has been checked

In kind with Hermes v1.0.7 and a TLS Ingress (ingress-nginx, self-signed
certificate):

- **Nous Portal OAuth example:** the Webapp reported the `nous` provider,
  refused signed-out API calls, and redirected to Portal with the configured
  client ID and callback URL. The client ID was a dummy, so no sign-in was
  completed. The connector plugin was installed and enabled, also after a
  restart.
- **Self-hosted OIDC:** Hermes registered the provider for a placeholder
  issuer. No sign-in was tried.
- **Password example:** sign-in set `Secure`, `HttpOnly` cookies, the
  `/api/ws` WebSocket opened with a one-time ticket, and the session survived a
  Pod restart.

HTTPRoute was checked earlier with v1.0.3 (see
[Public listeners](listeners.md#webapp-behind-an-https-ingress)). A completed
Portal or OIDC sign-in, the mobile app, push notifications, Tailscale and
Cloudflare Tunnel have not been checked.
