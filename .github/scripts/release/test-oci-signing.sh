#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OCI_REF="ghcr.io/example/chart@sha256:$(printf '%064d' 1)"
export GITHUB_WORKFLOW_REF=example/chart/.github/workflows/release-chart.yaml@refs/heads/main
export COSIGN_CALLS
COSIGN_CALLS=$(mktemp)
trap 'rm -f -- "$COSIGN_CALLS"' EXIT

sleep() { :; }
timeout() {
  shift
  [[ "$1" == cosign && "${!#}" == "$OCI_REF" ]] || return 2
  echo "$2" >> "$COSIGN_CALLS"
  case "$2" in
    verify)
      [[ "$MODE" == existing || ( "$MODE" == recovered && $(grep -c '^sign$' "$COSIGN_CALLS") == 2 ) ]]
      ;;
    sign)
      [[ "$MODE" == recovered && $(grep -c '^sign$' "$COSIGN_CALLS") == 2 ]]
      ;;
    *) return 2 ;;
  esac
}
export -f sleep timeout

export MODE=existing
bash sign-oci-artifact.sh
[[ "$(cat "$COSIGN_CALLS")" == verify ]]
: > "$COSIGN_CALLS"
MODE=recovered
bash sign-oci-artifact.sh
[[ "$(grep -c '^sign$' "$COSIGN_CALLS")" == 2 ]]
: > "$COSIGN_CALLS"
MODE=unavailable
if bash sign-oci-artifact.sh; then exit 1; fi
[[ "$(grep -c '^sign$' "$COSIGN_CALLS")" == 3 ]]
echo 'Existing signature, signing retry, and fail-closed cases passed.'

script="$PWD/resolve-oci-artifact.sh"
scratch=$(mktemp -d)
trap 'rm -f -- "$COSIGN_CALLS" "$scratch/dist/chart-1.0.0.tgz"; rmdir "$scratch/dist" "$scratch"' EXIT
cd "$scratch"
export OCI_REPO=ghcr.io/example CHART_NAME=chart CHART_VERSION=1.0.0
export DIGEST="${OCI_REF#*@}"
helm() {
  case "$1:$MODE" in
    pull:new) echo 'manifest not found' >&2; return 1 ;;
    pull:denied) echo 'unauthorized' >&2; return 1 ;;
    pull:*) touch dist/chart-1.0.0.tgz; echo fixture >dist/chart-1.0.0.tgz; echo "Digest: $DIGEST" ;;
    package:new) echo fixture >dist/chart-1.0.0.tgz ;;
    push:new) echo "Digest: $DIGEST" ;;
    *) return 2 ;;
  esac
}
export -f helm
[[ "$(MODE=new bash "$script")" == "ref=$OCI_REF" ]]
[[ "$(MODE=existing RECOVERY_DIGEST="$DIGEST" bash "$script")" == "ref=$OCI_REF" ]]
if MODE=existing bash "$script"; then exit 1; fi
if MODE=existing RECOVERY_DIGEST=sha256:wrong bash "$script"; then exit 1; fi
if MODE=denied bash "$script"; then exit 1; fi
echo 'Fresh publication, matching recovery, mismatch and registry errors passed.'
