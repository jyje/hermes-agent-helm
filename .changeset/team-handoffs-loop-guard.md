---
"@jyje/hermes-agent-helm": patch
---

Fix(team): Consecutive team handoffs on Hermes v1.0.0 and later

Set `gateway.bot_loop_guard` defaults in team mode so that a member no longer ignores every handoff after the first one. Existing volumes with `bootstrap.overwrite: false` need the two commands in the upgrade notes. The Telegram team examples also stop setting `TELEGRAM_GROUP_ALLOWED_CHATS`, which let everyone in the group start work.
