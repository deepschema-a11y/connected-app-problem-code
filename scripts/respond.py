"""respond.py - decides what to do with alerts. Takes no action itself.

alerts.csv columns: kind,app,user,rows
"""
import csv
import sys

TRUSTED_BULK = {"BI Connector"}

def decide(a):
    rows = int(a.get("rows") or 0)
    if a["kind"] == "new_app_admin":
        return "page", "block app and revoke after a human confirms"
    if a["kind"] == "volume" and a["app"] in TRUSTED_BULK and rows < 1_000_000:
        return "log", "expected bulk reader"
    if a["kind"] == "volume":
        return "page", "call the app owner now"
    if a["kind"] == "new_network":
        return "ticket", "ask the owner for a change notice"
    return "ticket", "review next working day"

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        for a in csv.DictReader(f):
            urgency, step = decide(a)
            print(f"{urgency:<6} {a['app']:<16} {a['user']:<30} {step}")
