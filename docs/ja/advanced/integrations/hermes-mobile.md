---
title: Hermes Mobile を接続する
description: Kubernetes で動作する Hermes gateway の Webapp に Hermes Mobile アプリを接続します。
translation_source:
  path: docs/advanced/integrations/hermes-mobile.md
  commit: ad94bb4f892f236f1ebaf10c8cb3867241f4326b
---

# Hermes Mobile を接続する

[Hermes Mobile](https://github.com/NousResearch/hermes-agent/blob/v1.0.7/apps/docs/content/en/user-guide/mobile.md) は Nous Research が公開している iOS / Android アプリです。管理
ダッシュボード（9119 番ポート）ではなく、gateway の **Webapp**（9120 番ポート）に接続します。
`dashboard.enabled` を使っている場合は、先に Webapp へ移行してください。

サインインできるアカウントはすべてエージェントの所有者として動作します。同じチャットと
メモリを参照し、同じツールを実行できます。複数人で使う場合は、1 人につき 1 つのリリースを
インストールしてください。

## 1. Webapp を HTTPS で公開する

アプリには、`https://webapp.example.com` のような**ポート番号のない** HTTPS アドレスが必要です。
[Ingress または HTTPRoute](listeners.md#webapp-behind-an-https-ingress) を使い、443 番ポートで
TLS を終端してください。9120 番ポートの平文 HTTP をインターネットに公開しないでください。

`config.webapp.public_url` にそのアドレスを設定し、`config.dashboard.trusted_proxies` には
プロキシだけを指定します。信頼できるプロキシがないと、セッション Cookie に `Secure` が付きません。
どちらもチャートの [`webapp` の値](listeners.md#webapp-values) で設定できます。

## 2. サインイン方式を選ぶ

アプリでは **Browser** と **Password** を選べます。

### Nous Portal OAuth（Browser、推奨）

[Portal のローカルダッシュボード](https://portal.nousresearch.com/local-dashboards) で
`https://webapp.example.com/auth/callback` 用の client ID（`agent:<instance_id>`）を作成します。
`OPENAI_API_KEY`（または利用するプロバイダーのキー）と `HERMES_DASHBOARD_OAUTH_CLIENT_ID` を
`hermes-agent-webapp-oauth` という Secret に入れ、ホスト名、Ingress クラス、TLS Secret、
プロキシアドレスを置き換えた
[`values-webapp-oauth.yaml`](https://github.com/jyje/hermes-agent-helm/blob/main/charts/hermes-agent/values-webapp-oauth.yaml) をインストールします。

```bash
helm upgrade --install hermes-agent ./charts/hermes-agent \
  --namespace hermes-agent \
  -f charts/hermes-agent/values-webapp-oauth.yaml --wait
```

アップストリームには、Pod 内で `hermes auth add nous` を実行してから
`hermes webapp register --public-url https://webapp.example.com` を実行する方法もあります。
登録情報は `HERMES_HOME` に保存されるため `persistence.enabled: true` が必要です。
`bootstrap.overwrite: true` では再起動時に `config.yaml` が置き換わるので、
`webapp.public_url` は values に残してください。このチャートではこの経路を検証していません。
client ID を Secret に入れる方法を推奨します。

### セルフホスト OIDC（Browser）

同じコールバック URL で public PKCE クライアントを登録し、次を設定します。

```yaml
config:
  dashboard:
    oauth:
      provider: self-hosted
      self_hosted:
        issuer: "https://auth.example.com/application/o/hermes/"
        client_id: "hermes-webapp"
```

ID プロバイダーが何アカウントを許可するかを Hermes は判断できず、許可されたアカウントは
すべて所有者になります。ID プロバイダー側でアプリケーションを自分だけに制限してください。
OIDC でのサインインは、Webapp とアプリのいずれでも検証していません。

### パスワード（信頼できるネットワーク専用）

[`values-webapp-ingress.yaml`](https://github.com/jyje/hermes-agent-helm/blob/main/charts/hermes-agent/values-webapp-ingress.yaml) は、ユーザー名とパスワードを
1 組設定します。アップストリームはこの方式を推奨しておらず、インターネットに公開してはいけません。
`HERMES_DASHBOARD_BASIC_AUTH_SECRET` には長いランダムな値を設定してください。設定しないと、
再起動のたびにアプリからサインアウトされます。

## 3. スマートフォンから接続する

アプリの画面では Tailscale の `100.x` アドレスが案内されますが、Pod にはそのアドレスがありません。
以下はよく使われる代替手段です。利用パターンであってチャートの既定値ではなく、ここでは
検証していません。

- **Tailscale Kubernetes operator:** HTTPS を終端する `tailscale` クラスの Ingress で
  Webapp の Service を公開します。アプリには `https://<name>.<tailnet>.ts.net` を入力します。
- **Cloudflare Tunnel:** `cloudflared` を別の Deployment として実行し、named tunnel を
  `http://hermes-agent:9120` に向けます。その Pod の IP、または専用の CIDR を
  `config.dashboard.trusted_proxies` に指定してください。この経路の前に Cloudflare Access を
  置かず、quick tunnel も使わないでください。

アプリで **Connect to a Self-Hosted Server** を選び、**Direct** を選択します。Pod では SSH
サーバーが動いていないため、**SSH** は使えません。

## 4. プッシュ通知

プッシュ通知には `hermes-mobile-app-connector` プラグインを使います。

- `security.allow_lazy_installs` が `true`（既定値）で、Pod がプラグインカタログと PyPI に
  到達できる場合、Hermes は初回起動時にインストールします。`networkPolicy` で egress を
  制限する場合は、この 2 つと、ペアリング後に Pod が送信するプッシュリレーを許可してください。
- 手動でインストールするには:

    ```bash
    kubectl exec -n hermes-agent deploy/hermes-agent -- \
      hermes plugins install --enable hermes-mobile-app-connector
    kubectl rollout restart -n hermes-agent deploy/hermes-agent
    ```

- ペアリングデータは `HERMES_HOME` に保存されるため、`persistence.enabled: true` を維持してください。
- その後、アプリで **Settings → Notifications** を開き、**Instances** でサーバーを選んでから
  **Set up notifications** を選びます。

## 確認する

```bash
curl -s https://webapp.example.com/api/status
```

応答に `"auth_required": true` が含まれ、`auth_providers` に選んだプロバイダーが表示されます。

## 検証した範囲

kind 上で Hermes v1.0.7 と TLS Ingress（ingress-nginx、自己署名証明書）を使って確認しました。

- **Nous Portal OAuth の例:** Webapp は `nous` プロバイダーを報告し、サインインしていない
  API 呼び出しを拒否し、設定した client ID とコールバック URL を付けて Portal へ
  リダイレクトしました。client ID はダミー値のため、サインインは完了していません。
  connector プラグインは、再起動後もインストール済みで有効でした。
- **セルフホスト OIDC:** 仮の issuer で Hermes がプロバイダーを登録するところまで
  確認しました。サインインは試していません。
- **パスワードの例:** サインインで `Secure`、`HttpOnly` の Cookie が設定され、使い捨ての
  ticket で `/api/ws` の WebSocket が開き、Pod を再起動してもセッションが維持されました。

HTTPRoute は以前に v1.0.3 で確認しています（[公開リスナー](listeners.md#webapp-behind-an-https-ingress)
を参照）。Portal や OIDC のサインイン完了、モバイルアプリ、プッシュ通知、Tailscale、
Cloudflare Tunnel は確認していません。
