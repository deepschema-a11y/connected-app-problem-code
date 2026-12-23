"""export_watch.py - totals report exports per user from ReportExport event logs."""
import csv
import glob
from collections import Counter

def totals(paths):
    counts = Counter()
    for path in paths:
        with open(path, newline="") as f:
            for r in csv.DictReader(f):
                day = r.get("TIMESTAMP_DERIVED", "")[:10]
                counts[(day, r.get("USER_ID", ""))] += 1
    return counts

if __name__ == "__main__":
    for (day, user), n in sorted(totals(glob.glob("ReportExport*.csv")).items()):
        if n >= 5:
            print(day, user, n)
