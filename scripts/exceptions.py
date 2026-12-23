"""exceptions.py - lists policy exceptions that have expired or are close.

exceptions.csv: id,rule,reason,approver,ends (YYYY-MM-DD)
"""
import csv
from datetime import date, timedelta

def status(rows, today, warn=30):
    for r in rows:
        ends = date.fromisoformat(r["ends"])
        if ends < today:
            yield "EXPIRED", r
        elif ends - today <= timedelta(days=warn):
            yield "ENDING", r

if __name__ == "__main__":
    with open("exceptions.csv", newline="") as f:
        for state, r in status(list(csv.DictReader(f)), date.today()):
            print(f"{state:<8} {r['id']}  {r['rule']}  approved by {r['approver']}  ends {r['ends']}")
