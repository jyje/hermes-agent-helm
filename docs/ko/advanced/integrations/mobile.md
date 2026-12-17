---
title: Hermes Mobile 연결
description: 포트 9120의 gateway Webapp을 통해 Hermes Mobile 앱을 릴리스에 연결합니다. HTTPS, 로그인, 푸시 알림을 다룹니다.
translation_source:
  path: docs/advanced/integrations/mobile.md
  commit: 47f345da7d402f667e51cffb8a0af2230462bafa
---

| 필요한 Secret | Overlay |
| --- | --- |
| `OPENAI_API_KEY`와 로그인 제공자 하나 (아래 참고) | `values-mobile.yaml` |

**Hermes Mobile** 앱(iOS, Android, Nous Research 배포)은 gateway의 **Webapp**
리스너(포트 `9120`)에 연결합니다. 포트 `9119`의 관리 대시보드는 쓰지 않습니다.
앱의 연결 화면에도 같은 안내가 있습니다:
*"Prefer your Hermes gateway address (port 9120) over the old dashboard."*

이 페이지는 Hermes `v1.0.6` 기준으로 확인했습니다. 업스트림 가이드:
[Hermes Mobile](https://github.com/NousResearch/hermes-agent/blob/v1.0.6/apps/docs/content/en/user-guide/mobile.md).

## 앱에 필요한 것

| 필요 사항 | 차트에서 제공하는 방법 |
| --- | --- |
| Pod 밖에서 접근할 수 있는 Webapp 리스너 | `host: 0.0.0.0`인 `config.webapp`, 그리고 `9120`용 `service.ports` 항목 |
| 포트 없는 HTTPS 주소 (예: `https://hermes.example.com`) | 443 포트에서 TLS를 처리하고 Service 포트 `9120`으로 보내는 Ingress 또는 HTTPRoute |
| 로그인 제공자 | `extraEnvFrom`으로 외부 Secret에서 넣는 `HERMES_DASHBOARD_*` 변수 |
| 재시작 후에도 유지되는 페어링, 푸시 키, 커넥터 플러그인 | `persistence.enabled: true` (차트 기본값) |
| 커넥터 플러그인과 푸시 릴레이로 나가는 HTTPS | 기본 egress. [푸시 알림](#푸시-알림) 참고 |

포트 `9120`을 평문 HTTP로 인터넷에 노출하지 마세요. 리스너는 HTTP로만
동작하므로 TLS는 앞단의 Ingress, Gateway, 터널에서 끝나야 합니다.

## 1. Secret 만들기

릴리스 네임스페이스에 `hermes-agent-mobile-secrets`를 만들고, 모델 제공자 키와
로그인 제공자 **하나**를 넣습니다.

**Nous Portal OAuth (권장).** 앱의 **Browser** 로그인입니다. 앱이 이를 감지해
**Browser**를 자동으로 고릅니다. Nous Portal에서 `/local-dashboards`를 열어
Webapp 주소용 클라이언트를 만들고 그 ID를 저장합니다:

```bash
kubectl --namespace hermes-agent create secret generic hermes-agent-mobile-secrets \
  --from-literal=OPENAI_API_KEY='sk-...' \
  --from-literal=HERMES_DASHBOARD_OAUTH_CLIENT_ID='agent:<id>'
```

**사용자 이름과 비밀번호.** 앱의 **Password** 로그인입니다. 업스트림은 신뢰된
네트워크나 VPN 밖에서는 권장하지 않습니다. Pod가 재시작해도 앱 로그인이
유지되도록 서명 secret을 설정하세요:

```bash
kubectl --namespace hermes-agent create secret generic hermes-agent-mobile-secrets \
  --from-literal=OPENAI_API_KEY='sk-...' \
  --from-literal=HERMES_DASHBOARD_BASIC_AUTH_USERNAME='admin' \
  --from-literal=HERMES_DASHBOARD_BASIC_AUTH_PASSWORD='<강력한 비밀번호>' \
  --from-literal=HERMES_DASHBOARD_BASIC_AUTH_SECRET="$(openssl rand -base64 32)"
```

자체 호스팅 OIDC(`HERMES_DASHBOARD_OIDC_*`)와 배포 세션 토큰
(`HERMES_DASHBOARD_SESSION_TOKEN`)도 Webapp에서 동작합니다.
[Webapp Authentication](https://github.com/NousResearch/hermes-agent/blob/v1.0.6/apps/docs/content/en/user-guide/features/webapp-auth.md)을
참고하세요. 로그인한 사람은 모두 에이전트 소유자로 동작합니다. 사람마다 별도
릴리스를 주세요.

## 2. 설치

`values-mobile.yaml`을 복사한 뒤 호스트 이름, Ingress class, TLS Secret,
`config.dashboard.trusted_proxies`를 바꾸세요. Ingress 컨트롤러 Pod의 IP나
그 Pod만 쓰는 CIDR을 적습니다. 공유 Pod CIDR을 신뢰하지 마세요. 신뢰된 프록시가
없으면 TLS 뒤에서 로그인 쿠키에 `Secure`가 붙지 않습니다.

```bash
helm upgrade --install hermes-agent ./charts/hermes-agent \
  --namespace hermes-agent \
  -f my-values-mobile.yaml --wait
```

`helm --wait`는 Webapp을 확인하지 않습니다. 직접 확인하세요:

```bash
kubectl --namespace hermes-agent exec deploy/hermes-agent -- hermes webapp --status
curl -s https://hermes.example.com/api/status
```

`webapp --status`는 Pod 내부 시점의 `Serving at http://127.0.0.1:9120`을
출력합니다. `/api/status`에는 `"auth_required": true`와 `auth_providers`에 설정한
제공자(예: `["nous"]`, `["basic"]`)가 보여야 합니다. Webapp이 뜨지 않으면
gateway 로그에 이유가 나오며, 대개 로그인 제공자가 빠진 경우입니다.

`bootstrap.overwrite: false`인 기존 릴리스에서는 새 `webapp` 설정이 저장된
`config.yaml`을 바꾸지 않습니다. Pod 안에서 `hermes config set webapp.…`으로
설정하거나 한 번 다시 시드한 뒤 재시작하세요.

## 3. 앱 연결

1. App Store나 Google Play에서 **Hermes Agent by Nous Research**를 설치합니다.
2. **Connect to a Self-Hosted Server**를 고르고 **Direct**를 선택합니다.
3. **포트 없이** `https://hermes.example.com`을 입력합니다. TLS는 Ingress의
   443 포트에서 끝납니다.
4. Secret에 맞는 **Method**(Nous Portal이면 **Browser**, 사용자 이름과
   비밀번호면 **Password**)를 고르고 **Connect**를 누릅니다.

**SSH** 모드는 해당되지 않습니다. Pod에는 SSH 서버가 없습니다.

## 푸시 알림

푸시는 `hermes-mobile-app-connector` 플러그인을 거칩니다. `security.allow_lazy_installs`가
true(기본값)이고 Pod가 플러그인 카탈로그(`hermes-agent.nousresearch.com`)와
GitHub에 접근할 수 있으면 Hermes가 첫 시작 때 설치합니다. 설치 여부를 확인하고,
첫 시작 때 Pod에 네트워크가 없었다면 직접 설치하세요:

```bash
kubectl --namespace hermes-agent exec deploy/hermes-agent -- hermes plugins list
kubectl --namespace hermes-agent exec deploy/hermes-agent -- \
  hermes plugins install hermes-mobile-app-connector
kubectl --namespace hermes-agent exec deploy/hermes-agent -- \
  hermes plugins enable hermes-mobile-app-connector
```

그다음 앱에서 **Settings → Notifications**를 열고 서버를 눌러
**Set up notifications**를 누릅니다. 앱은 페어링할 때 푸시 릴레이 주소를
보내고, 이후 Pod가 HTTPS로 그 릴레이에 POST합니다. `networkPolicy.enabled`일
때 기본 정책은 공개 egress를 허용합니다. `extraEgress`로 egress를 좁혔다면
카탈로그, GitHub, 릴레이를 허용하세요.

페어링, 미리보기 키, 요청 큐는 `HERMES_HOME/plugin-data/`에, 플러그인은
`HERMES_HOME/plugins/`에 저장됩니다. persistence를 켜 두지 않으면 재시작할
때마다 다시 페어링해야 합니다.

## Pod에 접근하는 다른 방법

앱의 Tailscale `100.x` 주소 안내는 tailnet에 있는 컴퓨터용입니다. Pod에는
tailnet 주소가 없으니 아래 방법 중 하나를 쓰세요. 차트 설정이 아니라 사용 패턴입니다:

- **Tailscale Kubernetes operator.** `nginx` 대신 operator의 Ingress class
  (`className: tailscale`)를 씁니다. 휴대폰의 Tailscale 앱은 연결된 상태로 둡니다.
- **Cloudflare Tunnel.** 클러스터에서 `cloudflared`를 실행하고 호스트 이름을
  `http://hermes-agent.<namespace>.svc:9120`으로 보냅니다. `cloudflared` Pod IP를
  `config.dashboard.trusted_proxies`에 추가하세요. 이름 있는 터널을 쓰고, 경로
  앞에 Cloudflare Access를 두지 마세요. 앱은 Webapp 자체 로그인을 써야 합니다.
- **Gateway API.** Ingress 대신 [HTTPRoute](httproute.md)로 호스트 이름을
  포트 `9120`에 연결합니다.

## 문제 해결

- **앱이 연결되지 않습니다.** 휴대폰 브라우저에서 `https://<host>/api/status`를
  열어 보세요. 502면 Webapp이 실행 중이 아니므로 gateway 로그를 확인하세요.
  인증서 오류면 TLS Secret이 그 호스트를 포함하지 않는 것입니다.
- **로그인했는데 재시작 후 로그아웃됩니다.** `basic`을 쓴다면
  `HERMES_DASHBOARD_BASIC_AUTH_SECRET`을 설정하세요.
- **채팅이 연결되지 않습니다.** Ingress가 `/api/ws`의 WebSocket 업그레이드를
  경로를 바꾸지 않고 전달해야 합니다.
- **알림 설정이 실패합니다.** `hermes plugins list`에서
  `hermes-mobile-app-connector`가 설치되고 활성화됐는지 확인한 뒤 다시 시도하세요.

## 확인한 내용

Hermes `v1.0.6`에서 이 차트가 렌더링한 설정으로, `trusted_proxies`에 등록된
TLS 리버스 프록시 뒤에서 확인했습니다:

- `/api/status`가 `auth_required: true`, Secret에 따라 `["basic"]` 또는
  `["nous"]`, 그리고 앱이 쓰는 `native_pkce` 흐름을 보고했습니다.
- 로그인하지 않은 API와 플러그인 요청은 거부됐습니다. 비밀번호 로그인은
  `Secure`, `HttpOnly` 세션 쿠키를 설정했고, 틀린 비밀번호는 `401`을 받았습니다.
- 로그인 후 `/api/ws` WebSocket 업그레이드가 성공했습니다.
- `hermes-mobile-app-connector` 2.0.3이 설치되어 Webapp에 경로를 올리고
  `ready`를 보고했습니다.
- 세션과 플러그인은 재시작 후에도 유지됐습니다.

여기서 확인하지 않은 것: 실제 휴대폰 로그인, Nous Portal OAuth 전체 흐름,
릴레이를 통한 푸시 전달.
