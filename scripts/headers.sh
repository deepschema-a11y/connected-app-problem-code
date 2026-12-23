# headers.sh
# Prints the column names of each event log CSV in the current folder.
set -euo pipefail
for f in ./*.csv; do
  echo "== $f"
  head -1 "$f" | tr ',' '\n' | tr -d '"' | nl
done
