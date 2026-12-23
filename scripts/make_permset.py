"""make_permset.py - builds permission set XML from needs.csv.

needs.csv columns: object,read,create,edit,delete,fields (fields separated by ;)
"""
import csv
import sys
from xml.sax.saxutils import escape

def yes(v):
    return "true" if v.strip().lower() == "yes" else "false"

def build(label, rows):
    objects, fields = [], []
    for r in rows:
        read = yes(r["read"]) == "true" or yes(r["edit"]) == "true"
        objects.append(
            "  <objectPermissions>\n"
            f"    <allowCreate>{yes(r['create'])}</allowCreate>\n"
            f"    <allowDelete>{yes(r['delete'])}</allowDelete>\n"
            f"    <allowEdit>{yes(r['edit'])}</allowEdit>\n"
            f"    <allowRead>{str(read).lower()}</allowRead>\n"
            "    <modifyAllRecords>false</modifyAllRecords>\n"
            f"    <object>{escape(r['object'])}</object>\n"
            "    <viewAllRecords>false</viewAllRecords>\n"
            "  </objectPermissions>\n")
        writable = yes(r["edit"]) == "true" or yes(r["create"]) == "true"
        for name in filter(None, (x.strip() for x in r["fields"].split(";"))):
            fields.append(
                "  <fieldPermissions>\n"
                f"    <editable>{str(writable).lower()}</editable>\n"
                f"    <field>{escape(r['object'])}.{escape(name)}</field>\n"
                "    <readable>true</readable>\n"
                "  </fieldPermissions>\n")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<PermissionSet xmlns="http://soap.sforce.com/2006/04/metadata">\n'
            f"  <label>{escape(label)}</label>\n"
            + "".join(fields) + "".join(objects) + "</PermissionSet>\n")

if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        print(build(sys.argv[2], list(csv.DictReader(f))), end="")
