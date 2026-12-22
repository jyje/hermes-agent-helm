---
"@jyje/hermes-agent-helm": patch
---

Documentation(upgrade): Keep LSP settings on Hermes v1.0.8

Hermes v1.0.8 resets `lsp.enabled: true` and `lsp.install_strategy: auto` when `config.yaml` carries no `_config_version`, which is how the chart seeds it. The upgrade notes now show how to keep them.
