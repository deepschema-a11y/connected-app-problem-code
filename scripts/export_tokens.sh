# export_tokens.sh
# Exports the token inventory with the Salesforce CLI. Run against an org you are signed in to.
set -euo pipefail
ORG="${1:?usage: export_tokens.sh <org-alias>}"
sf data query --target-org "$ORG" --result-format csv --query "
SELECT AppName, User.Username, User.Profile.Name, User.IsActive,
       CreatedDate, LastUsedDate, UseCount
FROM OauthToken" > tokens.csv
wc -l tokens.csv
