"""guest_gate.py - fails when a guest profile grants more than the allow list.

Usage: guest_gate.py Guest.profile-meta.xml allow.txt
allow.txt lines look like:  object:Case:create   or   class:PublicContactForm
"""
import sys
import xml.etree.ElementTree as ET

NS = "{http://soap.sforce.com/2006/04/metadata}"
OPS = {"allowRead": "read", "allowCreate": "create", "allowEdit": "edit",
       "allowDelete": "delete", "viewAllRecords": "viewall",
       "modifyAllRecords": "modifyall"}

def grants(path):
    root = ET.parse(path).getroot()
    out = set()
    for o in root.findall(f"{NS}objectPermissions"):
        name = o.findtext(f"{NS}object")
        out |= {f"object:{name}:{v}" for k, v in OPS.items()
                if o.findtext(f"{NS}{k}") == "true"}
    for c in root.findall(f"{NS}classAccesses"):
        if c.findtext(f"{NS}enabled") == "true":
            out.add(f"class:{c.findtext(f'{NS}apexClass')}")
    for u in root.findall(f"{NS}userPermissions"):
        if u.findtext(f"{NS}enabled") == "true":
            out.add(f"permission:{u.findtext(f'{NS}name')}")
    return out

if __name__ == "__main__":
    with open(sys.argv[2]) as f:
        allowed = {line.strip() for line in f if line.strip() and not line.startswith("#")}
    extra = sorted(grants(sys.argv[1]) - allowed)
    for g in extra:
        print("not approved:", g)
    sys.exit(1 if extra else 0)
