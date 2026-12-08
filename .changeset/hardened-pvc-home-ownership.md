---
"@jyje/hermes-agent-helm": minor
---

Fix(persistence): Support a non-root Hermes home on hardened PVCs

Opt in to `persistence.subPath` when a root-owned PVC mount blocks Gateway attachment under Pod Security Standards `restricted`. The default layout is unchanged, and existing data is not moved.
