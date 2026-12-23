"""volume_alert.py - flags days where an app reads far more than usual.

Reads daily.csv with columns: date, app, rows.
"""
import csv
import statistics
from collections import defaultdict

def alerts(rows, window=28, k=6, floor=1000):
    series = defaultdict(list)
    for r in sorted(rows, key=lambda r: r["date"]):
        series[r["app"]].append((r["date"], int(r["rows"])))
    out = []
    for app, days in series.items():
        for i in range(7, len(days)):
            past = [n for _, n in days[max(0, i - window):i]]
            med = statistics.median(past)
            mad = statistics.median(abs(n - med) for n in past) or 1
            date, n = days[i]
            if n > floor and n > med + k * max(mad, 0.1 * med):
                out.append((date, app, n, int(med)))
    return out

if __name__ == "__main__":
    with open("daily.csv", newline="") as f:
        for date, app, n, usual in alerts(list(csv.DictReader(f))):
            print(f"{date} {app}: {n:,} rows, usual {usual:,}")
