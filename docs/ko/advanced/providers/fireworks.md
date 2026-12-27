---
title: Fireworks AI
description: Fireworks의 OpenAI-compatible provider를 사용하는 구성
---

| 필수 Secret | 오버레이 |
| --- | --- |
| `FIREWORKS_API_KEY` | `values-fireworks.yaml` |

## 언제 사용하나요?

Fireworks API key가 필요합니다.

## 설치

```bash
helm upgrade --install hermes-agent ./charts/hermes-agent \
  --namespace hermes-agent --create-namespace \
  -f charts/hermes-agent/values-fireworks.yaml \
  --set-string env.FIREWORKS_API_KEY='<real-value>' --wait
```

둘 이상의 자격 증명이 필요한 예제에서는 모든 값을 `--set-string`으로 전달하거나 `extraEnvFrom`으로 기존 Secret을 참조하세요.

## 배포 전 조정

지원 모델 목록을 확인한 뒤 `config.model.default`를 바꿉니다.

오버레이는 [GLM 5.3 Flash](https://fireworks.ai/models/fireworks/glm-5p3-flash)를
사용합니다. 서버리스 요청과 함수 호출을 지원하는 모델입니다. 가격은 100만 토큰당 입력
$0.15, 출력 $0.50입니다(standard 서버리스 기준, 2026년 12월 27일 확인). 더 큰 모델이
필요하면 `config.model.default`를 `accounts/fireworks/models/glm-5p3`으로 설정하세요.
가격은 입력 $1.40, 출력 $4.40입니다. [Fireworks 가격](https://fireworks.ai/pricing)을
참고하세요.

기존 릴리스에서는 기본값 `bootstrap.overwrite: false`가 PVC의 `config.yaml`을
유지하므로, 오버레이를 업그레이드해도 저장된 모델은 바뀌지 않습니다. Pod에서
`hermes config set model.default accounts/fireworks/models/glm-5p3-flash`를
실행하세요. 이전 오버레이가 사용하던 GLM 5.2는 Fireworks가 2026년 9월 25일부터
[서버리스에서 제외](https://fireworks.ai/models/fireworks/glm-5p2)했습니다.

[원본 YAML 열기](https://github.com/jyje/hermes-agent-helm/blob/main/charts/hermes-agent/values-fireworks.yaml)

## 전체 오버레이

```yaml title="charts/hermes-agent/values-fireworks.yaml"
--8<-- "charts/hermes-agent/values-fireworks.yaml"
```