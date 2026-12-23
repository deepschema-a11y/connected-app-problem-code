"""report.py - turns findings.csv into a short Markdown report.

Columns: severity (1-3), title, evidence, risk, fix, verify, owner
"""
import csv
import sys

NAMES = {"1": "Act now", "2": "This quarter", "3": "Improve"}

def render(rows):
    out = ["# Access assessment findings", ""]
    for level in "123":
        group = [r for r in rows if r["severity"] == level]
        if not group:
            continue
        out += [f"## {NAMES[level]} ({len(group)})", ""]
        for r in group:
            out += [f"### {r['title']}", "",
                    f"Evidence: {r['evidence']}", "",
                    f"Risk: {r['risk']}", "",
                    f"Fix: {r['fix']}", "",
                    f"Confirm by: {r['verify']}. Owner: {r['owner'] or 'to be named'}.", ""]
    return "\n".join(out)

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        print(render(list(csv.DictReader(f))))
