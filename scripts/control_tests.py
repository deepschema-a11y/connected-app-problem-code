"""control_tests.py - checks that requests which should fail do fail.

Reads tests.json: [{"name": ..., "url": ..., "headers": {...}, "expect": [401, 403]}]
Environment variables written as ${NAME} in values are filled in.
"""
import json
import os
import sys
import urllib.error
import urllib.request
from string import Template

def status(url, headers):
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code

def run(tests, fetch=status):
    failures = 0
    for t in tests:
        url = Template(t["url"]).substitute(os.environ)
        headers = {k: Template(v).substitute(os.environ)
                   for k, v in t.get("headers", {}).items()}
        got = fetch(url, headers)
        ok = got in t["expect"]
        failures += not ok
        print(f"{'PASS' if ok else 'FAIL'}  {t['name']}: {got}")
    return failures

if __name__ == "__main__":
    with open(sys.argv[1]) as f:
        sys.exit(1 if run(json.load(f)) else 0)
