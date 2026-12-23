"""run_queries.py - runs every .soql file in a folder and saves CSVs.

Usage: run_queries.py <org-alias> queries/ output/
Files whose first line contains "Tooling API" are sent to the Tooling API.
"""
import datetime
import pathlib
import subprocess
import sys

def command(org, path):
    text = path.read_text()
    query = " ".join(l for l in text.splitlines() if not l.lstrip().startswith("--"))
    cmd = ["sf", "data", "query", "--target-org", org, "--result-format", "csv",
           "--query", query]
    if "Tooling API" in text.split("\n", 1)[0]:
        cmd.append("--use-tooling-api")
    return cmd

def run(org, src, out, runner=subprocess.run):
    day = datetime.date.today().isoformat()
    dest = pathlib.Path(out) / day
    dest.mkdir(parents=True, exist_ok=True)
    failed = []
    for path in sorted(pathlib.Path(src).glob("*.soql")):
        r = runner(command(org, path), capture_output=True, text=True)
        if r.returncode:
            failed.append((path.stem, (r.stderr or r.stdout).strip()[:200]))
        else:
            (dest / f"{path.stem}.csv").write_text(r.stdout)
    return dest, failed

if __name__ == "__main__":
    dest, failed = run(*sys.argv[1:4])
    print("saved to", dest)
    for name, err in failed:
        print("FAILED", name, err)
    sys.exit(1 if failed else 0)
