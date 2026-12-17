---
"@jyje/hermes-agent-helm": patch
---

Documentation(docs): Note that plugins update themselves since Hermes v1.0.4

Add a Hermes v1.0.4 upgrade note: the gateway now updates installed plugins every 24 hours, so pinning the image no longer pins plugin code. The note shows how to turn updates off with `config.plugins.auto_apply` or `config.plugins.auto_update_check_hours`, and mentions the voice-only config schema migration from 57 to 59.
