#!/usr/bin/env bash
# Read-only diagnostics for an existing OpenSEO standalone Docker Compose deployment.
set -uo pipefail

project_dir="${1:-${HOME}/Development/open-seo-local}"
port="${OPENSEO_PORT:-8032}"

if [[ ! -d "$project_dir" || ! -f "$project_dir/compose.yaml" ]]; then
  printf 'OpenSEO compose.yaml not found in %s\n' "$project_dir" >&2
  exit 2
fi
if ! command -v docker >/dev/null 2>&1; then
  echo "Docker CLI not found" >&2
  exit 2
fi
if ! docker info >/dev/null 2>&1; then
  echo "Docker daemon unavailable" >&2
  exit 2
fi

cd "$project_dir" || exit 2
echo "OpenSEO read-only diagnostic — $(date -u '+%Y-%m-%dT%H:%M:%SZ')"
echo "Directory: $project_dir"
echo "Port: $port"
echo "--- Docker Compose services ---"
docker compose ps || true
echo "--- Docker Compose container health and restart counts ---"
# docker compose ps -q limits inspection to this stack, not unrelated containers.
ids="$(docker compose ps -q 2>/dev/null || true)"
if [[ -n "$ids" ]]; then
  while IFS= read -r id; do
    [[ -n "$id" ]] || continue
    docker inspect --format '{{.Name}} state={{.State.Status}} health={{if .State.Health}}{{.State.Health.Status}}{{else}}none{{end}} restarts={{.RestartCount}} exit={{.State.ExitCode}}' "$id" || true
  done <<< "$ids"
fi
echo "--- Application health (HTTP status only) ---"
if [[ "$port" =~ ^[0-9]+$ ]] && (( port >= 1 && port <= 65535 )); then
  curl --silent --show-error --output /dev/null --max-time 8 --write-out 'HTTP %{http_code}\n' "http://127.0.0.1:$port/api/health" || echo 'Health endpoint unreachable'
else
  echo "Invalid OPENSEO_PORT (expected 1-65535)" >&2
fi
echo "--- Known runtime error signatures (filtered; no raw logs or secrets) ---"
# Output only fixed diagnostic categories. Do not print raw logs or the environment.
logs="$(docker compose logs --no-color --tail 150 runtime init storage 2>/dev/null || true)"
for phrase in "SELF-FENCE" "node lease" "Bucket initialization failed" "Runtime did not load the deployment" "OpenSEO initialized and ready"; do
  count="$(printf '%s\n' "$logs" | grep -Fc "$phrase" || true)"
  printf '%s: %s\n' "$phrase" "$count"
done
echo "No configuration values, environment variables, or full logs were printed."
