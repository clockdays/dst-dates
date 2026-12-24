"""Build data/dst-dates.csv and data/dst-dates.json from the IANA time zone database.

Usage: pip install tzdata && python generate.py
"""
import csv
import importlib.metadata
import json
import os
import zoneinfo
from datetime import datetime, timedelta, timezone

zoneinfo.reset_tzpath(to=[])  # always read the pip tzdata package, not the system copy

FIRST_YEAR, LAST_YEAR = 2007, 2037
ZONES = [
    ("us", "United States (most states)", "America/New_York"),
    ("uk", "United Kingdom", "Europe/London"),
    ("eu", "European Union (Central European Time)", "Europe/Paris"),
    ("au", "Australia (NSW, Victoria, ACT)", "Australia/Sydney"),
    ("nz", "New Zealand", "Pacific/Auckland"),
]


def transitions(zone, year):
    """Yield (utc_instant, offset_before, offset_after) for every offset change in a UTC year."""
    tz = zoneinfo.ZoneInfo(zone)
    t = datetime(year, 1, 1, tzinfo=timezone.utc)
    end = datetime(year + 1, 1, 1, tzinfo=timezone.utc)
    while t < end:
        nxt = t + timedelta(hours=1)
        before, after = t.astimezone(tz).utcoffset(), nxt.astimezone(tz).utcoffset()
        if before != after:
            yield nxt, before, after
        t = nxt


def hours(delta):
    return delta.total_seconds() / 3600


def rows():
    for region, label, zone in ZONES:
        for year in range(FIRST_YEAR, LAST_YEAR + 1):
            for instant, before, after in transitions(zone, year):
                wall = (instant + before).replace(tzinfo=None)
                yield {
                    "region": region,
                    "region_name": label,
                    "zone": zone,
                    "year": year,
                    "change": "start" if after > before else "end",
                    "local_date": wall.strftime("%Y-%m-%d"),
                    "local_time_before": wall.strftime("%H:%M"),
                    "local_time_after": (instant + after).strftime("%H:%M"),
                    "utc": instant.strftime("%Y-%m-%dT%H:%MZ"),
                    "utc_offset_before": hours(before),
                    "utc_offset_after": hours(after),
                }


if __name__ == "__main__":
    data = list(rows())
    os.makedirs("data", exist_ok=True)
    with open("data/dst-dates.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(data[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(data)
    with open("data/dst-dates.json", "w") as f:
        json.dump({"tzdata": importlib.metadata.version("tzdata"), "changes": data}, f, indent=1)
        f.write("\n")
    print(len(data), "changes, tzdata", importlib.metadata.version("tzdata"))
