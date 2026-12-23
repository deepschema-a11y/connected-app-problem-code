"""count_check.py - compares record counts before and after a change.

Usage: count_check.py before.csv after.csv     columns: object,count
"""
import csv
import sys

def read(path):
    with open(path, newline="") as f:
        return {r["object"]: int(r["count"]) for r in csv.DictReader(f)}

def compare(before, after, tolerance=0.02):
    for name in sorted(before):
        b, a = before[name], after.get(name, 0)
        if b and (b - a) / b > tolerance:
            yield name, b, a

if __name__ == "__main__":
    drops = list(compare(read(sys.argv[1]), read(sys.argv[2])))
    for name, b, a in drops:
        print(f"{name}: {b:,} -> {a:,}")
    sys.exit(1 if drops else 0)
