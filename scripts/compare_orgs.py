"""compare_orgs.py - shows which apps appear in which orgs.

Usage: compare_orgs.py prod=prod_tokens.csv emea=emea_tokens.csv
"""
import csv
import sys

def apps_in(path):
    with open(path, newline="") as f:
        return {r["AppName"] for r in csv.DictReader(f)}

def table(orgs):
    everything = sorted(set().union(*orgs.values()))
    yield ["app"] + list(orgs)
    for app in everything:
        yield [app] + ["yes" if app in found else "-" for found in orgs.values()]

if __name__ == "__main__":
    orgs = {}
    for arg in sys.argv[1:]:
        name, path = arg.split("=", 1)
        orgs[name] = apps_in(path)
    for row in table(orgs):
        print(f"{row[0]:<28}" + "".join(f"{c:<8}" for c in row[1:]))
