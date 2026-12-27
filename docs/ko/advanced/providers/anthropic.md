---
title: Anthropic
description: Claude를 Hermes Agent의 기본 모델로 사용하는 구성
---

| 필수 Secret | 오버레이 |
| --- | --- |
| `ANTHROPIC_API_KEY` | `values-anthropic.yaml` |

## 언제 사용하나요?

Anthropic API key와 사용 가능한 Claude 모델이 필요합니다.

## 설치

```bash
helm upgrade --install hermes-agent ./charts/hermes-agent \
  --namespace hermes-agent --create-namespace \
  -f charts/hermes-agent/values-anthropic.yaml \
  --set-string env.ANTHROPIC_API_KEY='<real-value>' --wait
```

둘 이상의 자격 증명이 필요한 예제에서는 모든 값을 `--set-string`으로 전달하거나 `extraEnvFrom`으로 기존 Secret을 참조하세요.

## 배포 전 조정

provider를 `anthropic`으로 두고 Anthropic key를 Secret으로 주입합니다.

오버레이는 `claude-sonnet-5-6`을 사용합니다. 가격은 100만 토큰당 입력 $2, 출력
$10입니다([가격](https://platform.claude.com/docs/en/about-claude/pricing), 2026년
12월 27일 확인). 추론 토큰도 출력으로 계산되며, Sonnet 5.6에서는 추론을 끌 수 없습니다.
더 저렴한 모델이 필요하면 `config.model.default`를 `claude-haiku-5-5`로 설정하세요.
가격은 입력 $0.10, 출력 $0.50부터입니다.

기존 릴리스에서는 기본값 `bootstrap.overwrite: false`가 PVC의 `config.yaml`을
유지하므로, 오버레이를 업그레이드해도 저장된 모델은 바뀌지 않습니다. 모델을 바꾸려면
Pod에서 `hermes config set model.default claude-sonnet-5-6`을 실행하세요. 이전
오버레이가 사용하던 `claude-sonnet-4-6`은 지금도 동작하며, Anthropic은 이 모델을
[2027년 2월 17일 이후](https://platform.claude.com/docs/en/about-claude/model-deprecations)에 종료할 예정입니다.

[원본 YAML 열기](https://github.com/jyje/hermes-agent-helm/blob/main/charts/hermes-agent/values-anthropic.yaml)

## 전체 오버레이

```yaml title="charts/hermes-agent/values-anthropic.yaml"
--8<-- "charts/hermes-agent/values-anthropic.yaml"
```