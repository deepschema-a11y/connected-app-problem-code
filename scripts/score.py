"""score.py - ranks apps by risk using summary.csv and apps.csv."""
import csv

SCOPE = {"full": 30, "api": 18, "web": 8, "chatter_api": 5, "visualforce": 5}
WEIGHTS = {"refresh": 8, "admin": 25, "not_installed": 10, "any_ip": 10,
           "no_rotation": 7, "password_flow": 15, "no_owner": 10, "idle": 10}
DATA = {"client": 10, "financial": 10, "all": 12, "internal": 3}

def score(app, usage):
    scopes = app["Scopes"].split()
    s = max([SCOPE.get(x, 0) for x in scopes] or [0])
    why = [f"scope {s}"]

    def add(key, reason):
        nonlocal s
        s += WEIGHTS[key]
        why.append(reason)

    if "refresh_token" in scopes or "offline_access" in scopes:
        add("refresh", "offline")
    if int(usage.get("Admins") or 0) > 0:
        add("admin", "admin tokens")
    if app["Installed"] != "yes":
        add("not_installed", "uninstalled")
    if app["IpRestricted"] != "yes":
        add("any_ip", "any address")
    if app["Rotation"] == "no" and "refresh_token" in scopes:
        add("no_rotation", "no rotation")
    if app["Flow"] == "password":
        add("password_flow", "password flow")
    if not app["Owner"]:
        add("no_owner", "no owner")
    if int(usage.get("IdleDays") or 0) > 90:
        add("idle", "idle")
    s += DATA.get(app["DataClass"], 0)
    return min(s, 100), why

def action(s):
    if s >= 75:
        return "contain now"
    if s >= 55:
        return "restrict this month"
    return "review on schedule"

if __name__ == "__main__":
    with open("summary.csv", newline="") as f:
        usage = {r["AppName"]: r for r in csv.DictReader(f)}
    with open("apps.csv", newline="") as f:
        apps = list(csv.DictReader(f))
    ranked = sorted(((score(a, usage.get(a["AppName"], {})), a["AppName"]) for a in apps),
                    reverse=True)
    for (s, why), name in ranked:
        print(f"{s:>3}  {name:<18} {action(s):<20} {', '.join(why)}")
