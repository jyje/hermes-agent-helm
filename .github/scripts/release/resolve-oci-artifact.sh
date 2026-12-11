#!/usr/bin/env bash
set -euo pipefail

: "${OCI_REPO:?}" "${CHART_NAME:?}" "${CHART_VERSION:?}"
artifact="$OCI_REPO/$CHART_NAME"
archive="dist/$CHART_NAME-$CHART_VERSION.tgz"
mkdir -p dist

if result=$(helm pull "oci://$artifact" --version "$CHART_VERSION" --destination dist 2>&1); then
  digest=$(awk '/^Digest: / {print $2}' <<< "$result")
  if [[ -z "${RECOVERY_DIGEST:-}" || "$digest" != "$RECOVERY_DIGEST" ]]; then
    echo "::error::The OCI tag already exists. Resume with its original manifest digest; it will not be overwritten." >&2
    exit 1
  fi
  test -s "$archive"
else
  printf '%s\n' "$result" >&2
  if [[ -n "${RECOVERY_DIGEST:-}" ]] || ! grep -Eq 'not found[[:space:]]*$' <<< "$result"; then
    echo "::error::Cannot safely resolve the OCI artifact." >&2
    exit 1
  fi
  helm package charts/hermes-agent --destination dist >&2
  test -s "$archive"
  result=$(helm push "$archive" "oci://$OCI_REPO" 2>&1) || {
    printf '%s\n' "$result" >&2
    exit 1
  }
  digest=$(awk '/^Digest: / {print $2}' <<< "$result")
fi

if [[ ! "$digest" =~ ^sha256:[0-9a-f]{64}$ ]]; then
  echo "::error::Helm did not return a valid manifest digest." >&2
  exit 1
fi
printf 'ref=%s@%s\n' "$artifact" "$digest"
printf 'OCI manifest digest for %s: %s\n' "$CHART_VERSION" "$digest" >&2
