---
title: GitHub Copilot
description: Discord 또는 Telegram을 통해 GitHub OAuth device login을 완료하는 구성
---

| 필수 Secret | 오버레이 |
| --- | --- |
| `DISCORD_BOT_TOKEN` | `values-github-copilot.yaml` |
| `TELEGRAM_BOT_TOKEN`, `auth.deviceFlow.notify: telegram`과 함께 | `values-github-copilot.yaml`에 아래 override를 더함 |

## 언제 사용하나요?

Discord 또는 Telegram bot과 GitHub Copilot 권한이 필요합니다. 영속 볼륨도 활성화해야 로그인 토큰이 재사용됩니다.

Hermes v0.23.0부터 `copilot` 공급자는
[GitHub Copilot Labs 플러그인](https://github.com/NousResearch/hermes-labs-plugins/pull/34)으로
이동했습니다. Copilot을 선택한 프로필에는 Hermes가 플러그인을 자동으로 설치합니다.
외부 트래픽을 제한한다면 Copilot API뿐 아니라 처음 시작할 때 플러그인 카탈로그와
GitHub 소스에도 접근할 수 있어야 합니다.

`config.model.provider: copilot`은 그대로 사용하세요. 차트의 기기 로그인은
Hermes 볼륨에 `COPILOT_GITHUB_TOKEN`을 저장하고, 플러그인도 같은 키를 읽습니다.
다른 머신의 GitHub 또는 Copilot CLI에만 로그인이 저장돼 있다면 차트의 기기
로그인으로 인증하세요.

## 설치

```bash
helm upgrade --install hermes-agent ./charts/hermes-agent \
  --namespace hermes-agent --create-namespace \
  -f charts/hermes-agent/values-github-copilot.yaml \
  --set-string env.DISCORD_BOT_TOKEN='<real-value>' --wait
```

둘 이상의 자격 증명이 필요한 예제에서는 모든 값을 `--set-string`으로 전달하거나 `extraEnvFrom`으로 기존 Secret을 참조하세요.

## 배포 전 조정

초기 pod 로그 또는 Discord 안내에 나온 device code를 GitHub에서 승인합니다.

## 모델

오버레이는 `mai-code-2-flash`(MAI Code 2 Flash)를 사용합니다. 2026-11-29에 Hermes
`v0.23.5`와 Copilot Pro 계정으로 chat 한 턴과 terminal 도구 호출을 확인했습니다. 다른
모델은 호출하지 않았고, Copilot Free에서는 확인하지 않았습니다.

같은 계정의 모델 목록은 55개 항목을 돌려줬고, 그중 16개가 Hermes 모델 선택 목록에
있었습니다. 일부를 옮기면 다음과 같습니다. 가격은 프로모션 적용 전 100만 토큰당
입력 / 출력 USD 정가입니다.

| 모델 ID | 분류 | 가격 | Free 표시 |
| --- | --- | --- | --- |
| `mai-code-2-flash` | lightweight | 0.10 / 0.50 | 예 |
| `gpt-6-luna` | lightweight | 0.10 / 0.50 | 예 |
| `claude-haiku-5.5` | lightweight | 0.10 / 0.50 | 아니요 |
| `mai-code-2` | powerful | 1.00 / 5.00 | 아니요 |
| `gemini-3.8-flash` | versatile | 0.75 / 3.75 | 아니요 |
| `claude-sonnet-5.5` | versatile | 2.00 / 10.00 | 아니요 |

"Free 표시"는 카탈로그가 알려 주는 값이며 시험 결과가 아닙니다. 목록에 있다고 호출이
성공한다는 보장도 없습니다. 이전 예제 모델인 `gpt-4o`는 이 Pro 계정의 선택 목록에 더는
없습니다. Copilot Free에서는 2026-11-18에 Hermes `v0.23.2`로 응답한 기록이
있습니다([#447](https://github.com/jyje/hermes-agent-helm/issues/447)).

모델을 바꾸려면 `config.model.default`를 설정합니다. 기존 릴리스에서는 기본값
`bootstrap.overwrite: false`가 PVC의 `config.yaml`을 유지하므로, 오버레이를
업그레이드해도 저장된 모델은 바뀌지 않습니다. Hermes에서 바꾸거나 그 파일을 직접
수정하세요.

## 이후 시작

토큰은 영속 볼륨의 `HERMES_HOME/.env`에 저장됩니다. 이후 시작에서는 init container가
`https://api.github.com/user`로 토큰을 확인하고, 아직 동작하면 로그인을 건너뜁니다.
확인 엔드포인트가 HTTP 401 또는 403을 반환하면 init container가 기기 로그인을 다시
시작합니다. 이 확인은 Copilot 플랜과 무관합니다. 1.18.0까지의 차트는
`copilot_internal/v2/token`을 확인했는데, Copilot Free 계정에서 유효한 토큰에도
403을 돌려줘서 재시작할 때마다 새 코드를 요구했습니다
([#349](https://github.com/jyje/hermes-agent-helm/issues/349)). `validateUrl`을 바꾼다면
사용 가능한 토큰에는 200을, 다시 로그인해야 하는 경우에만 401 또는 403을 반환하는
엔드포인트를 사용하세요.

## Discord 대신 Telegram

`auth.deviceFlow.notify: telegram`으로 설정하고, Discord 값 대신 Telegram 봇 토큰과 홈
채널(`TELEGRAM_BOT_TOKEN`, `TELEGRAM_HOME_CHANNEL`, `TELEGRAM_ALLOWED_USERS`)을
릴리스에 주세요. 그러면 코드가 Telegram 채팅으로 오고, `readyNotify.enabled: true`를 켜면
에이전트가 올라왔을 때 그곳에 한 줄이 옵니다. 이전에 Copilot Free 계정에서 라이브로 확인했을 때
로그인이 끝났고 준비 알림이 왔으며 `gpt-4o`로 응답했습니다. 어떤 모델이 되는지는 GitHub
플랜에 따릅니다.

[원본 YAML 열기](https://github.com/jyje/hermes-agent-helm/blob/main/charts/hermes-agent/values-github-copilot.yaml)

## 전체 오버레이

```yaml title="charts/hermes-agent/values-github-copilot.yaml"
--8<-- "charts/hermes-agent/values-github-copilot.yaml"
```
