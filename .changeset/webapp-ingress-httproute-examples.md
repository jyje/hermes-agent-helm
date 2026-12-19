---
"@jyje/hermes-agent-helm": minor
---

Feature(values): Add Webapp Ingress and HTTPRoute examples

Add `values-webapp-ingress.yaml` and `values-webapp-httproute.yaml` to expose the Hermes Webapp (port 9120) with password sign-in, `config.webapp.public_url` and a trusted proxy. The listener guide now has a Gateway API HTTPRoute section and an updated Ingress check. Both routes were re-checked with Hermes v1.0.3: signed-out requests go to sign-in, session cookies are `Secure` and `HttpOnly` behind a trusted proxy, and a WebSocket upgrade works with a single-use ticket.
