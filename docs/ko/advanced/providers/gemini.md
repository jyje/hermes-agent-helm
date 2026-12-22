---
title: Google Gemini
description: Google AI Studio Gemini API를 사용하는 구성
---

| 필수 Secret | 오버레이 |
| --- | --- |
| `GOOGLE_API_KEY` | `values-gemini.yaml` |

## 언제 사용하나요?

Google AI Studio API key가 필요합니다.

## 설치

```bash
helm upgrade --install hermes-agent ./charts/hermes-agent \
  --namespace hermes-agent --create-namespace \
  -f charts/hermes-agent/values-gemini.yaml \
  --set-string env.GOOGLE_API_KEY='<real-value>' --wait
```

둘 이상의 자격 증명이 필요한 예제에서는 모든 값을 `--set-string`으로 전달하거나 `extraEnvFrom`으로 기존 Secret을 참조하세요.

## 배포 전 조정

Gemini 모델 ID와 API key를 환경에 맞게 조정합니다.

오버레이는 [`gemini-helium`](https://ai.google.dev/gemini-api/docs/models/gemini-helium)을
사용합니다. Google이 2026년 12월 18일에 출시한 정식(stable) 모델입니다. 이 모델의
추론 단계는 Hermes v1.0.8부터 지원하므로 v1.0.8 이상이 필요합니다.

Helium의 가격은 100만 토큰당 입력 $1.50, 출력 $7.50입니다(유료 standard 기준,
2026년 12월 22일 확인). 추론 토큰도 출력으로 계산됩니다. 더 저렴한 모델이 필요하면
`config.model.default`를 `gemini-3.5-flash-lite`로 설정하세요.
[Gemini API 가격](https://ai.google.dev/gemini-api/docs/pricing)을 참고하세요.

기존 릴리스에서는 기본값 `bootstrap.overwrite: false`가 PVC의 `config.yaml`을
유지하므로, 오버레이를 업그레이드해도 저장된 모델은 바뀌지 않습니다.
`model.default`는 Hermes에서 바꾸거나 그 파일을 직접 수정하세요. 이전 오버레이가
사용하던 `gemini-2.5-flash`는 Google이
[2026년 12월 1일에 종료](https://ai.google.dev/gemini-api/docs/deprecations)했습니다.
지금은 해당 요청이 `gemini-3.5-flash-lite`로 전달되고 그 모델의 요금이 적용됩니다.

[원본 YAML 열기](https://github.com/jyje/hermes-agent-helm/blob/main/charts/hermes-agent/values-gemini.yaml)

## 전체 오버레이

```yaml title="charts/hermes-agent/values-gemini.yaml"
--8<-- "charts/hermes-agent/values-gemini.yaml"
```