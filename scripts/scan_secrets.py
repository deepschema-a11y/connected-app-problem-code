"""scan_secrets.py - fails if files under a folder look like they hold secrets."""
import pathlib
import re
import sys

PATTERNS = {
    "consumer secret element": r"<consumerSecret>\s*[^<\s]+",
    "private key": r"-----BEGIN (?:RSA |EC )?PRIVATE KEY-----",
    "AWS access key id": r"\bAKIA[0-9A-Z]{16}\b",
    "Salesforce session id": r"\b00D[A-Za-z0-9]{12,15}![A-Za-z0-9._]{20,}",
    "bearer token": r"(?i)\bbearer\s+[A-Za-z0-9._\-]{25,}",
    "password assignment": r"(?i)\b(password|passwd|client_secret)\s*[:=]\s*['\"][^'\"]{6,}",
}

def scan(root):
    hits = []
    for p in pathlib.Path(root).rglob("*"):
        if not p.is_file() or p.stat().st_size > 2_000_000 or ".git" in p.parts:
            continue
        text = p.read_text(errors="ignore")
        for label, rx in PATTERNS.items():
            for m in re.finditer(rx, text):
                line = text.count("\n", 0, m.start()) + 1
                hits.append((str(p), line, label))
    return hits

if __name__ == "__main__":
    found = scan(sys.argv[1] if len(sys.argv) > 1 else ".")
    for path, line, label in found:
        print(f"{path}:{line}: {label}")
    sys.exit(1 if found else 0)
