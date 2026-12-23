"""timeline.py - merges log CSVs into one time-ordered file for an incident.

Usage: timeline.py suspicious_ips.txt login.csv audit.csv api.csv > timeline.txt
"""
import csv
import sys

TIME_FIELDS = ("TIMESTAMP_DERIVED", "LoginTime", "CreatedDate", "EventDate")
IP_FIELDS = ("CLIENT_IP", "SourceIp", "SOURCE_IP")

def load(path):
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            when = next((row[k] for k in TIME_FIELDS if row.get(k)), "")
            ip = next((row[k] for k in IP_FIELDS if row.get(k)), "")
            detail = "; ".join(f"{k}={v}" for k, v in row.items()
                               if v and k not in TIME_FIELDS + IP_FIELDS)
            yield when, ip, path, detail

def merge(paths, bad):
    events = [e for p in paths for e in load(p)]
    events.sort()
    for when, ip, src, detail in events:
        mark = "!!" if ip in bad else "  "
        yield f"{mark} {when} {ip:<15} {src}: {detail[:160]}"

if __name__ == "__main__":
    with open(sys.argv[1]) as f:
        bad = {line.strip() for line in f if line.strip()}
    print("\n".join(merge(sys.argv[2:], bad)))
