"""snapshot_diff.py - shows rows added and removed between two snapshot folders."""
import csv
import pathlib
import sys

VOLATILE = {"LastUsedDate", "UseCount", "LastModifiedDate", "LoginTime"}

def rows(path):
    if not path.exists():
        return set()
    with open(path, newline="") as f:
        return {tuple(sorted((k, v) for k, v in r.items() if k not in VOLATILE))
                for r in csv.DictReader(f)}

def diff(old, new):
    names = sorted({p.name for d in (old, new) for p in pathlib.Path(d).glob("*.csv")})
    for name in names:
        a, b = rows(pathlib.Path(old) / name), rows(pathlib.Path(new) / name)
        if a != b:
            yield name, sorted(b - a), sorted(a - b)

def show(row):
    return ", ".join(f"{k}={v}" for k, v in row if v)

if __name__ == "__main__":
    for name, added, removed in diff(sys.argv[1], sys.argv[2]):
        print(f"\n{name}: {len(added)} added, {len(removed)} removed")
        for r in added[:20]:
            print("  +", show(r))
        for r in removed[:20]:
            print("  -", show(r))
