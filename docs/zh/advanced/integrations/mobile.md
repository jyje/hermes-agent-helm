---
title: 连接 Hermes Mobile
description: 通过 9120 端口的 gateway Webapp 将 Hermes Mobile 应用连接到发布，涵盖 HTTPS、登录和推送通知。
translation_source:
  path: docs/advanced/integrations/mobile.md
  commit: 47f345da7d402f667e51cffb8a0af2230462bafa
---

| 所需密钥 | Overlay |
| --- | --- |
| `OPENAI_API_KEY` 和一个登录提供商（见下文） | `values-mobile.yaml` |

**Hermes Mobile** 应用（iOS 和 Android，由 Nous Research 发布）连接到 gateway 的
**Webapp** 监听器（端口 `9120`），不使用 `9119` 端口的管理仪表板。应用的连接界面
也这样提示：
*"Prefer your Hermes gateway address (port 9120) over the old dashboard."*

本页基于 Hermes `v1.0.6` 检查。上游指南：
[Hermes Mobile](https://github.com/NousResearch/hermes-agent/blob/v1.0.6/apps/docs/content/en/user-guide/mobile.md)。

## 应用需要什么

| 需求 | Chart 如何提供 |
| --- | --- |
| 可从 Pod 外部访问的 Webapp 监听器 | `host: 0.0.0.0` 的 `config.webapp`，以及 `9120` 的 `service.ports` 条目 |
| 不带端口的 HTTPS 地址（例如 `https://hermes.example.com`） | 在 443 端口终止 TLS 并转发到 Service 端口 `9120` 的 Ingress 或 HTTPRoute |
| 登录提供商 | 通过 `extraEnvFrom` 从外部密钥注入的 `HERMES_DASHBOARD_*` 变量 |
| 重启后保留配对、推送密钥和连接器插件 | `persistence.enabled: true`（Chart 默认值） |
| 连接器插件和推送中继的出站 HTTPS | 默认 egress；参见[推送通知](#推送通知) |

不要以明文 HTTP 将 `9120` 端口暴露到互联网。监听器只提供 HTTP，因此 TLS 必须在
前面的 Ingress、Gateway 或隧道处终止。

## 1. 创建密钥

在发布所在的命名空间中创建 `hermes-agent-mobile-secrets`，写入模型提供商密钥和
**一个**登录提供商。

**Nous Portal OAuth（推荐）。** 这是应用的 **Browser** 登录方式。应用会检测到它并
自动选择 **Browser**。在 Nous Portal 中打开 `/local-dashboards`，为 Webapp 地址
创建客户端，并保存其 ID：

```bash
kubectl --namespace hermes-agent create secret generic hermes-agent-mobile-secrets \
  --from-literal=OPENAI_API_KEY='sk-...' \
  --from-literal=HERMES_DASHBOARD_OAUTH_CLIENT_ID='agent:<id>'
```

**用户名和密码。** 这是应用的 **Password** 登录方式。上游不建议在受信任网络或 VPN
之外使用。请设置签名密钥，使 Pod 重启后应用仍保持登录：

```bash
kubectl --namespace hermes-agent create secret generic hermes-agent-mobile-secrets \
  --from-literal=OPENAI_API_KEY='sk-...' \
  --from-literal=HERMES_DASHBOARD_BASIC_AUTH_USERNAME='admin' \
  --from-literal=HERMES_DASHBOARD_BASIC_AUTH_PASSWORD='<强密码>' \
  --from-literal=HERMES_DASHBOARD_BASIC_AUTH_SECRET="$(openssl rand -base64 32)"
```

自托管 OIDC（`HERMES_DASHBOARD_OIDC_*`）和部署会话令牌
（`HERMES_DASHBOARD_SESSION_TOKEN`）也适用于 Webapp。参见
[Webapp Authentication](https://github.com/NousResearch/hermes-agent/blob/v1.0.6/apps/docs/content/en/user-guide/features/webapp-auth.md)。
所有登录的人都以智能体所有者的身份操作。请为每个人单独部署一个发布。

## 2. 安装

复制 `values-mobile.yaml`，然后替换主机名、Ingress class、TLS 密钥和
`config.dashboard.trusted_proxies`。填写 Ingress 控制器 Pod 的 IP，或仅供这些 Pod
使用的 CIDR。不要信任共享的 Pod CIDR。没有受信任的代理时，TLS 之后的登录 Cookie
不会带 `Secure` 标记。

```bash
helm upgrade --install hermes-agent ./charts/hermes-agent \
  --namespace hermes-agent \
  -f my-values-mobile.yaml --wait
```

`helm --wait` 不会检查 Webapp。请自行检查：

```bash
kubectl --namespace hermes-agent exec deploy/hermes-agent -- hermes webapp --status
curl -s https://hermes.example.com/api/status
```

`webapp --status` 输出 Pod 内部视角的 `Serving at http://127.0.0.1:9120`。
`/api/status` 应显示 `"auth_required": true`，且 `auth_providers` 中包含你配置的
提供商，例如 `["nous"]` 或 `["basic"]`。如果 Webapp 没有启动，gateway 日志会说明
原因，通常是缺少登录提供商。

对于 `bootstrap.overwrite: false` 的现有发布，新的 `webapp` 设置不会替换已持久化的
`config.yaml`。请在 Pod 中用 `hermes config set webapp.…` 设置，或重新播种一次，
然后重启。

## 3. 连接应用

1. 从 App Store 或 Google Play 安装 **Hermes Agent by Nous Research**。
2. 选择 **Connect to a Self-Hosted Server**，然后选择 **Direct**。
3. 输入 `https://hermes.example.com`，**不带端口**。TLS 在 Ingress 的 443 端口终止。
4. 选择与密钥对应的 **Method**（Nous Portal 选 **Browser**，用户名和密码选
   **Password**），然后点击 **Connect**。

**SSH** 模式不适用：Pod 中没有 SSH 服务器。

## 推送通知

推送通过 `hermes-mobile-app-connector` 插件完成。当 `security.allow_lazy_installs`
为 true（默认）且 Pod 能访问插件目录（`hermes-agent.nousresearch.com`）和 GitHub 时，
Hermes 会在首次启动时安装它。请检查安装情况；如果首次启动时 Pod 没有网络，请手动安装：

```bash
kubectl --namespace hermes-agent exec deploy/hermes-agent -- hermes plugins list
kubectl --namespace hermes-agent exec deploy/hermes-agent -- \
  hermes plugins install hermes-mobile-app-connector
kubectl --namespace hermes-agent exec deploy/hermes-agent -- \
  hermes plugins enable hermes-mobile-app-connector
```

然后在应用中打开 **Settings → Notifications**，点击你的服务器，再点击
**Set up notifications**。应用在配对时发送推送中继地址，之后 Pod 通过 HTTPS 向该
中继发送 POST 请求。启用 `networkPolicy.enabled` 时，默认策略允许公网 egress。
如果你用 `extraEgress` 收窄了 egress，请放行插件目录、GitHub 和中继。

配对信息、预览密钥和请求队列保存在 `HERMES_HOME/plugin-data/` 下，插件保存在
`HERMES_HOME/plugins/` 下。如果不开启持久化，每次重启后都需要重新配对。

## 访问 Pod 的其他方式

应用中关于 Tailscale `100.x` 地址的提示针对的是 tailnet 中的电脑。Pod 没有 tailnet
地址，请改用以下方式之一。这些是使用模式，不是 Chart 设置：

- **Tailscale Kubernetes operator。** 用 operator 的 Ingress class
  （`className: tailscale`）代替 `nginx`。保持手机上的 Tailscale 应用处于连接状态。
- **Cloudflare Tunnel。** 在集群中运行 `cloudflared`，将主机名路由到
  `http://hermes-agent.<namespace>.svc:9120`。把 `cloudflared` 的 Pod IP 加入
  `config.dashboard.trusted_proxies`。使用命名隧道，不要在该路由前放置 Cloudflare
  Access：应用需要使用 Webapp 自身的登录。
- **Gateway API。** 用 [HTTPRoute](httproute.md) 代替 Ingress，把主机名路由到
  `9120` 端口。

## 故障排查

- **应用无法连接。** 在手机浏览器中打开 `https://<host>/api/status`。返回 502 表示
  Webapp 没有运行，请查看 gateway 日志。证书错误表示 TLS 密钥不包含该主机名。
- **登录后重启又被登出。** 使用 `basic` 时，请设置 `HERMES_DASHBOARD_BASIC_AUTH_SECRET`。
- **聊天始终无法连接。** Ingress 必须原样转发 `/api/ws` 上的 WebSocket 升级请求，
  不能改写路径。
- **通知设置失败。** 用 `hermes plugins list` 确认 `hermes-mobile-app-connector`
  已安装并启用，然后重试。

## 已检查的内容

在 Hermes `v1.0.6` 上，使用本 Chart 渲染的配置，并在已列入 `trusted_proxies` 的
TLS 反向代理之后检查：

- `/api/status` 返回 `auth_required: true`，根据密钥显示 `["basic"]` 或 `["nous"]`，
  以及应用使用的 `native_pkce` 流程。
- 未登录的 API 和插件请求被拒绝。密码登录设置了 `Secure`、`HttpOnly` 会话 Cookie，
  错误密码返回 `401`。
- 登录后 `/api/ws` 的 WebSocket 升级成功。
- `hermes-mobile-app-connector` 2.0.3 已安装，在 Webapp 上挂载了路由并报告 `ready`。
- 会话和插件在重启后仍然保留。

此处未检查：真实手机登录、完整的 Nous Portal OAuth 流程，以及经由中继的推送投递。
