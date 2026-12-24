# Clock change dates, 2007 to 2037

This is a small open dataset: every daylight saving change in the US, UK, EU, Australia (New South Wales, Victoria and the ACT) and New Zealand from 2007 to 2037. It has 310 rows, one per change, with the local date, the wall clock before and after, and the exact UTC instant.

- [Download the CSV](https://raw.githubusercontent.com/clockdays/dst-dates/main/data/dst-dates.csv)
- [Download the JSON](https://raw.githubusercontent.com/clockdays/dst-dates/main/data/dst-dates.json)
- [Source and generator script](https://github.com/clockdays/dst-dates)

The series starts in 2007 because that is when the current US rule (second Sunday in March to first Sunday in November) began.

## What a row looks like

```
region,region_name,zone,year,change,local_date,local_time_before,local_time_after,utc,utc_offset_before,utc_offset_after
uk,United Kingdom,Europe/London,2027,start,2027-03-28,01:00,02:00,2027-03-28T01:00Z,0.0,1.0
```

`change` is `start` when clocks go forward and `end` when they go back. In Australia and New Zealand the `end` row comes first in each calendar year, because summer time runs over the new year.

## The rules behind the dates

| Region | Clocks go forward | Clocks go back | Local time of change |
|---|---|---|---|
| US | Second Sunday in March | First Sunday in November | 2:00 AM |
| UK | Last Sunday in March | Last Sunday in October | 1:00 AM forward, 2:00 AM back |
| EU | Last Sunday in March | Last Sunday in October | 01:00 UTC everywhere |
| Australia (NSW, Victoria, ACT) | First Sunday in October | First Sunday in April | 2:00 AM forward, 3:00 AM back |
| New Zealand | Last Sunday in September | First Sunday in April | 2:00 AM forward, 3:00 AM back |

The Australian rule has applied since 2008. In 2007 the period still ended on the last Sunday in March and restarted on the last Sunday in October, and New Zealand's ended on the third Sunday in March. The data shows those older dates.

## How far to trust future dates

Dates in later years are today's rules carried forward, not a promise. In the US, the House of Representatives passed the Sunshine Protection Act on 14 July 2026, and an objection in the Senate stopped it on 15 December 2026. British Columbia dropped the clock change altogether in 2026. When a rule changes, the time zone database is updated and this dataset has to be rebuilt.

For this year's dates by country, written for people rather than programs, see the [daylight saving time page on ClockDays](https://clockdays.com/daylight-saving-time/).
