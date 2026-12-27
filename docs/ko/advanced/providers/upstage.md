---
title: Upstage Solar
description: Upstage Solar provider를 사용하는 구성
---

| 필수 Secret | 오버레이 |
| --- | --- |
| `UPSTAGE_API_KEY` | `values-upstage.yaml` |

## 언제 사용하나요?

Upstage API key가 필요합니다.

## 설치

```bash
helm upgrade --install hermes-agent ./charts/hermes-agent \
  --namespace hermes-agent --create-namespace \
  -f charts/hermes-agent/values-upstage.yaml \
  --set-string env.UPSTAGE_API_KEY='<real-value>' --wait
```

둘 이상의 자격 증명이 필요한 예제에서는 모든 값을 `--set-string`으로 전달하거나 `extraEnvFrom`으로 기존 Secret을 참조하세요.

## 배포 전 조정

Solar 모델 ID와 key를 설정합니다.

오버레이는 Solar Mini 4.5의 정식 버전인
[`solar-mini-4-5`](https://console.upstage.ai/docs/models/solar-mini-4-5)를 사용합니다.
정가는 100만 토큰당 입력 $0.10, 출력 $0.40입니다(2026년 12월 27일 확인). 더 큰 호스팅
모델이 필요하면 `solar-pro-4`를 사용하세요. key로 쓸 수 있는 ID는
`GET https://api.upstage.ai/v1/models`로 확인하세요.

기존 릴리스에서는 기본값 `bootstrap.overwrite: false`가 PVC의 `config.yaml`을
유지하므로, 오버레이를 업그레이드해도 저장된 모델은 바뀌지 않습니다.
Pod에서 `hermes config set model.default solar-mini-4-5`를 실행하세요. 이전 오버레이가
사용하던 `solar-mini-4-5-preview`는 이제 Upstage가 정식 버전으로 연결합니다. Argo CD
예제가 사용하던 `solar-open2`는 Upstage가 [2026년 8월 12일에 API 제공을 종료](https://console.upstage.ai/docs/models/history)했습니다.

[원본 YAML 열기](https://github.com/jyje/hermes-agent-helm/blob/main/charts/hermes-agent/values-upstage.yaml)

## 전체 오버레이

```yaml title="charts/hermes-agent/values-upstage.yaml"
--8<-- "charts/hermes-agent/values-upstage.yaml"
```