"""inventory.py - one row per app from tokens.csv."""
import csv
from collections import defaultdict
from datetime import datetime, timezone

def parse(s):
    return datetime.strptime(s[:19], "%Y-%m-%dT%H:%M:%S").replace(tzinfo=timezone.utc)

def load(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))

def summarize(rows, today=None):
    today = today or max(parse(r["LastUsedDate"]) for r in rows if r["LastUsedDate"])
    apps = defaultdict(list)
    for r in rows:
        apps[r["AppName"]].append(r)
    out = []
    for name, rs in apps.items():
        used = [parse(r["LastUsedDate"]) for r in rs if r["LastUsedDate"]]
        out.append({
            "AppName": name,
            "Users": len({r["User.Username"] for r in rs}),
            "Admins": sum(r["User.Profile.Name"] == "System Administrator" for r in rs),
            "Inactive": sum(r["User.IsActive"] == "false" for r in rs),
            "IdleDays": (today - max(used)).days if used else "",
            "Uses": sum(int(r["UseCount"] or 0) for r in rs),
        })
    return sorted(out, key=lambda a: -a["Users"])

if __name__ == "__main__":
    result = summarize(load("tokens.csv"))
    with open("summary.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(result[0]))
        w.writeheader()
        w.writerows(result)
    for a in result:
        print(f"{a['AppName']:<18}{a['Users']:>4} users {a['Admins']:>3} admin "
              f"idle {a['IdleDays']:>4}  uses {a['Uses']}")
