#!/usr/bin/env bash
# provider-plugin scenario: install with a provider that Hermes ships as a plugin
# and downloads at first start (Google Gemini since v1.0.0). Checks that the
# plugin lands in the volume and that a request gets as far as Google's rejection
# of the dummy key. No secret is needed. The download and the request depend on
# hosts outside the cluster: when those cannot be reached, the check is skipped
# with a notice instead of failing.
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=.github/scripts/lib.sh
source "$SCRIPT_DIR/lib.sh"

# reachable <url>: any HTTP answer from inside the pod counts, whatever its status.
reachable() {
  kubectl exec -n "$NS" "$pod" -- python3 -c '
import sys, urllib.error, urllib.request
try:
    urllib.request.urlopen(sys.argv[1], timeout=15)
except urllib.error.HTTPError:
    pass
' "$1" >/dev/null 2>&1
}

# skip_unless_reachable <url>...: passes over the scenario when none answers.
skip_unless_reachable() {
  local url
  for url in "$@"; do
    if reachable "$url"; then
      return 0
    fi
  done
  echo "::notice::[$NS] provider-plugin skipped: cannot reach $*"
  exit 0
}

plugin_enabled() {
  kubectl exec -n "$NS" "$pod" -- env COLUMNS=250 hermes plugins list 2>/dev/null \
    | grep -E '(^|[^[:alnum:]_-])google[[:space:]]+[^[:space:]]+[[:space:]]+enabled' >/dev/null
}

echo "[$NS] installing with values-gemini.yaml and its dummy key"
helm upgrade --install hermes-agent charts/hermes-agent \
  --namespace "$NS" --create-namespace \
  -f charts/hermes-agent/values-gemini.yaml \
  --wait --timeout 5m
wait_for_hermes_startup
pod="$(pod_name)"

installed=false
for _ in $(seq 1 30); do
  if plugin_enabled; then
    installed=true
    break
  fi
  sleep 4
done

if [ "$installed" != true ]; then
  skip_unless_reachable https://hermes-assets.nousresearch.com/api/plugin-catalog.json \
    https://hermes-agent.nousresearch.com/docs/api/plugin-catalog.json
  skip_unless_reachable https://github.com/NousResearch/hermes-official-plugins
  echo "::error::[$NS] the google plugin was not installed although its download hosts answer"
  kubectl exec -n "$NS" "$pod" -- hermes plugins list || true
  kubectl logs -n "$NS" "$pod" --tail=100 || true
  exit 1
fi
echo "[$NS] the google plugin is installed and enabled"

# shellcheck disable=SC2016
if ! kubectl exec -n "$NS" "$pod" -- sh -c 'test -d "${HERMES_HOME:-/opt/data}/plugins/google"'; then
  echo "::error::[$NS] the google plugin is not under HERMES_HOME/plugins, so it would not survive a restart"
  exit 1
fi
echo "[$NS] the plugin is stored in the volume"

skip_unless_reachable https://generativelanguage.googleapis.com/
reply="$(timeout -k 15 180 kubectl exec -n "$NS" "$pod" -- \
  hermes chat --quiet -q ping --max-turns 1 2>&1)" || true
printf '%s\n' "$reply"
if ! printf '%s\n' "$reply" | grep -F 'API key not valid' >/dev/null; then
  echo "::error::[$NS] the request did not reach Google's invalid-key rejection"
  exit 1
fi
echo "[$NS] the request reached Google and the dummy key was rejected"
