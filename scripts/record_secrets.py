"""record_secrets.py - finds likely credentials in exported records.

Usage: record_secrets.py export1.csv [export2.csv ...]
Each file needs an Id column. Matched text is never printed.
"""
import csv
import re
import sys

csv.field_size_limit(10_000_000)

RULES = {
    "AWS access key id": r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b",
    "private key block": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "Snowflake connection": r"(?i)\b[\w.-]+\.snowflakecomputing\.com\b",
    "password in text": r"(?i)\b(?:password|passwd|pwd)\s*(?:is|:|=)\s*\S{6,}",
    "api key in text": r"(?i)\b(?:api[_ -]?key|secret|token)\s*[:=]\s*[A-Za-z0-9_\-/+]{16,}",
    "JSON web token": r"\beyJ[\w-]{10,}\.eyJ[\w-]{10,}\.[\w-]{10,}",
}

def find(rows):
    for row in rows:
        for field, value in row.items():
            if field == "Id" or not value:
                continue
            for label, rx in RULES.items():
                if re.search(rx, value):
                    yield row.get("Id", "?"), field, label

if __name__ == "__main__":
    total = 0
    print("Id,Field,Match")
    for path in sys.argv[1:]:
        with open(path, newline="", encoding="utf-8") as f:
            for hit in find(csv.DictReader(f)):
                print(",".join(hit))
                total += 1
    print(f"{total} possible secret(s)", file=sys.stderr)
