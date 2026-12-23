"""window.py - summarizes one user's or app's activity inside a time window.

Usage: window.py log.csv 2026-12-01T00:00 2026-12-02T00:00 <id>
"""
import csv
import sys
from collections import Counter

def summarize(rows, start, end, who):
    rows_by_object, methods, ips = Counter(), Counter(), Counter()
    for r in rows:
        when = r.get("TIMESTAMP_DERIVED", "")[:16]
        ids = (r.get("USER_ID", "")[:15], r.get("CONNECTED_APP_ID", "")[:15])
        if not (start <= when < end) or who[:15] not in ids:
            continue
        rows_by_object[r.get("ENTITY_NAME", "")] += int(float(r.get("ROWS_PROCESSED") or 0))
        methods[r.get("METHOD_NAME") or r.get("METHOD", "")] += 1
        ips[r.get("CLIENT_IP", "")] += 1
    return rows_by_object, methods, ips

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        result = summarize(csv.DictReader(f), *sys.argv[2:5])
    for title, counter in zip(("rows by object", "calls by method", "addresses"), result):
        print(title)
        for key, n in counter.most_common(10):
            print(f"  {key or '(blank)'}: {n}")
