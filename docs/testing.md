# Testing code around a clock change

The rows in this dataset are useful as test cases. Three things go wrong most often.

## A day is not always 24 hours

On the spring change a local day is 23 hours long, and on the autumn change it is 25. Code that adds 86,400 seconds to get "tomorrow" fails twice a year.

```python
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

ny = ZoneInfo("America/New_York")
noon = datetime(2027, 3, 13, 12, 0, tzinfo=ny)

# Same wall clock time on the next day
print(noon + timedelta(days=1))
# 2027-03-14 12:00:00-04:00

# Exactly 24 hours later
print((noon.astimezone(timezone.utc) + timedelta(hours=24)).astimezone(ny))
# 2027-03-14 13:00:00-04:00
```

Python adds a `timedelta` to the wall clock when the datetime is zone-aware. Convert to UTC first if you mean elapsed time.

## Some local times do not exist

In New York, 2:30 AM on 14 March 2027 never happens. A job scheduled for that time needs a rule: skip it, or run it at the next valid minute.

## Some local times happen twice

In London, 1:30 AM on 31 October 2027 happens first in BST and again in GMT an hour later. Python tells them apart with `fold`:

```python
london = ZoneInfo("Europe/London")
first = datetime(2027, 10, 31, 1, 30, tzinfo=london)
second = first.replace(fold=1)
print(first.utcoffset(), second.utcoffset())
# 1:00:00 0:00:00
```

Store the UTC instant, or the local time together with its offset, if the order of events matters.

## Loading the test cases

```python
import csv

with open("data/dst-dates.csv", newline="") as f:
    changes = [r for r in csv.DictReader(f) if r["region"] == "us"]
```

Each row gives you the instant in `utc`. Test one minute before it, the instant itself, and one minute after.
