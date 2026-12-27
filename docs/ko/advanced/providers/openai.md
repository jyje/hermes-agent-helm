---
title: OpenAI
description: OpenAI API로 가장 빠르게 시작하는 기본 provider 구성
---

| 필수 Secret | 오버레이 |
| --- | --- |
| `OPENAI_API_KEY` | `values-openai.yaml` |

## 언제 사용하나요?

OpenAI 계정과 API key가 필요합니다. 처음 설치하거나 범용 기준 구성이 필요할 때 선택합니다.

## 설치

```bash
helm upgrade --install hermes-agent ./charts/hermes-agent \
  --namespace hermes-agent --create-namespace \
  -f charts/hermes-agent/values-openai.yaml \
  --set-string env.OPENAI_API_KEY='<real-value>' --wait
```

둘 이상의 자격 증명이 필요한 예제에서는 모든 값을 `--set-string`으로 전달하거나 `extraEnvFrom`으로 기존 Secret을 참조하세요.

## 배포 전 조정

OpenAI 모델 ID와 key만 실제 값으로 바꾸면 됩니다.

오버레이는 [`gpt-6-luna`](https://developers.openai.com/api/docs/models/gpt-6-luna)를 사용합니다.
가격은 100만 토큰당 입력 $0.10, 출력 $0.50입니다(standard 기준, 2026년 12월 27일
확인). 추론 토큰도 출력으로 계산됩니다. OpenAI의 무료 사용 등급에서는 이 모델을 쓸 수
없습니다.

Hermes는 Responses API로 OpenAI를 호출합니다. Luna는 이 API에서 추론을 켠 채로 함수를
호출할 수 있지만, Chat Completions에서는 그렇지 않습니다.

기존 릴리스에서는 기본값 `bootstrap.overwrite: false`가 PVC의 `config.yaml`을
유지하므로, 오버레이를 업그레이드해도 저장된 모델은 바뀌지 않습니다. Pod에서
`hermes config set model.default gpt-6-luna`를 실행하세요. 이전 오버레이가 사용하던
`gpt-4o-mini`는 OpenAI가 [2027년 1월 14일에 종료](https://developers.openai.com/api/docs/deprecations)합니다.

[원본 YAML 열기](https://github.com/jyje/hermes-agent-helm/blob/main/charts/hermes-agent/values-openai.yaml)

## 전체 오버레이

```yaml title="charts/hermes-agent/values-openai.yaml"
--8<-- "charts/hermes-agent/values-openai.yaml"
```