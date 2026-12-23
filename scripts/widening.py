"""widening.py - reads a unified diff and flags lines that widen access.

Usage: git diff main -- force-app | python3 widening.py
"""
import re
import sys

WIDEN = [
    r"<(allowRead|allowCreate|allowEdit|allowDelete)>true<",
    r"<(viewAllRecords|modifyAllRecords|enabled|readable|editable)>true<",
    r"<isAdminApproved>false<",
    r"<sharingGuestRules>",
    r"<fullAccess>",
    r"<scopes>Full</scopes>",
]

def flagged(diff):
    current = ""
    for line in diff.splitlines():
        if line.startswith("+++ "):
            current = line[6:]
        elif line.startswith("+") and any(re.search(p, line) for p in WIDEN):
            yield current, line[1:].strip()

if __name__ == "__main__":
    hits = list(flagged(sys.stdin.read()))
    for path, line in hits:
        print(f"{path}: {line}")
    sys.exit(1 if hits else 0)
