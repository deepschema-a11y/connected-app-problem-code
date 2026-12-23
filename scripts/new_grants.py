"""new_grants.py - compares two token exports and lists new app and user pairs."""
import csv
import sys

def pairs(path):
    with open(path, newline="") as f:
        return {(r["AppName"], r["User.Username"]): r for r in csv.DictReader(f)}

def compare(old_path, new_path):
    old, new = pairs(old_path), pairs(new_path)
    known_apps = {a for a, _ in old}
    out = []
    for key in sorted(set(new) - set(old)):
        app, user = key
        level = "review"
        if app not in known_apps:
            level = "NEW APP"
        elif new[key]["User.Profile.Name"] == "System Administrator":
            level = "ADMIN"
        out.append((level, app, user))
    return out

if __name__ == "__main__":
    for level, app, user in compare(sys.argv[1], sys.argv[2]):
        print(f"{level:<8} {app:<20} {user}")
