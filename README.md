# dst-dates

Clock change dates for the US, UK, EU, Australia and New Zealand from 2007 to 2037, as CSV and JSON.

The files are generated from the [IANA time zone database](https://www.iana.org/time-zones) (tzdata 2026.6). Nothing is typed by hand.

- `data/dst-dates.csv` – one row per clock change
- `data/dst-dates.json` – the same rows, plus the tzdata version
- `generate.py` – the script that builds both

Documentation: https://dst-dates.readthedocs.io/

## Columns

| Column | Meaning |
|---|---|
| `region` | `us`, `uk`, `eu`, `au` or `nz` |
| `region_name` | The region in words |
| `zone` | IANA zone the row was read from |
| `year` | Calendar year (UTC) |
| `change` | `start` (clocks go forward) or `end` (clocks go back) |
| `local_date` | Local calendar date of the change |
| `local_time_before`, `local_time_after` | Wall clock just before and just after |
| `utc` | The exact instant in UTC |
| `utc_offset_before`, `utc_offset_after` | UTC offset in hours |

## Rebuild

```
pip install tzdata
python generate.py
```

## Limits

- Dates after the current year assume today's rules stay the same. Governments do change them, sometimes with a few weeks of notice.
- `us` is `America/New_York`. Arizona (except the Navajo Nation) and Hawaii do not change their clocks. Other states change on the same dates at 2:00 AM in their own zone.
- `eu` is `Europe/Paris`. All EU countries change at the same instant, 01:00 UTC.
- `au` is `Australia/Sydney`. Queensland, Western Australia and the Northern Territory do not change.
- For anything that has to be right, read the time zone database at run time instead of shipping this file.

## Licence

Code and data: MIT. Maintained by [ClockDays](https://clockdays.com/), a free date and time tools site.
