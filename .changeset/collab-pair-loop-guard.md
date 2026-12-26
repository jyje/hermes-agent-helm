---
"@jyje/hermes-agent-helm": patch
---

Fix(examples): Discord collaboration pairs keep handing off on Hermes v1.0.0 and later

Set `gateway.bot_loop_guard` in `values-multi-agent-collab.yaml` and the ArgoCD `hermes-collab-pair.yaml`, so that an agent no longer ignores every handoff after the first one in a thread. If you run a copy of these examples, add `bot_replies_expect_reply: true` and `max_hops: 20` to both agents. The upgrade notes list the commands for an existing volume.
