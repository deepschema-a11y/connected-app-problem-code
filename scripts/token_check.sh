# token_check.sh
# Requests a token with the client credentials flow and prints who it acts as.
set -euo pipefail
: "${SF_HOST:?}" "${SF_KEY:?}" "${SF_SECRET:?}"
curl -s "https://$SF_HOST/services/oauth2/token" \
  --data-urlencode "grant_type=client_credentials" \
  --data-urlencode "client_id=$SF_KEY" \
  --data-urlencode "client_secret=$SF_SECRET" |
python3 -c '
import json, sys
r = json.load(sys.stdin)
print(r.get("error_description") or r.get("id"))
'
