"""enrich.py - replaces user and app IDs in a log with names.

Usage: enrich.py log.csv users.csv apps.csv > readable.csv
users.csv: Id,Username    apps.csv: Id,Name
"""
import csv
import sys

def lookup(path, value):
    with open(path, newline="") as f:
        # Salesforce IDs come in 15 and 18 character forms; compare the first 15.
        return {r["Id"][:15]: r[value] for r in csv.DictReader(f)}

def enrich(rows, users, apps):
    for r in rows:
        r["USERNAME"] = users.get(r.get("USER_ID", "")[:15], "")
        r["APP_NAME"] = apps.get(r.get("CONNECTED_APP_ID", "")[:15], "")
        yield r

if __name__ == "__main__":
    users, apps = lookup(sys.argv[2], "Username"), lookup(sys.argv[3], "Name")
    with open(sys.argv[1], newline="") as f:
        reader = csv.DictReader(f)
        out = csv.DictWriter(sys.stdout, fieldnames=reader.fieldnames + ["USERNAME", "APP_NAME"])
        out.writeheader()
        out.writerows(enrich(reader, users, apps))
