# fetch_event_logs.sh
# Downloads yesterday's API event log files with the Salesforce CLI and curl.
set -euo pipefail
ORG="${1:?usage: fetch_event_logs.sh <org-alias>}"
info=$(sf org display --target-org "$ORG" --json)
url=$(python3 -c 'import json,sys;print(json.load(sys.stdin)["result"]["instanceUrl"])' <<<"$info")
token=$(python3 -c 'import json,sys;print(json.load(sys.stdin)["result"]["accessToken"])' <<<"$info")
sf data query --target-org "$ORG" --result-format csv --query "
SELECT Id, EventType, LogDate, LogFile FROM EventLogFile
WHERE EventType IN ('API','RestApi','BulkApi') AND LogDate = YESTERDAY" > files.csv
tail -n +2 files.csv | while IFS=, read -r id type date path; do
  curl -s -H "Authorization: Bearer $token" "$url$path" -o "$type-$id.csv"
done
ls -l ./*-0AT*.csv 2>/dev/null || echo "no log files"
