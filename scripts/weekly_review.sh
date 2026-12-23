# weekly_review.sh
# Runs the queries, compares with the previous run and mails the differences.
set -euo pipefail
umask 077
ROOT="${REVIEW_ROOT:?set REVIEW_ROOT}"
python3 "$ROOT/run_queries.py" review "$ROOT/queries" "$ROOT/output"
mapfile -t runs < <(ls -1d "$ROOT"/output/*/ | sort | tail -2)
if [ "${#runs[@]}" -eq 2 ]; then
  python3 "$ROOT/snapshot_diff.py" "${runs[0]}" "${runs[1]}" > "$ROOT/diff.txt"
  mail -s "Salesforce access changes" "$REVIEW_TO" < "$ROOT/diff.txt"
fi
find "$ROOT/output" -mindepth 1 -maxdepth 1 -type d -mtime +365 -exec rm -rf {} +
