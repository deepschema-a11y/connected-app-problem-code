# login.sh
# Signs the pipeline in with the JWT bearer flow and removes the key afterwards.
set -euo pipefail
umask 077
key=$(mktemp)
trap 'rm -f "$key"' EXIT
printf '%s\n' "$SF_JWT_KEY" > "$key"
sf org login jwt --client-id "$SF_KEY" --jwt-key-file "$key" \
  --username "$SF_USER" --alias target --set-default
