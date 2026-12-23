"""make_sample_data.py - writes invented CSV files for the other scripts."""
import csv
import random
from datetime import datetime, timedelta

random.seed(7)
NOW = datetime(2026, 12, 1)
APPS = {
    "Data Loader": (14, 40), "Harbor Scheduler": (3, 900),
    "Chat Widget": (1, 5000), "Old Survey Tool": (6, 2),
    "Test2": (1, 1), "BI Connector": (4, 1200),
    "Email Sync": (38, 300), "Doc Generator": (21, 80),
}
PROFILES = ["System Administrator", "Sales User", "Support User", "Integration"]

def stamp(days):
    return (NOW - timedelta(days=days)).strftime("%Y-%m-%dT%H:%M:%S.000+0000")

with open("tokens.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["AppName", "User.Username", "User.Profile.Name",
                "User.IsActive", "CreatedDate", "LastUsedDate", "UseCount"])
    for app, (users, uses) in APPS.items():
        stale = app in ("Old Survey Tool", "Test2")
        for i in range(users):
            prof = random.choice(PROFILES)
            if app == "Chat Widget":
                prof = "System Administrator"
            last = random.randint(200, 700) if stale else random.randint(0, 45)
            w.writerow([app, f"user{i:02d}@harborridge.example", prof,
                        "false" if stale and i == 0 else "true",
                        stamp(last + random.randint(30, 600)), stamp(last),
                        random.randint(1, uses)])

with open("apps.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["AppName", "Owner", "Installed", "Scopes", "Flow",
                "IpRestricted", "Rotation", "DataClass"])
    for row in [
        ["Data Loader", "Priya Nair", "yes", "api refresh_token", "web", "no", "no", "all"],
        ["Harbor Scheduler", "Tom Okafor", "yes", "api", "client", "yes", "n/a", "internal"],
        ["Chat Widget", "", "no", "full refresh_token", "web", "no", "no", "client"],
        ["Old Survey Tool", "", "no", "api refresh_token web", "web", "no", "no", "client"],
        ["Test2", "", "yes", "full refresh_token", "password", "no", "no", "all"],
        ["BI Connector", "Finance", "yes", "api refresh_token", "jwt", "no", "n/a", "financial"],
        ["Email Sync", "Priya Nair", "yes", "api refresh_token openid", "web", "no", "yes", "client"],
        ["Doc Generator", "Operations", "no", "api refresh_token", "web", "no", "no", "client"],
    ]:
        w.writerow(row)
print("wrote tokens.csv and apps.csv")
