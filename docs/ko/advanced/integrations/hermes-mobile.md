---
title: Hermes Mobile 연결
description: Kubernetes에서 실행 중인 Hermes gateway Webapp에 Hermes Mobile 앱을 연결합니다.
translation_source:
  path: docs/advanced/integrations/hermes-mobile.md
  commit: ad94bb4f892f236f1ebaf10c8cb3867241f4326b
---

# Hermes Mobile 연결

[Hermes Mobile](https://github.com/NousResearch/hermes-agent/blob/v1.0.7/apps/docs/content/en/user-guide/mobile.md)은 Nous Research가 배포하는 iOS/Android 앱입니다. 이 앱은 관리
대시보드(9119 포트)가 아니라 gateway의 **Webapp**(9120 포트)에 연결합니다.
`dashboard.enabled`를 쓰고 있다면 먼저 Webapp으로 옮기세요.

로그인할 수 있는 계정은 모두 에이전트의 소유자로 동작합니다. 같은 대화와 메모리를
보고 같은 도구를 실행할 수 있습니다. 여러 사람이 쓴다면 한 사람당 릴리스를 하나씩
설치하세요.

## 1. Webapp을 HTTPS로 공개하기

앱에는 `https://webapp.example.com`처럼 **포트 번호가 없는** HTTPS 주소가 필요합니다.
[Ingress 또는 HTTPRoute](listeners.md#webapp-behind-an-https-ingress)로 443 포트에서
TLS를 종료하세요. 9120 포트의 평문 HTTP를 인터넷에 노출하지 마세요.

`config.webapp.public_url`에 이 주소를 넣고, `config.dashboard.trusted_proxies`에는
프록시만 적으세요. 신뢰된 프록시가 없으면 세션 쿠키에 `Secure`가 붙지 않습니다.
두 값은 차트의 [`webapp` 값](listeners.md#webapp-values)으로도 설정할 수 있습니다.

## 2. 로그인 방식 고르기

앱은 **Browser**와 **Password** 방식을 제공합니다.

### Nous Portal OAuth (Browser, 권장)

[Portal 로컬 대시보드](https://portal.nousresearch.com/local-dashboards)에서 `https://webapp.example.com/auth/callback`용
client ID(`agent:<instance_id>`)를 만드세요. `OPENAI_API_KEY`(또는 사용하는 제공자의
키)와 `HERMES_DASHBOARD_OAUTH_CLIENT_ID`를 `hermes-agent-webapp-oauth`라는 Secret에
넣은 뒤, 호스트 이름, Ingress 클래스, TLS Secret, 프록시 주소를 바꾼
[`values-webapp-oauth.yaml`](https://github.com/jyje/hermes-agent-helm/blob/main/charts/hermes-agent/values-webapp-oauth.yaml)을 설치합니다.

```bash
helm upgrade --install hermes-agent ./charts/hermes-agent \
  --namespace hermes-agent \
  -f charts/hermes-agent/values-webapp-oauth.yaml --wait
```

업스트림은 Pod 안에서 `hermes auth add nous`를 실행한 뒤
`hermes webapp register --public-url https://webapp.example.com`을 실행하는 방법도
제공합니다. 등록 정보는 `HERMES_HOME`에 저장되므로 `persistence.enabled: true`가
필요하고, `bootstrap.overwrite: true`이면 재시작할 때 `config.yaml`이 교체되니
`webapp.public_url`을 values에 유지하세요. 이 차트에서는 이 경로를 검증하지
않았습니다. client ID를 Secret에 넣는 방식을 권장합니다.

### 자체 호스팅 OIDC (Browser)

같은 콜백 URL로 public PKCE 클라이언트를 등록한 뒤 다음을 설정합니다.

```yaml
config:
  dashboard:
    oauth:
      provider: self-hosted
      self_hosted:
        issuer: "https://auth.example.com/application/o/hermes/"
        client_id: "hermes-webapp"
```

Hermes는 identity provider가 몇 개의 계정을 허용하는지 알 수 없고, 허용된 계정은
모두 소유자가 됩니다. identity provider에서 애플리케이션을 본인에게만 허용하세요.
OIDC 로그인 자체는 Webapp이나 앱에서 검증하지 않았습니다.

### 비밀번호 (신뢰된 네트워크 전용)

[`values-webapp-ingress.yaml`](https://github.com/jyje/hermes-agent-helm/blob/main/charts/hermes-agent/values-webapp-ingress.yaml)은 하나의 사용자 이름과
비밀번호를 설정합니다. 업스트림은 이 방식을 권장하지 않으며, 공개 인터넷에 노출해서는
안 됩니다. `HERMES_DASHBOARD_BASIC_AUTH_SECRET`에 긴 임의 값을 넣으세요. 그렇지
않으면 재시작할 때마다 앱에서 로그아웃됩니다.

## 3. 휴대전화에서 접속하기

앱 화면은 Tailscale의 `100.x` 주소를 안내하지만 Pod에는 그런 주소가 없습니다. 아래는
흔히 쓰는 대안입니다. 사용 패턴일 뿐 차트 기본값이 아니며, 여기서 검증하지 않았습니다.

- **Tailscale Kubernetes operator:** HTTPS를 종료하는 `tailscale` 클래스의 Ingress로
  Webapp Service를 공개합니다. 앱에는 `https://<name>.<tailnet>.ts.net` 주소를
  입력합니다.
- **Cloudflare Tunnel:** `cloudflared`를 별도 Deployment로 실행하고, named tunnel을
  `http://hermes-agent:9120`으로 보냅니다. 그 Pod IP 또는 전용 CIDR을
  `config.dashboard.trusted_proxies`에 넣으세요. 이 경로 앞에 Cloudflare Access를 두지
  말고 quick tunnel도 쓰지 마세요.

앱에서 **Connect to a Self-Hosted Server**를 누른 뒤 **Direct**를 선택합니다. Pod에는
SSH 서버가 없으므로 **SSH**는 사용할 수 없습니다.

## 4. 푸시 알림

푸시는 `hermes-mobile-app-connector` plugin을 사용합니다.

- `security.allow_lazy_installs`가 `true`(기본값)이고 Pod가 plugin 카탈로그와 PyPI에
  접근할 수 있으면 Hermes가 처음 시작할 때 설치합니다. `networkPolicy`로 egress를
  제한한다면 두 곳과, 페어링 후 Pod가 요청을 보내는 푸시 릴레이를 허용하세요.
- 직접 설치하려면:

    ```bash
    kubectl exec -n hermes-agent deploy/hermes-agent -- \
      hermes plugins install --enable hermes-mobile-app-connector
    kubectl rollout restart -n hermes-agent deploy/hermes-agent
    ```

- 페어링 데이터는 `HERMES_HOME`에 저장되므로 `persistence.enabled: true`를 유지하세요.
- 그다음 앱에서 **Settings → Notifications**를 열고, **Instances**에서 서버를 누른 뒤
  **Set up notifications**를 선택합니다.

## 확인하기

```bash
curl -s https://webapp.example.com/api/status
```

응답에 `"auth_required": true`가 있고, `auth_providers`에 선택한 제공자가 보여야 합니다.

## 검증한 범위

kind에서 Hermes v1.0.7과 TLS Ingress(ingress-nginx, 자체 서명 인증서)로 확인했습니다.

- **Nous Portal OAuth 예제:** Webapp이 `nous` 제공자를 보고했고, 로그아웃 상태의 API
  호출을 거부했으며, 설정한 client ID와 콜백 URL을 담아 Portal로 리다이렉트했습니다.
  client ID는 더미 값이어서 로그인을 끝까지 진행하지 않았습니다. connector plugin은
  재시작 후에도 설치되어 활성화된 상태였습니다.
- **자체 호스팅 OIDC:** 임의의 issuer로 Hermes가 제공자를 등록하는 것까지
  확인했습니다. 로그인은 시도하지 않았습니다.
- **비밀번호 예제:** 로그인하면 `Secure`, `HttpOnly` 쿠키가 설정되고, 일회용 ticket으로
  `/api/ws` WebSocket이 열리며, Pod를 재시작해도 세션이 유지됐습니다.

HTTPRoute는 이전에 v1.0.3으로 확인했습니다([공개 리스너](listeners.md#webapp-behind-an-https-ingress)
참고). Portal이나 OIDC 로그인 완료, 모바일 앱, 푸시 알림, Tailscale, Cloudflare Tunnel은
확인하지 않았습니다.
