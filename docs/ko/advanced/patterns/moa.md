---
title: Mixture of Agents
description: 여러 reference model과 aggregator model을 결합하는 구성
---

| 필수 Secret | 오버레이 |
| --- | --- |
| `OPENROUTER_API_KEY` | `values-moa.yaml` |

## 언제 사용하나요?

Hermes image v2026.7.1 이상과 각 preset provider의 key가 필요합니다.

## 설치

```bash
helm upgrade --install hermes-agent ./charts/hermes-agent \
  --namespace hermes-agent --create-namespace \
  -f charts/hermes-agent/values-moa.yaml \
  --set-string env.OPENROUTER_API_KEY='<real-value>' --wait
```

둘 이상의 자격 증명이 필요한 예제에서는 모든 값을 `--set-string`으로 전달하거나 `extraEnvFrom`으로 기존 Secret을 참조하세요.

## 배포 전 조정

preset의 reference·aggregator model을 워크로드에 맞게 교체합니다.

preset은 `deepseek/deepseek-v4-pro`와 `qwen/qwen4-max`에 질문하고,
`anthropic/claude-opus-5.6`이 두 답을 종합합니다. 매 턴 세 모델을 모두 호출하므로
[OpenRouter](https://openrouter.ai/models)에서 가격을 먼저 확인하세요.

이전 오버레이가 사용하던 `qwen/qwen3-max`는 이제 OpenRouter 목록에 없습니다. 기본값
`bootstrap.overwrite: false`에서는 기존 릴리스에 이전 preset이 남아 있으므로, PVC의
`config.yaml`에서 `moa.presets`를 직접 수정하세요.

[원본 YAML 열기](https://github.com/jyje/hermes-agent-helm/blob/main/charts/hermes-agent/values-moa.yaml)

## 전체 오버레이

```yaml title="charts/hermes-agent/values-moa.yaml"
--8<-- "charts/hermes-agent/values-moa.yaml"
```