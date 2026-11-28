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

오버레이는 `solar-mini-4-5-preview`(Solar Mini 4.5)를 사용합니다. 프리뷰 모델이라
Upstage가 이름을 바꾸거나 종료할 수 있습니다. key로 쓸 수 있는 ID는
`GET https://api.upstage.ai/v1/models`로 확인하세요. 더 큰 호스팅 모델이 필요하면
`solar-pro4`를 사용하세요.

기존 릴리스에서는 기본값 `bootstrap.overwrite: false`가 PVC의 `config.yaml`을
유지하므로, 오버레이를 업그레이드해도 저장된 모델은 바뀌지 않습니다.
`model.default`는 Hermes에서 바꾸거나 그 파일을 직접 수정하세요.

[원본 YAML 열기](https://github.com/jyje/hermes-agent-helm/blob/main/charts/hermes-agent/values-upstage.yaml)

## 전체 오버레이

```yaml title="charts/hermes-agent/values-upstage.yaml"
--8<-- "charts/hermes-agent/values-upstage.yaml"
```