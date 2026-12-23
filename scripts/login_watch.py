"""login_watch.py - flags app logins from networks not seen before.

Reads CSV exports of LoginHistory: LoginTime, Application, SourceIp, Status.
Usage: login_watch.py history.csv today.csv
"""
import csv
import ipaddress
import sys
from collections import defaultdict

def network(ip):
    try:
        addr = ipaddress.ip_address(ip)
    except ValueError:
        return ip
    return str(ipaddress.ip_network(f"{ip}/{24 if addr.version == 4 else 48}", strict=False))

def read(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))

def check(history, today):
    seen = defaultdict(set)
    for r in history:
        if r["Status"] == "Success":
            seen[r["Application"]].add(network(r["SourceIp"]))
    alerts = []
    for r in today:
        app, net = r["Application"], network(r["SourceIp"])
        if r["Status"] != "Success":
            alerts.append(("failed", app, r["SourceIp"], r["Status"]))
        elif net not in seen[app]:
            alerts.append(("new network", app, r["SourceIp"], r["LoginTime"]))
            seen[app].add(net)
    return alerts

if __name__ == "__main__":
    for a in check(read(sys.argv[1]), read(sys.argv[2])):
        print(" | ".join(a))
