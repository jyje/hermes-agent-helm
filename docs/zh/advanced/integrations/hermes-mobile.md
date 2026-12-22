---
title: 连接 Hermes Mobile
description: 将 Hermes Mobile 应用连接到运行在 Kubernetes 上的 Hermes gateway Webapp。
translation_source:
  path: docs/advanced/integrations/hermes-mobile.md
  commit: ad94bb4f892f236f1ebaf10c8cb3867241f4326b
---

# 连接 Hermes Mobile

[Hermes Mobile](https://github.com/NousResearch/hermes-agent/blob/v1.0.7/apps/docs/content/en/user-guide/mobile.md) 是 Nous Research 发布的 iOS 和 Android 应用。它连接 gateway 的
**Webapp**（9120 端口），而不是管理仪表板（9119 端口）。如果正在使用
`dashboard.enabled`，请先迁移到 Webapp。

每个能够登录的账号都以智能体所有者的身份操作：可以看到相同的对话和记忆，并运行相同的工具。
如需供多人使用，请为每个人单独安装一个 release。

## 1. 通过 HTTPS 发布 Webapp

应用需要一个**不带端口号**的 HTTPS 地址，例如 `https://webapp.example.com`。使用
[Ingress 或 HTTPRoute](listeners.md#webapp-behind-an-https-ingress) 在 443 端口终止 TLS。
切勿将 9120 端口的明文 HTTP 暴露到互联网。

将 `config.webapp.public_url` 设为该地址，`config.dashboard.trusted_proxies` 中只填写代理。
没有受信任的代理时，会话 Cookie 不会带 `Secure`。这两项也可以通过 Chart 的
[`webapp` 配置值](listeners.md#webapp-values)设置。

## 2. 选择登录方式

应用提供 **Browser** 和 **Password** 两种方式。

### Nous Portal OAuth（Browser，推荐）

在 [Portal 本地仪表板](https://portal.nousresearch.com/local-dashboards) 中为 `https://webapp.example.com/auth/callback` 创建
client ID（`agent:<instance_id>`）。将 `OPENAI_API_KEY`（或所用提供商的密钥）和
`HERMES_DASHBOARD_OAUTH_CLIENT_ID` 放入名为 `hermes-agent-webapp-oauth` 的 Secret，
替换主机名、Ingress 类、TLS Secret 和代理地址后安装
[`values-webapp-oauth.yaml`](https://github.com/jyje/hermes-agent-helm/blob/main/charts/hermes-agent/values-webapp-oauth.yaml)。

```bash
helm upgrade --install hermes-agent ./charts/hermes-agent \
  --namespace hermes-agent \
  -f charts/hermes-agent/values-webapp-oauth.yaml --wait
```

上游还支持在 Pod 内先运行 `hermes auth add nous`，再运行
`hermes webapp register --public-url https://webapp.example.com`。注册信息保存在
`HERMES_HOME` 中，因此需要 `persistence.enabled: true`；当 `bootstrap.overwrite: true` 时，
重启会替换 `config.yaml`，所以请在 values 中保留 `webapp.public_url`。本 Chart 未验证此方式。
推荐将 client ID 放在 Secret 中。

### 自托管 OIDC（Browser）

使用相同的回调 URL 注册一个 public PKCE 客户端，然后设置：

```yaml
config:
  dashboard:
    oauth:
      provider: self-hosted
      self_hosted:
        issuer: "https://auth.example.com/application/o/hermes/"
        client_id: "hermes-webapp"
```

Hermes 无法得知身份提供商允许多少个账号登录，而每个账号都是所有者。请在身份提供商中将该应用
限制为仅本人可用。Webapp 和应用的 OIDC 登录均未验证。

### 密码（仅限受信任的网络）

[`values-webapp-ingress.yaml`](https://github.com/jyje/hermes-agent-helm/blob/main/charts/hermes-agent/values-webapp-ingress.yaml) 配置一组用户名和密码。
上游不推荐这种方式，且不得暴露到公共互联网。请将
`HERMES_DASHBOARD_BASIC_AUTH_SECRET` 设为较长的随机值，否则每次重启应用都会退出登录。

## 3. 从手机访问

应用界面提示使用 Tailscale 的 `100.x` 地址，但 Pod 没有这样的地址。以下是常见的替代方案。
它们只是使用模式，不是 Chart 默认值，此处也未测试。

- **Tailscale Kubernetes operator：** 使用终止 HTTPS 的 `tailscale` 类 Ingress 发布
  Webapp Service，应用中填写 `https://<name>.<tailnet>.ts.net`。
- **Cloudflare Tunnel：** 将 `cloudflared` 作为独立的 Deployment 运行，使用 named tunnel
  转发到 `http://hermes-agent:9120`。将它的 Pod IP 或专用 CIDR 填入
  `config.dashboard.trusted_proxies`。不要在此路由前放置 Cloudflare Access，也不要使用
  quick tunnel。

在应用中选择 **Connect to a Self-Hosted Server**，再选择 **Direct**。Pod 没有运行 SSH
服务器，因此 **SSH** 方式不适用。

## 4. 推送通知

推送使用 `hermes-mobile-app-connector` 插件。

- 当 `security.allow_lazy_installs` 为 `true`（默认值）且 Pod 能访问插件目录和 PyPI 时，
  Hermes 会在首次启动时安装它。如果用 `networkPolicy` 限制 egress，请放行这两处，以及配对后
  Pod 要发送请求的推送中继。
- 手动安装：

    ```bash
    kubectl exec -n hermes-agent deploy/hermes-agent -- \
      hermes plugins install --enable hermes-mobile-app-connector
    kubectl rollout restart -n hermes-agent deploy/hermes-agent
    ```

- 配对数据保存在 `HERMES_HOME` 下，因此请保持 `persistence.enabled: true`。
- 然后在应用中打开 **Settings → Notifications**，在 **Instances** 下点选服务器，再选择
  **Set up notifications**。

## 验证

```bash
curl -s https://webapp.example.com/api/status
```

响应应包含 `"auth_required": true`，并在 `auth_providers` 中列出所选的提供商。

## 已验证的范围

在 kind 中使用 Hermes v1.0.7 和 TLS Ingress（ingress-nginx，自签名证书）进行了验证。

- **Nous Portal OAuth 示例：** Webapp 报告了 `nous` 提供商，拒绝了未登录的 API 调用，
  并带着配置的 client ID 和回调 URL 重定向到 Portal。client ID 为占位值，因此没有完成
  登录。connector 插件在重启后仍处于已安装并启用状态。
- **自托管 OIDC：** 仅确认 Hermes 能用占位 issuer 注册该提供商，未尝试登录。
- **密码示例：** 登录后设置了 `Secure`、`HttpOnly` Cookie，使用一次性 ticket 可打开
  `/api/ws` WebSocket，重启 Pod 后会话仍然有效。

HTTPRoute 此前已用 v1.0.3 验证（参见[公开监听器](listeners.md#webapp-behind-an-https-ingress)）。
尚未验证：完成 Portal 或 OIDC 登录、移动应用、推送通知、Tailscale 和 Cloudflare Tunnel。
