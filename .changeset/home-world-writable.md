---
"@jyje/hermes-agent-helm": patch
---

Fix(persistence): Keep hermes chat working on world-writable volumes

Remove group and other write access from `HERMES_HOME` at startup when the volume (for example `local-path` or `emptyDir`) left it world-writable and the runtime user owns it. Containers that wrote into that directory as a different user need their own directory.
