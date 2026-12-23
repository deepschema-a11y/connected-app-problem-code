# export_case_text.sh
# Exports recent case text for scanning. Delete the files when you finish.
set -euo pipefail
ORG="${1:?usage: export_case_text.sh <org-alias>}"
umask 077
sf data query --target-org "$ORG" --result-format csv --query \
  "SELECT Id, Subject, Description FROM Case WHERE CreatedDate = LAST_N_DAYS:365" > cases.csv
sf data query --target-org "$ORG" --result-format csv --query \
  "SELECT Id, CommentBody FROM CaseComment WHERE CreatedDate = LAST_N_DAYS:365" > comments.csv
