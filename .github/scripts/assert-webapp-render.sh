#!/usr/bin/env bash
# Render-only assertions for the `webapp` values block (#524).
# No cluster and no secrets, so it is safe for fork PRs. Run it locally with:
#   bash .github/scripts/assert-webapp-render.sh
set -euo pipefail

chart=charts/hermes-agent
base=(--set-string env.OPENAI_API_KEY=sk-test)
on=(--set webapp.enabled=true)
svc=(--set service.enabled=true)
dash=(--set dashboard.enabled=true --set dashboard.auth.provider=external)
ingress=("${svc[@]}" --set ingress.enabled=true
  --set 'ingress.hosts[0].host=hermes.example.com'
  --set 'ingress.hosts[0].paths[0].path=/' --set 'ingress.hosts[0].paths[0].pathType=Prefix')
webapp_path=(--set 'ingress.hosts[0].paths[0].port=9120')
tls=(--set 'ingress.tls[0].secretName=tls')

render() { helm template t "$chart" "${base[@]}" "$@"; }
fail() { echo "::error::webapp render: $*"; exit 1; }
# check <label> <yq expression that must be true>; reads YAML on stdin
check() { [ "$(yq "$2" -)" = true ] || fail "$1"; }
config() { yq -e 'select(.kind == "ConfigMap").data."config.yaml"'; }
container() { yq -e 'select(.kind == "Deployment").spec.template.spec.containers[0]'; }
service() { helm template t "$chart" "${base[@]}" "${svc[@]}" "$@" --show-only templates/service.yaml; }

echo "the Webapp is off by default"
render | config | check "config.webapp rendered while off" 'has("webapp") | not'
service | check "legacy Service port changed" '[.spec.ports[].port] | (length == 1 and .[0] == 9119)'

echo "enabling it renders config.webapp, and explicit config.webapp keys win"
render "${on[@]}" | config | check "defaults" \
  '.webapp.enabled == true and .webapp.host == "0.0.0.0" and .webapp.port == 9120 and (.webapp | has("public_url") | not)'
render "${on[@]}" --set-string webapp.publicUrl=https://a.example --set-string config.webapp.public_url=https://b.example \
  --set config.webapp.host=127.0.0.1 | config \
  | check "config.webapp must win" '.webapp.public_url == "https://b.example" and .webapp.host == "127.0.0.1"'

echo "Service ports: Webapp alone, with the dashboard, and an explicit list"
service "${on[@]}" | check "Webapp only" '[.spec.ports[].port] | (length == 1 and .[0] == 9120)'
service "${on[@]}" "${dash[@]}" | check "dashboard and Webapp" '[.spec.ports[].port] | (length == 2 and .[0] == 9119 and .[1] == 9120)'
service "${on[@]}" --set config.webapp.port=9200 | check "config.webapp.port" '.spec.ports[0].port == 9200 and .spec.ports[0].targetPort == 9200'
service "${on[@]}" --set 'service.ports[0].name=x' --set 'service.ports[0].port=1234' \
  | check "explicit list" '[.spec.ports[].port] | (length == 1 and .[0] == 1234)'

echo "public_url is derived only from an Ingress path to the Webapp port"
render "${on[@]}" "${ingress[@]}" "${webapp_path[@]}" "${tls[@]}" | config \
  | check "https" '.webapp.public_url == "https://hermes.example.com"'
render "${on[@]}" "${ingress[@]}" "${webapp_path[@]}" | config | check "http" '.webapp.public_url == "http://hermes.example.com"'
render "${on[@]}" "${ingress[@]}" "${tls[@]}" | config | check "path to another port" '.webapp | has("public_url") | not'

echo "trusted proxies of both blocks merge, and config.dashboard.trusted_proxies wins"
proxies=(--set 'webapp.trustedProxies[0]=192.0.2.10/32')
render "${on[@]}" "${proxies[@]}" | config | check "Webapp only" '.dashboard.trusted_proxies[0] == "192.0.2.10/32"'
render "${on[@]}" "${proxies[@]}" "${dash[@]}" --set 'dashboard.trustedProxies[0]=192.0.2.10/32' \
  --set 'dashboard.trustedProxies[1]=192.0.2.11/32' | config | check "merge" '.dashboard.trusted_proxies | length == 2'
render "${on[@]}" "${proxies[@]}" --set 'config.dashboard.trusted_proxies[0]=192.0.2.99/32' | config \
  | check "explicit config" '.dashboard.trusted_proxies | (length == 1 and .[0] == "192.0.2.99/32")'

echo "readiness probe: opt-in, ahead of the dashboard probe, behind probes.readiness"
probe=(--set webapp.readinessProbe.enabled=true)
render "${on[@]}" | container | check "opt-in" 'has("readinessProbe") | not'
render "${probe[@]}" | container | check "off with the Webapp" 'has("readinessProbe") | not'
render "${on[@]}" "${probe[@]}" "${dash[@]}" | container \
  | check "health endpoint" '.readinessProbe.httpGet.path == "/api/health" and .readinessProbe.httpGet.port == 9120'
render "${on[@]}" "${probe[@]}" --set probes.readiness.tcpSocket.port=1 | container \
  | check "probes.readiness must win" '.readinessProbe.tcpSocket.port == 1 and (.readinessProbe | has("httpGet") | not)'

echo "release notes warn about a missing trusted proxy behind HTTPS only"
notes() { helm install t "$chart" --dry-run=client "${base[@]}" "$@" 2>&1 | sed -n '/^NOTES:/,$p'; }
https=("${on[@]}" --set-string webapp.publicUrl=https://hermes.example.com)
notes "${https[@]}" | grep 'the Webapp is served at' >/dev/null || fail "no warning for https without a trusted proxy"
if notes "${https[@]}" "${proxies[@]}" | grep 'the Webapp is served at' >/dev/null; then fail "warning despite a trusted proxy"; fi
if notes "${on[@]}" | grep 'the Webapp is served at' >/dev/null; then fail "warning without https"; fi

echo "the Webapp NetworkPolicy overlay allows only port 9120"
overlay="$chart/values-networkpolicy-webapp.yaml"
helm template t "$chart" -f "$overlay" --show-only templates/networkpolicy.yaml \
  | check "overlay" '(.spec.ingress | length) == 1 and (.spec.ingress[0].ports | length) == 1 and .spec.ingress[0].ports[0].port == 9120'
helm template t "$chart" -f "$overlay" | config | check "overlay URL" '.webapp.public_url == "https://webapp.example.com"'

echo "webapp render assertions passed"
