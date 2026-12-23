"""ip_check.py - checks login source addresses against an allow list.

Usage: ip_check.py ranges.csv history.csv
ranges.csv: cidr,owner,confirmed   history.csv: Application,SourceIp
"""
import csv
import ipaddress
import sys
from datetime import date

def load_ranges(path):
    with open(path, newline="") as f:
        return [(ipaddress.ip_network(r["cidr"]), r["owner"], r["confirmed"])
                for r in csv.DictReader(f)]

def owner_of(ip, ranges):
    try:
        addr = ipaddress.ip_address(ip)
    except ValueError:
        return None
    return next((o for net, o, _ in ranges if addr in net), None)

def problems(ranges, today):
    for net, owner, confirmed in ranges:
        if net.version == 4 and net.prefixlen < 24:
            yield f"{net} ({owner}) is wide: {net.num_addresses:,} addresses"
        if (today - date.fromisoformat(confirmed)).days > 365:
            yield f"{net} ({owner}) not confirmed since {confirmed}"

if __name__ == "__main__":
    ranges = load_ranges(sys.argv[1])
    for p in problems(ranges, date.today()):
        print(p)
    outside = set()
    with open(sys.argv[2], newline="") as f:
        for r in csv.DictReader(f):
            if owner_of(r["SourceIp"], ranges) is None:
                outside.add((r["Application"], r["SourceIp"]))
    for app, ip in sorted(outside):
        print(f"outside allow list: {app} from {ip}")
