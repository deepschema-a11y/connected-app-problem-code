# drift_check.sh
# Retrieves security metadata and reports differences from the approved branch.
set -euo pipefail
ORG="${1:?usage: drift_check.sh <org-alias>}"
git diff --quiet || { echo "working tree not clean"; exit 2; }
sf project retrieve start --target-org "$ORG" --manifest security/package.xml >/dev/null
if git status --porcelain | grep -q .; then
  git status --porcelain
  git diff --stat
  exit 1
fi
echo "no drift"
