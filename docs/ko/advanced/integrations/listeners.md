---
title: 공개 리스너 목록
description: 버전별 HTTP 리스너, 인증, 명시적인 Kubernetes 라우팅을 설명합니다.
translation_source:
  path: docs/advanced/integrations/listeners.md
  commit: acccd84696f466447c0f84b957288819c332416e
---

# 공개 리스너 목록

각 행에 연결된 **Hermes 태그의 소스**를 확인했습니다. 아래 값은 **해당 리스너를
활성화했을 때**의 기본값이며 기본 차트 설치에서 열리는 포트 목록이 아닙니다.
기본 게이트웨이는 메신저에 아웃바운드로 연결하며, 접근용 Service와 HTTP 라우팅은
선택 사항입니다. StatefulSet의 headless Service는 DNS만 제공합니다.
아래의 모든 인터페이스 바인딩은 업스트림 어댑터가 dual-stack 기본값을 쓰는 경우
IPv4와 IPv6를 포함합니다.

| 리스너와 태그 소스 | 활성화 시 기본 바인딩 / 포트 | 메시지·데이터 요청 인증 | 차트 연결 방식 |
| --- | --- | --- | --- |
| [관리 대시보드](https://github.com/NousResearch/hermes-agent/tree/v0.22.2/hermes_cli/dashboard_auth) | 이미지에서 모든 인터페이스, 9119 | basic/OAuth/OIDC 세션. 루프백 외에는 인증 제공자가 필수이며 로그인은 셸 접근과 같습니다. | `dashboard.enabled`, Service, Ingress/HTTPRoute. 제한 없는 공개 노출은 OAuth/OIDC를 사용하고 basic은 신뢰 네트워크·VPN에 한정합니다. |
| [Webapp](https://github.com/NousResearch/hermes-agent/blob/v0.23.0/gateway/webapp_listener.py) | 루프백, 9120 | 루프백 외 바인딩 또는 외부 URL에는 대시보드 로그인 적용 | `webapp.enabled`, 또는 `config.webapp`과 명시적 `service.ports`. [Webapp 값](#webapp-values) 참고 |
| [OpenAI 호환 API](https://github.com/NousResearch/hermes-agent/blob/v0.22.2/gateway/platforms/api_server.py) | 업스트림은 루프백, 8642. 차트는 활성화 시 0.0.0.0으로 설정합니다. | 루프백에서도 필수인 Bearer `API_SERVER_KEY` | `apiServer.enabled`와 명시적 `service.ports` 및 라우팅 |
| [일반 웹훅](https://github.com/NousResearch/hermes-agent/blob/v0.22.2/gateway/platforms/webhook.py) | 모든 인터페이스, 8644 | 전역·경로별 서명 시크릿과 소스별 서명 검증 | `webhook.enabled`, `/webhooks/<route>` 및 프로필 접두사 경로. Service 포트를 명시합니다. |
| [A2A](https://github.com/NousResearch/hermes-agent/blob/v0.23.0/plugins/platforms/a2a/security.py) | 루프백, 9900. 원격 바인딩에는 토큰이 필요합니다. | 피어별 `A2A_PEER_TOKENS`(피어 이름) 또는 공유 `A2A_BEARER_TOKEN`(`ip:<source-ip>`). 작업 요청을 허용하려면 해당 식별자를 `A2A_TRUSTED_PEERS`에 넣습니다. | 자유 형식 `config.gateway.platforms.a2a`, 호스트·포트 환경변수와 명시적 Service. `values-a2a.yaml` 참고 |
| [Telegram 자체 웹훅](https://github.com/NousResearch/hermes-agent/blob/v0.22.2/plugins/platforms/telegram/adapter.py) | 모든 인터페이스, 8443. 웹훅 URL이 없으면 폴링합니다. | `TELEGRAM_WEBHOOK_SECRET`이 필수이며 수신기가 요청의 secret-token 헤더를 검증합니다. | 환경변수·설정과 명시적 Service·라우팅. `values-telegram-webhook.yaml` 참고 |
| [WhatsApp Cloud](https://github.com/NousResearch/hermes-agent/blob/v0.22.2/gateway/platforms/whatsapp_cloud.py) | 모든 인터페이스, 8090 | GET 확인용 토큰, POST용 앱 시크릿 HMAC | 환경변수·설정, 명시적 포트와 `/whatsapp/webhook` 라우팅 |
| [SMS / Twilio](https://github.com/NousResearch/hermes-agent/blob/v0.22.2/plugins/platforms/sms/adapter.py) | 루프백, 8080 | `TWILIO_AUTH_TOKEN`으로 `X-Twilio-Signature` 검증. `SMS_WEBHOOK_URL`은 공개 URL과 같아야 합니다. | Service로 연결하려면 `SMS_WEBHOOK_HOST=0.0.0.0`을 설정하고 `/webhooks/twilio`를 명시적으로 노출합니다. |
| [WeCom 콜백](https://github.com/NousResearch/hermes-agent/blob/v0.22.2/plugins/platforms/wecom/callback_adapter.py) | 모든 인터페이스, 8645 | 콜백 토큰, 메시지 서명, encoding AES 키 | 환경변수·설정, 명시적 포트와 `/wecom/callback` 라우팅. 아웃바운드 WeCom WebSocket 모드와 별개입니다. `wecom` plugin이 필요합니다(upstream이 지원하지 않는 Hermes Labs plugin). |
| [BlueBubbles 콜백](https://github.com/NousResearch/hermes-agent/blob/v0.22.2/gateway/platforms/bluebubbles.py) | 루프백, 8645 | 지원하는 콜백 쿼리·헤더 필드의 설정된 비밀번호 | Service로 연결하려면 `BLUEBUBBLES_WEBHOOK_HOST=0.0.0.0`을 설정하고 `/bluebubbles-webhook`를 명시적으로 라우팅합니다. 인증 정보가 로그에 남지 않게 합니다. |
| [Microsoft Graph 웹훅](https://github.com/NousResearch/hermes-agent/blob/v0.22.2/gateway/platforms/msgraph_webhook.py) | 모든 인터페이스, 8646 | `client_state`, 루프백 외에는 `allowed_source_cidrs`도 필수 | 환경변수·설정, 명시적 포트와 `/msgraph/webhook` 라우팅. 해당 태그의 소스가 CIDR 요건을 강제합니다. |

리스너를 노출하기 전에 어댑터·플러그인의 가용성과 인증 정보를 설정해야 합니다.
바인딩 기본값과 검증 요건은 위의 태그 소스를 기준으로 하며, 최신 업스트림
환경변수 문서가 소스 변경을 아직 반영하지 못했을 수 있습니다.
이 표는 소스 검사 기록이며 모든 메신저를 실제로 검증했다는 뜻은 아닙니다.

## 포트를 명시적으로 선택하세요

차트의 일반적인 `service.ports`와 라우팅 필드로 메신저 자체 수신기를 연결할
수 있습니다. 플랫폼마다 별도 values 블록을 추가하지 않습니다.
업스트림 리스너를 켜는 것만으로 Kubernetes 라우팅이 생기지는 않습니다.

- 비어 있지 않은 `service.ports`는 대시보드와 Webapp 포트를 **대체**합니다.
  노출할 모든 리스너를 포함하고 각 호스트·경로를 해당 포트로 라우팅하세요.
- WeCom 콜백과 BlueBubbles는 모두 기본값이 8645입니다. 한 Pod에서 둘 다
  실행한다면 한 어댑터의 리스너 포트와 Service·라우팅 포트를 함께 바꾸세요.
- 루프백 리스너는 Service 트래픽을 받을 수 없습니다. 인증을 먼저 설정하고
  의도적으로 바인딩 범위를 넓히세요.
- NetworkPolicy를 켰다면 실제 Ingress 컨트롤러 피어가 해당 포트에 접근하도록
  허용하세요. 다른 웹훅 문제를 해결하려고 대시보드 접근을 넓히지 마세요.
- 제공자의 웹훅 경로와 서명 검증에 쓰는 외부 HTTPS URL을 보존하세요.
  프록시 재작성을 수용하려고 서명을 끄지 마세요.

Hermes v0.23.2부터 발신 A2A 푸시 콜백은 리다이렉트를 따르지 않으며, 기본 URL 정책은 사설 IP로 해석되는 호스트 이름을 차단합니다. 클러스터 내부 Service DNS가 대상이라면 영향을 받을 수 있습니다. 최종 URL을 직접 사용하고 에이전트에서 접근할 수 있는지 확인하세요. 이 콜백 규칙은 수신 A2A 요청에는 적용되지 않습니다.

## 신뢰된 클러스터의 Webapp

**Hermes v0.23.2로 업그레이드하나요?** 비밀번호 로그인을 사용하는 경우 기존 자격 증명으로 다시 로그인하세요. 기존 세션만 무효화되며 Secret을 교체하거나 PVC를 초기화할 필요는 없습니다.

Hermes v0.23.0과 새 릴리스를 사용하세요. 네임스페이스를 만들고
`hermes-agent-webapp-secrets`라는 외부 Secret에 `OPENAI_API_KEY`,
`HERMES_DASHBOARD_BASIC_AUTH_USERNAME`, `HERMES_DASHBOARD_BASIC_AUTH_PASSWORD`,
`HERMES_DASHBOARD_BASIC_AUTH_SECRET`을 넣으세요. 강한 비밀번호와 별도의 임의
세션 서명 키를 사용하세요.

```bash
helm upgrade --install hermes-agent ./charts/hermes-agent \
  --namespace hermes-agent \
  -f charts/hermes-agent/values-webapp.yaml --wait
kubectl --namespace hermes-agent port-forward --address 127.0.0.1 \
  service/hermes-agent 9120:9120
```

`http://127.0.0.1:9120`을 열어 로그인하세요. Webapp 리스너는 내장 비밀번호
인증을 사용하며, 9119 포트의 관리 대시보드와 별개입니다. 페이지에 접속할 수
없으면 게이트웨이 로그에서 리스너와 인증 시작 오류를 확인하세요.
Helm의 대기는 Webapp 리스너를 확인하지 않습니다.

이 비밀번호 예제는 신뢰된 네트워크에서 사용하세요. URL을 공유할 필요가
없다면 로컬 포트 포워딩을 사용하세요. 로그인하면 에이전트의 작업 공간과
도구에 접근할 수 있습니다.
`bootstrap.overwrite: false`인 기존 릴리스에서는 영속 볼륨의
`config.yaml`을 직접 갱신하고 Pod를 다시 시작하세요. Helm 값만 바꿔서는
기존 파일이 교체되지 않습니다.

<a id="webapp-values"></a>

### Webapp 값

`webapp` 블록은 `config.webapp`을 대신 설정하고, `service.ports`가 비어 있으면
Service에 9120 포트를 추가합니다.

```yaml
webapp:
  enabled: true
  trustedProxies:
    - "192.0.2.10/32"

service:
  enabled: true
```

- Webapp은 대시보드와 로그인 설정을 공유하므로 이 문서의 Secret을 `extraEnvFrom`에
  그대로 두세요. 로그인 설정이 없으면 Webapp은 시작되지 않습니다.
- `config.webapp.public_url`은 `webapp.publicUrl` 값을 쓰고, 비어 있으면 이 포트로
  가는 경로가 있는 첫 Ingress 호스트에서 가져옵니다. Ingress 경로에는 `port: 9120`을
  적어야 합니다. HTTPRoute를 쓴다면 `webapp.publicUrl`을 직접 설정하세요.
  대시보드도 함께 켠다면 두 `publicUrl`을 모두 명시하세요.
- Hermes는 신뢰된 프록시 목록을 하나만 두므로 `webapp.trustedProxies`는
  `dashboard.trustedProxies`와 합쳐집니다.
- `config.webapp`이나 `config.dashboard`에 직접 적은 키가 우선합니다.
- `webapp.readinessProbe.enabled: true`로 두면 `helm --wait`가 Webapp까지 기다립니다.
  이때 로그인 설정이 동작하지 않으면 Pod는 Ready가 되지 않습니다.
- 기존 릴리스에서 Webapp을 켜거나 바꿀 때는 해당 업그레이드에
  `--set bootstrap.overwrite=true`를 추가하세요. 볼륨의 `config.yaml`이 통째로
  교체되며, 그 안에서 직접 고친 내용도 사라집니다.
- `networkPolicy.enabled`를 쓴다면 Ingress 컨트롤러에서 9120 포트로 오는 접근을
  허용하세요. 바로 고쳐 쓸 수 있는 예제는 [`values-networkpolicy-webapp.yaml`](https://github.com/jyje/hermes-agent-helm/blob/main/charts/hermes-agent/values-networkpolicy-webapp.yaml)입니다.

아래 예제는 `config.webapp`을 직접 사용합니다. 두 방식 모두 동작합니다.

<a id="webapp-behind-an-https-ingress"></a>

### HTTPS Ingress 뒤의 Webapp

신뢰된 네트워크나 VPN에서는 같은 외부 Secret을 유지하고 아래 값을
`values-webapp.yaml` 위에 적용하세요. 호스트 이름, Ingress 클래스, TLS Secret
이름, 프록시 주소를 환경에 맞게 바꾸세요. TLS Secret은 릴리스와 같은
네임스페이스에 있어야 하며 Webapp 호스트 이름을 포함해야 합니다. Service 포트까지
포함한 바로 쓸 수 있는 예제는
[`values-webapp-ingress.yaml`](https://github.com/jyje/hermes-agent-helm/blob/main/charts/hermes-agent/values-webapp-ingress.yaml)입니다.

```yaml title="webapp-ingress.yaml"
config:
  webapp:
    public_url: https://webapp.example.com
  dashboard:
    trusted_proxies:
      - "192.0.2.10/32"

ingress:
  enabled: true
  className: your-ingress-class
  hosts:
    - host: webapp.example.com
      paths:
        - path: /
          pathType: Prefix
          port: 9120
  tls:
    - secretName: webapp-tls
      hosts:
        - webapp.example.com
```

```bash
helm upgrade --install hermes-agent ./charts/hermes-agent \
  --namespace hermes-agent \
  -f charts/hermes-agent/values-webapp.yaml -f webapp-ingress.yaml --wait
```

- 브라우저에서 사용하는 외부 주소는 `config.webapp.public_url`에 설정하세요.
  `config.dashboard.public_url`은 관리 대시보드용입니다.
- 관리 대시보드를 꺼도 Hermes는 `config.dashboard.trusted_proxies`에서 신뢰할
  프록시를 읽습니다. 실제 프록시 IP 또는 해당 프록시 전용 CIDR만 등록하세요.
  공유 Pod CIDR을 신뢰하면 다른 워크로드가 전달된 클라이언트 IP를 위조할 수
  있습니다. 공유 클러스터에서는 [NetworkPolicy](networkpolicy.md)로 Webapp
  포트 9120에 Ingress 컨트롤러 피어만 접근하도록 제한하세요. TLS가 프록시에서
  종료될 때 신뢰할 피어가 없으면 로그인에 성공해도 쿠키에 `Secure`가 붙지
  않습니다.
- 외부 호스트 이름을 유지하고 TLS 종료 지점에서 `X-Forwarded-Proto: https`를
  설정하세요. 클라이언트가 보낸 전달 헤더를 그대로 통과시키지 마세요.
  `/api/ws` 경로를 바꾸지 말고 WebSocket 업그레이드를 전달하세요.
- URL을 공유하기 전에 로그인하지 않은 요청이 차단되고, 로그인 쿠키에
  `Secure`와 `HttpOnly`가 붙으며, 로그인 후 WebSocket이 연결되는지 확인하세요.
  이 비밀번호 예제는 공개 인터넷에 노출하지 마세요.

이 경로는 Hermes v1.0.3, ingress-nginx, 테스트 TLS 인증서로 kind에서
확인했습니다. 로그인하지 않은 요청은 로그인 페이지로 이동했고, 로그인 후 세션
쿠키에는 `Secure`와 `HttpOnly`가 붙었습니다. 신뢰된 프록시가 없으면 `Secure`가
붙지 않았습니다. `/api/ws` WebSocket 업그레이드는 `POST /api/auth/ws-ticket`으로
받은 티켓으로는 성공했고, 같은 티켓을 다시 쓰면 실패했습니다. 공개 DNS와 인증서
발급은 검증 범위에 포함하지 않았습니다.

`config.webapp.public_url`이 브라우저가 쓰는 출처와 다르면 로그인은 되지만 티켓
요청을 포함한 쿠키 인증 쓰기 요청이 403으로 거부됩니다. `bootstrap.overwrite:
false`이면 바꾼 값이 기존 `config.yaml`에 반영되지 않으므로, 직접 수정한 뒤 Pod를
다시 시작하세요.

### Gateway API HTTPRoute 뒤의 Webapp

클러스터에 Gateway API CRD와 HTTPS 리스너가 있는 Gateway가 필요합니다. 같은 외부
Secret을 유지하고 아래 값을 `values-webapp.yaml` 위에 적용하세요. 호스트 이름,
Gateway 참조, 프록시 주소를 환경에 맞게 바꾸세요. 바로 쓸 수 있는 예제는
[`values-webapp-httproute.yaml`](https://github.com/jyje/hermes-agent-helm/blob/main/charts/hermes-agent/values-webapp-httproute.yaml)입니다.

```yaml title="webapp-httproute.yaml"
config:
  webapp:
    public_url: https://webapp.example.com
  dashboard:
    trusted_proxies:
      - "192.0.2.10/32"

httpRoute:
  enabled: true
  parentRefs:
    - name: hermes-gateway
      sectionName: https
  hostnames:
    - webapp.example.com
  rules:
    - matches:
        - path:
            type: PathPrefix
            value: /
      backendRefs:
        - port: 9120
```

```bash
helm upgrade --install hermes-agent ./charts/hermes-agent \
  --namespace hermes-agent \
  -f charts/hermes-agent/values-webapp.yaml -f webapp-httproute.yaml --wait
```

- `config.webapp.public_url`과 `config.dashboard.trusted_proxies`는 Ingress 절과
  같이 설정하세요. Gateway 데이터 플레인 Pod IP나 그 용도로만 쓰는 CIDR을
  적습니다.
- Gateway는 `/api/ws`의 WebSocket 업그레이드를 전달하고, TLS를 종료하는 지점에서
  `X-Forwarded-Proto: https`를 설정해야 합니다.

이 경로는 Hermes v1.0.3과 Envoy Gateway로 위와 같은 항목을 kind에서
확인했습니다. 공개 DNS, 인증서 발급, 다른 Gateway 구현체는 검증 범위에
포함하지 않았습니다.

모바일 앱과 다른 로그인 방식은 [Hermes Mobile 연결](hermes-mobile.md)을 참고하세요.

## Telegram 웹훅 예제

선택한 네임스페이스에 외부 관리 Secret `hermes-agent-telegram-webhook-secrets`를
준비하고 `OPENAI_API_KEY`, `TELEGRAM_BOT_TOKEN`, `TELEGRAM_WEBHOOK_SECRET`,
`TELEGRAM_ALLOWED_USERS`를 넣으세요. 긴 임의 검증 시크릿을 생성하고 의도한
사용자만 허용하세요. 인증 정보를 커밋하지 마세요.

호스트·Ingress 클래스·TLS Secret 또는 cert-manager issuer 어노테이션을
환경에 맞춘 뒤 설치하세요.

```bash
helm upgrade --install hermes-agent ./charts/hermes-agent \
  --namespace hermes-agent --create-namespace \
  -f charts/hermes-agent/values-telegram-webhook.yaml --wait
```

공개 URL은 HTTPS 443 포트를 쓰며, Ingress는 `/telegram`을 Service 8443과
Pod 수신기로 전달합니다. `TELEGRAM_WEBHOOK_SECRET`은 외부 Secret에 보관하며,
이 오버레이는 대시보드나 일반 웹훅 리스너를 켜지 않습니다.
폴링을 쓰려면 웹훅 URL과 이 선택적 네트워킹 리소스를 생략하세요.

```yaml title="charts/hermes-agent/values-telegram-webhook.yaml"
--8<-- "charts/hermes-agent/values-telegram-webhook.yaml"
```

다른 리스너도 같은 명시적 포트 패턴을 사용하되 어댑터의 바인딩·인증·경로에
맞추세요. 클러스터별 라우팅은 [대시보드 로그인](dashboard.md),
[Ingress](ingress.md), [HTTPRoute](httproute.md),
[NetworkPolicy](networkpolicy.md)를 참고하세요.
