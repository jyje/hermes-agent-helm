---
title: OpenAI Codex
description: Discord 또는 Telegram으로 전달한 device code를 이용해 ChatGPT/Codex 계정을 인증합니다.
---

| 필요한 secret | Overlay |
| --- | --- |
| `DISCORD_BOT_TOKEN` | `values-openai-codex.yaml` |
| `TELEGRAM_BOT_TOKEN`, `auth.deviceFlow.notify: telegram`과 함께 | `values-openai-codex.yaml`에 아래 override를 더함 |

## 사용 시점

계정 기반 Codex access에는 이 provider를 사용하세요. `OPENAI_API_KEY`가 필요한
`openai-api`와는 별개입니다. 사용할 수 있는 모델은 인증한 계정의 ChatGPT plan과
live Codex catalog에 따라 달라집니다.

Hermes가 refresh 가능한 자격증명을 `HERMES_HOME/auth.json`에 저장하므로 영속
스토리지가 필요합니다.

## 설치

```bash
helm upgrade --install hermes-codex ./charts/hermes-agent \
  --namespace hermes-codex --create-namespace \
  -f charts/hermes-agent/values-openai-codex.yaml \
  --set-string env.DISCORD_BOT_TOKEN='<real-value>' --wait
```

Discord에 게시된 링크를 열고 일회용 코드를 입력해 OpenAI 로그인을 완료하세요.
이후 Pod 시작 시 init container가 Hermes에게 저장된 자격증명을 검증하거나 갱신하도록
요청하며, 계속 사용할 수 있으면 새 로그인을 건너뜁니다.

```bash
kubectl logs deploy/hermes-codex-hermes-agent -n hermes-codex \
  -c auth-device-login -f
```

## 로그인 코드 만료

코드는 약 15분 동안 유효합니다. 승인하기 전에 만료되면 init container가 타임아웃을
알리고 새 코드를 스스로 요청하므로, 가장 최근 코드를 입력하세요. 실제 실행에서도
첫 코드가 만료된 뒤 두 번째 코드가 오고, 그 코드를 승인해 로그인이 끝났습니다.

## 모델

오버레이는 `gpt-6-luna`를 사용합니다. 이 차트의 실제 확인에서 ChatGPT 계정으로 실행한
모델이고, Hermes는 Free와 Go 요금제에 이 모델을 권합니다. 계정에서 쓸 수 있는지는
요금제에 따라 다릅니다. 다른 모델은 채팅에서 `/model`로 고르세요.

기존 릴리스에서는 기본값 `bootstrap.overwrite: false`가 PVC의 `config.yaml`을
유지하므로, 오버레이를 업그레이드해도 저장된 모델은 바뀌지 않습니다. 모델을 바꾸려면
Pod에서 `hermes config set model.default gpt-6-luna`를 실행하세요. 이전 오버레이가
사용하던 `gpt-5.6-terra`는 더 큰 모델이며, Hermes의 Codex 목록에 아직 남아 있습니다.

## 더 큰 컨텍스트 창

Codex 경로는 대부분의 모델에 272K를 광고합니다. Hermes는 `gpt-6-luna-900k`처럼
`-900k` 접미사로 옵트인하면 약 900K까지 쓸 수 있고, 이때 `compression.threshold_tokens`도
함께 올려야 합니다. 이 접미사는 Hermes의 별칭이지 OpenAI 모델명이 아니며, 창이 크면
구독 사용량을 더 빨리 씁니다. 자세한 내용은 아래 overlay의 주석을 참고하세요.

## Discord 대신 Telegram

`auth.deviceFlow.notify: telegram`으로 설정하고, Discord 값 대신 Telegram 봇 토큰과 홈
채널(`TELEGRAM_BOT_TOKEN`, `TELEGRAM_HOME_CHANNEL`, `TELEGRAM_ALLOWED_USERS`)을
릴리스에 주세요. 그러면 코드가 Telegram 채팅으로 오고, `readyNotify.enabled: true`를 켜면
에이전트가 올라왔을 때 그곳에 한 줄이 옵니다. 실제로 Telegram에서 로그인하고 준비 알림을 받고
`gpt-6-luna`로 응답받는 것을 확인했습니다. 실행해 본 provider와 채널 조합은 README에
정리했습니다.

## 하나의 ChatGPT 계정에 릴리스 여러 개

각 릴리스는 독립적으로 로그인하고 자기 `auth.json`에 자격증명을 보관합니다. 업스트림
문서는 같은 OpenAI 계정으로 두 번 로그인하면 하나의 토큰 계열을 공유하고 OpenAI가 이전
로그인을 폐기한다고 설명합니다. 실제 확인에서는 릴리스 3개가 1분 안에 같은 Plus 계정으로
로그인했고, 각 릴리스에서 `hermes auth refresh openai-codex`를 실행하면 로그인 직후, 1시간
뒤, 하루 뒤 모두 성공했습니다. 그 사이 폐기되는 현상은 나타나지 않았습니다.

- 이 확인에서는 한 계정에 릴리스 여러 개가 문제없이 동작했습니다. 그래도 릴리스마다 계정을
  따로 쓰면 한 로그인의 실패가 다른 릴리스에 영향을 주지 않으니, 팀에서는 가능하면 그렇게
  쓰는 것을 권합니다.
- 어떤 릴리스가 갱신에 실패하기 시작하면, 각 릴리스에서
  `hermes auth refresh openai-codex`를 실행해 어느 로그인이 죽었는지 확인하고 그
  릴리스에서 다시 로그인하세요.
- 하나의 `auth.json`을 여러 릴리스에 복사하지 마세요. 리프레시 토큰은 일회용이라 복사본이
  모두 유효할 수 없습니다.

[원본 YAML 열기](https://github.com/jyje/hermes-agent-helm/blob/main/charts/hermes-agent/values-openai-codex.yaml)

## 전체 overlay

```yaml title="charts/hermes-agent/values-openai-codex.yaml"
--8<-- "charts/hermes-agent/values-openai-codex.yaml"
```
