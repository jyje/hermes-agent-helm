---
"@jyje/hermes-agent-helm": minor
---

Feature(values): Webapp values

Add an opt-in `webapp` block for the Hermes Webapp on port 9120, used by the browser, Hermes Desktop and Hermes Mobile. It sets `config.webapp`, adds the Service port, derives the public URL from an Ingress path to that port, and offers a readiness probe on `/api/health`. Existing `config.webapp` settings keep working and win over the new values. `values-networkpolicy-webapp.yaml` shows the inbound rule. On an existing release, enable it with `--set bootstrap.overwrite=true`, which replaces the `config.yaml` on the volume.
