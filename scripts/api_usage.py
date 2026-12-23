"""api_usage.py - rows, calls and addresses per app from event log CSVs."""
import csv
import glob
from collections import Counter, defaultdict

def first(row, *names):
    for n in names:
        if row.get(n):
            return row[n]
    return ""

def analyse(paths):
    apps = defaultdict(lambda: {"calls": 0, "rows": 0, "ips": set(), "objects": Counter()})
    for path in paths:
        with open(path, newline="") as f:
            for row in csv.DictReader(f):
                key = first(row, "CONNECTED_APP_ID", "CLIENT_NAME") or "(none)"
                a = apps[key]
                a["calls"] += 1
                a["rows"] += int(float(first(row, "ROWS_PROCESSED", "NUMBER_OF_RECORDS",
                                             "ROW_COUNT") or 0))
                a["ips"].add(first(row, "CLIENT_IP", "SOURCE_IP"))
                a["objects"][first(row, "ENTITY_NAME", "ENTITY")] += 1
    return apps

if __name__ == "__main__":
    result = analyse(glob.glob("*API*.csv") + glob.glob("*Api*.csv"))
    for name, a in sorted(result.items(), key=lambda kv: -kv[1]["rows"]):
        top = ", ".join(o for o, _ in a["objects"].most_common(3) if o)
        print(f"{name:<20} calls={a['calls']:<7} rows={a['rows']:<9} "
              f"ips={len(a['ips']):<4} {top}")
