---
title: Hermes Mobile の接続
description: ポート 9120 の gateway Webapp を通じて Hermes Mobile アプリをリリースに接続します。HTTPS、サインイン、プッシュ通知を扱います。
translation_source:
  path: docs/advanced/integrations/mobile.md
  commit: 47f345da7d402f667e51cffb8a0af2230462bafa
---

| 必要な Secret | Overlay |
| --- | --- |
| `OPENAI_API_KEY` とサインインプロバイダー 1 つ (下記参照) | `values-mobile.yaml` |

**Hermes Mobile** アプリ (iOS、Android、Nous Research 公開) は gateway の
**Webapp** リスナー (ポート `9120`) に接続します。ポート `9119` の管理ダッシュボードは
使いません。アプリの接続画面にも同じ案内があります:
*"Prefer your Hermes gateway address (port 9120) over the old dashboard."*

このページは Hermes `v1.0.6` で確認しました。アップストリームのガイド:
[Hermes Mobile](https://github.com/NousResearch/hermes-agent/blob/v1.0.6/apps/docs/content/en/user-guide/mobile.md)。

## アプリに必要なもの

| 必要なもの | チャートでの提供方法 |
| --- | --- |
| Pod の外から届く Webapp リスナー | `host: 0.0.0.0` の `config.webapp` と、`9120` 用の `service.ports` エントリー |
| ポートなしの HTTPS アドレス (例: `https://hermes.example.com`) | 443 ポートで TLS を終端し、Service ポート `9120` に送る Ingress または HTTPRoute |
| サインインプロバイダー | `extraEnvFrom` で外部 Secret から渡す `HERMES_DASHBOARD_*` 変数 |
| 再起動後も残るペアリング、プッシュ鍵、コネクタープラグイン | `persistence.enabled: true` (チャートのデフォルト) |
| コネクタープラグインとプッシュリレーへの送信 HTTPS | デフォルトの egress。[プッシュ通知](#プッシュ通知)を参照 |

ポート `9120` を平文 HTTP でインターネットに公開しないでください。リスナーは
HTTP で動作するため、TLS は前段の Ingress、Gateway、またはトンネルで終端する
必要があります。

## 1. Secret を作成する

リリースの名前空間に `hermes-agent-mobile-secrets` を作成し、モデルプロバイダーの
キーとサインインプロバイダーを **1 つ** 入れます。

**Nous Portal OAuth (推奨)。** アプリの **Browser** サインインです。アプリが
これを検出し、**Browser** を自動で選びます。Nous Portal で `/local-dashboards` を
開き、Webapp のアドレス用のクライアントを作成して、その ID を保存します:

```bash
kubectl --namespace hermes-agent create secret generic hermes-agent-mobile-secrets \
  --from-literal=OPENAI_API_KEY='sk-...' \
  --from-literal=HERMES_DASHBOARD_OAUTH_CLIENT_ID='agent:<id>'
```

**ユーザー名とパスワード。** アプリの **Password** サインインです。アップストリームは
信頼できるネットワークや VPN の外では推奨していません。Pod が再起動しても
アプリのサインインが続くよう、署名用 secret を設定してください:

```bash
kubectl --namespace hermes-agent create secret generic hermes-agent-mobile-secrets \
  --from-literal=OPENAI_API_KEY='sk-...' \
  --from-literal=HERMES_DASHBOARD_BASIC_AUTH_USERNAME='admin' \
  --from-literal=HERMES_DASHBOARD_BASIC_AUTH_PASSWORD='<強力なパスワード>' \
  --from-literal=HERMES_DASHBOARD_BASIC_AUTH_SECRET="$(openssl rand -base64 32)"
```

セルフホスト OIDC (`HERMES_DASHBOARD_OIDC_*`) とデプロイ用セッショントークン
(`HERMES_DASHBOARD_SESSION_TOKEN`) も Webapp で使えます。
[Webapp Authentication](https://github.com/NousResearch/hermes-agent/blob/v1.0.6/apps/docs/content/en/user-guide/features/webapp-auth.md)
を参照してください。サインインした人は全員エージェントの所有者として動作します。
人ごとに別のリリースを用意してください。

## 2. インストール

`values-mobile.yaml` をコピーし、ホスト名、Ingress class、TLS Secret、
`config.dashboard.trusted_proxies` を置き換えます。Ingress コントローラー Pod の IP か、
その Pod だけが使う CIDR を記載します。共有の Pod CIDR は信頼しないでください。
信頼済みプロキシがないと、TLS の背後でサインイン Cookie に `Secure` が付きません。

```bash
helm upgrade --install hermes-agent ./charts/hermes-agent \
  --namespace hermes-agent \
  -f my-values-mobile.yaml --wait
```

`helm --wait` は Webapp を確認しません。自分で確認してください:

```bash
kubectl --namespace hermes-agent exec deploy/hermes-agent -- hermes webapp --status
curl -s https://hermes.example.com/api/status
```

`webapp --status` は Pod 内部から見た `Serving at http://127.0.0.1:9120` を
表示します。`/api/status` には `"auth_required": true` と、`auth_providers` に
設定したプロバイダー (例: `["nous"]`、`["basic"]`) が表示されるはずです。Webapp が
提供されない場合は gateway のログに理由が出ます。多くはサインインプロバイダーの不足です。

`bootstrap.overwrite: false` の既存リリースでは、新しい `webapp` 設定は保存済みの
`config.yaml` を置き換えません。Pod 内で `hermes config set webapp.…` で設定するか、
一度だけ再シードしてから再起動してください。

## 3. アプリを接続する

1. App Store または Google Play から **Hermes Agent by Nous Research** をインストールします。
2. **Connect to a Self-Hosted Server** を選び、**Direct** を選択します。
3. **ポートなし** で `https://hermes.example.com` を入力します。TLS は Ingress の
   443 ポートで終端します。
4. Secret に合う **Method** (Nous Portal なら **Browser**、ユーザー名とパスワードなら
   **Password**) を選び、**Connect** をタップします。

**SSH** モードは対象外です。Pod には SSH サーバーがありません。

## プッシュ通知

プッシュは `hermes-mobile-app-connector` プラグインを経由します。
`security.allow_lazy_installs` が true (デフォルト) で、Pod がプラグインカタログ
(`hermes-agent.nousresearch.com`) と GitHub に届く場合、Hermes は初回起動時に
インストールします。確認し、初回起動時に Pod がネットワークにつながっていなかった
場合は手動でインストールしてください:

```bash
kubectl --namespace hermes-agent exec deploy/hermes-agent -- hermes plugins list
kubectl --namespace hermes-agent exec deploy/hermes-agent -- \
  hermes plugins install hermes-mobile-app-connector
kubectl --namespace hermes-agent exec deploy/hermes-agent -- \
  hermes plugins enable hermes-mobile-app-connector
```

次にアプリで **Settings → Notifications** を開き、サーバーをタップして
**Set up notifications** をタップします。アプリはペアリング時にプッシュリレーの
アドレスを送り、その後 Pod が HTTPS でそのリレーに POST します。
`networkPolicy.enabled` のとき、デフォルトのポリシーは公開 egress を許可します。
`extraEgress` で egress を絞った場合は、カタログ、GitHub、リレーを許可してください。

ペアリング、プレビュー鍵、リクエストキューは `HERMES_HOME/plugin-data/` に、
プラグインは `HERMES_HOME/plugins/` に保存されます。永続化を有効にしておかないと、
再起動のたびにペアリングし直す必要があります。

## Pod に届く他の方法

アプリの Tailscale `100.x` アドレスの案内は tailnet 上のコンピューター向けです。
Pod には tailnet アドレスがないため、次のいずれかを使ってください。これらは
チャートの設定ではなく、利用パターンです:

- **Tailscale Kubernetes operator。** `nginx` の代わりに operator の Ingress class
  (`className: tailscale`) を使います。スマートフォンの Tailscale アプリは接続したままにします。
- **Cloudflare Tunnel。** クラスター内で `cloudflared` を動かし、ホスト名を
  `http://hermes-agent.<namespace>.svc:9120` に向けます。`cloudflared` の Pod IP を
  `config.dashboard.trusted_proxies` に追加してください。名前付きトンネルを使い、
  ルートの前に Cloudflare Access を置かないでください。アプリは Webapp 自身の
  サインインを使う必要があります。
- **Gateway API。** Ingress の代わりに [HTTPRoute](httproute.md) で
  ホスト名をポート `9120` に向けます。

## トラブルシューティング

- **アプリが接続できない。** スマートフォンのブラウザーで `https://<host>/api/status`
  を開いてください。502 なら Webapp が動いていないので、gateway のログを確認します。
  証明書エラーなら、TLS Secret がそのホストを含んでいません。
- **サインインしたのに再起動後にサインアウトされる。** `basic` を使う場合は
  `HERMES_DASHBOARD_BASIC_AUTH_SECRET` を設定してください。
- **チャットがつながらない。** Ingress は `/api/ws` の WebSocket アップグレードを
  パスを書き換えずに転送する必要があります。
- **通知の設定に失敗する。** `hermes plugins list` で `hermes-mobile-app-connector`
  がインストール済みかつ有効か確認し、もう一度試してください。

## 確認した内容

Hermes `v1.0.6` で、このチャートがレンダリングした設定を使い、`trusted_proxies`
に登録した TLS リバースプロキシの背後で確認しました:

- `/api/status` が `auth_required: true`、Secret に応じて `["basic"]` または
  `["nous"]`、アプリが使う `native_pkce` フローを返しました。
- サインインしていない API とプラグインのリクエストは拒否されました。パスワード
  サインインは `Secure`、`HttpOnly` のセッション Cookie を設定し、誤ったパスワードは
  `401` になりました。
- サインイン後、`/api/ws` の WebSocket アップグレードが成功しました。
- `hermes-mobile-app-connector` 2.0.3 がインストールされ、Webapp にルートを追加して
  `ready` を返しました。
- セッションとプラグインは再起動後も残りました。

ここで確認していないこと: 実機のスマートフォンでのサインイン、Nous Portal OAuth の
一連の流れ、リレー経由のプッシュ配信。
