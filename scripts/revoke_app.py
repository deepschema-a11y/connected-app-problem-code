"""revoke_app.py - revokes all tokens for one app. Dry run unless --yes.

Needs SF_URL (your My Domain https address) and SF_ADMIN_TOKEN in the environment.
"""
import json
import os
import sys
import urllib.parse
import urllib.request

API = "v62.0"

def call(url, token=None, data=None):
    headers = {"Authorization": f"Bearer {token}"} if token else {}
    req = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()

def tokens_for(base, token, app):
    safe = app.replace("\\", "\\\\").replace("'", "\\'")
    q = f"SELECT Id, DeleteToken, User.Username FROM OauthToken WHERE AppName = '{safe}'"
    url = f"{base}/services/data/{API}/query?q={urllib.parse.quote(q)}"
    return json.loads(call(url, token))["records"]

def main(argv):
    if len(argv) < 2:
        sys.exit("usage: revoke_app.py <app name> [--yes]")
    base, admin = os.environ["SF_URL"].rstrip("/"), os.environ["SF_ADMIN_TOKEN"]
    rows = tokens_for(base, admin, argv[1])
    print(f"{len(rows)} token(s) for {argv[1]!r}")
    for r in rows:
        print("  ", r["User"]["Username"])
        if "--yes" in argv and r.get("DeleteToken"):
            body = urllib.parse.urlencode({"token": r["DeleteToken"]}).encode()
            call(f"{base}/services/oauth2/revoke", data=body)
    print("revoked" if "--yes" in argv else "dry run; add --yes to revoke")

if __name__ == "__main__":
    main(sys.argv)
