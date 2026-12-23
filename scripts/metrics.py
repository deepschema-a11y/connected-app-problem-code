"""metrics.py - appends this week's counts to metrics.csv.

Usage: metrics.py inventory.csv tokens.csv
inventory.csv columns include AppName and Owner.
"""
import csv
import os
import sys
from datetime import date, datetime

def read(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))

def measure(inventory, tokens, today):
    def idle(r):
        stamp = r["LastUsedDate"] or r["CreatedDate"]
        return (today - datetime.strptime(stamp[:10], "%Y-%m-%d").date()).days
    return {
        "date": today.isoformat(),
        "apps_with_tokens": len({r["AppName"] for r in tokens}),
        "apps_without_owner": sum(1 for r in inventory if not r["Owner"].strip()),
        "idle_tokens": sum(1 for r in tokens if idle(r) > 90),
    }

if __name__ == "__main__":
    row = measure(read(sys.argv[1]), read(sys.argv[2]), date.today())
    new = not os.path.exists("metrics.csv")
    with open("metrics.csv", "a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(row))
        if new:
            w.writeheader()
        w.writerow(row)
    print(row)
