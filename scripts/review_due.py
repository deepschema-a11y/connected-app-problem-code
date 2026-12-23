"""review_due.py - lists apps whose review date has passed.

apps_review.csv columns: AppName, Owner, Tier, LastReview (YYYY-MM-DD)
"""
import csv
from datetime import date, timedelta

EVERY = {"high": 182, "medium": 365, "low": 365}

def due(rows, today):
    for r in rows:
        last = date.fromisoformat(r["LastReview"]) if r["LastReview"] else None
        limit = timedelta(days=EVERY.get(r["Tier"].lower(), 182))
        if last is None or today - last > limit:
            yield r["AppName"], r["Owner"] or "no owner", r["LastReview"] or "never"

if __name__ == "__main__":
    with open("apps_review.csv", newline="") as f:
        for name, owner, last in due(list(csv.DictReader(f)), date.today()):
            print(f"{name:<20} {owner:<14} last reviewed {last}")
