#!/usr/bin/env bash
set -euo pipefail

: "${OCI_REF:?}" "${GITHUB_WORKFLOW_REF:?}"
[[ "$OCI_REF" =~ @sha256:[0-9a-f]{64}$ ]] || exit 1

verify() {
  timeout 60s cosign verify \
    --certificate-identity "https://github.com/$GITHUB_WORKFLOW_REF" \
    --certificate-oidc-issuer https://token.actions.githubusercontent.com \
    "$OCI_REF" >/dev/null
}

if verify; then
  exit 0
fi

for attempt in 1 2 3; do
  if timeout 90s cosign sign --yes "$OCI_REF"; then
    for check in 1 2 3 4 5; do
      if verify; then exit 0; fi
      if [[ "$check" != 5 ]]; then sleep "$((check * 5))"; fi
    done
    break
  fi
  if [[ "$attempt" != 3 ]]; then
    echo "::warning::Cosign signing failed for $OCI_REF; retrying with a fresh signing attempt." >&2
    sleep "$((attempt * 15))"
    if verify; then exit 0; fi
  fi
done
echo "::error::No verified OCI signature for $OCI_REF. Resume publication using this digest." >&2
exit 1
