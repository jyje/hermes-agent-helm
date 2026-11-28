---
"@jyje/hermes-agent-helm": patch
---

Fix(copilot): Use MAI Code 2 Flash in the GitHub Copilot example

Use `mai-code-2-flash` instead of `gpt-4o` in the Copilot overlay and its Argo CD example. It passed a chat turn and a tool call on Copilot Pro and was not checked on Copilot Free. The guide lists other model IDs from the Pro catalog and notes that an existing release keeps its persisted model.
