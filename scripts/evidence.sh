# evidence.sh
# Collects dated evidence files and writes checksums.
set -euo pipefail
SRC="${1:?usage: evidence.sh <folder-with-exports>}"
DEST="evidence/$(date -u +%Y-%m-%d)"
umask 077
mkdir -p "$DEST"
cp "$SRC"/*.csv "$DEST"/
( cd "$DEST" && sha256sum ./*.csv > SHA256SUMS )
echo "saved $(ls "$DEST"/*.csv | wc -l) files to $DEST"
