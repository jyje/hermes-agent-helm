---
title: DeepInfra
description: DeepInfra OpenAI-compatible endpoint에 연결하는 구성
---

| 필수 Secret | 오버레이 |
| --- | --- |
| `DEEPINFRA_API_KEY` | `values-deepinfra.yaml` |

## 언제 사용하나요?

DeepInfra API key와 해당 endpoint에서 제공하는 모델 ID가 필요합니다.

## 설치

```bash
helm upgrade --install hermes-agent ./charts/hermes-agent \
  --namespace hermes-agent --create-namespace \
  -f charts/hermes-agent/values-deepinfra.yaml \
  --set-string env.DEEPINFRA_API_KEY='<real-value>' --wait
```

둘 이상의 자격 증명이 필요한 예제에서는 모든 값을 `--set-string`으로 전달하거나 `extraEnvFrom`으로 기존 Secret을 참조하세요.

## 배포 전 조정

모델은 DeepInfra `/v1/openai/models` 목록에서 선택합니다.

오버레이는 도구 호출을 지원하는
[DeepSeek V4.1 Flash 1214](https://deepinfra.com/deepseek-ai/DeepSeek-V4.1-Flash-1214)를
사용합니다. 가격은 100만 토큰당 입력 $0.098, 출력 $0.294입니다(2026년 12월 27일 확인).
이전 모델인 `deepseek-ai/DeepSeek-V4-Flash`도 입력 $0.09, 출력 $0.18로 계속 쓸 수
있습니다.

기존 릴리스에서는 기본값 `bootstrap.overwrite: false`가 PVC의 `config.yaml`을
유지하므로, 오버레이를 업그레이드해도 저장된 모델은 바뀌지 않습니다. 모델을 바꾸려면
Pod에서 `hermes config set model.default deepseek-ai/DeepSeek-V4.1-Flash-1214`를 실행하세요.

[원본 YAML 열기](https://github.com/jyje/hermes-agent-helm/blob/main/charts/hermes-agent/values-deepinfra.yaml)

## 전체 오버레이

```yaml title="charts/hermes-agent/values-deepinfra.yaml"
--8<-- "charts/hermes-agent/values-deepinfra.yaml"
```