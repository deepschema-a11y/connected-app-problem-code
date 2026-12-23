"""apex_review.py - flags risky patterns in Apex that guests may call.

Usage: apex_review.py force-app/main/default/classes GuestClassA GuestClassB
"""
import pathlib
import re
import sys

CHECKS = [
    ("without sharing", r"\bwithout\s+sharing\b"),
    ("dynamic SOQL", r"Database\.(?:query|countQuery|getQueryLocator)\s*\("),
    ("exposed to client", r"@AuraEnabled|@RestResource"),
]

def review(source):
    code = re.sub(r"/\*.*?\*/|//[^\n]*", "", source, flags=re.S)
    found = [n for n, rx in CHECKS if re.search(rx, code)]
    if re.search(r"\bclass\b", code) and not re.search(r"\b(with|without|inherited)\s+sharing\b", code):
        found.append("no sharing keyword")
    queries = re.search(r"\[\s*SELECT|Database\.query", code, re.I)
    guarded = re.search(r"USER_MODE|SECURITY_ENFORCED|stripInaccessible|AccessLevel\.USER", code)
    if queries and not guarded:
        found.append("no user-mode access check")
    return found

if __name__ == "__main__":
    root, names = pathlib.Path(sys.argv[1]), sys.argv[2:]
    for name in names:
        path = root / f"{name}.cls"
        if not path.exists():
            print(f"{name}: source not found (managed class?)")
            continue
        print(f"{name}: {', '.join(review(path.read_text())) or 'no flags'}")
