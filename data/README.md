# Baltimore 911 call data (2026)

`calls_2026.csv` — 169,028 Baltimore Police 911 calls from **Jan 1 to Dec 1, 2026**, filtered to our 5 crime categories.
Downloaded from Open Baltimore's official 911 Calls for Service API.

| Column | Meaning |
|---|---|
| `callNumber` | Unique call ID |
| `callDateTime` | When the call came in |
| `priority` | Emergency / High / Medium / Low / Non-Emergency |
| `description` | BPD's call type (e.g. `COMMON ASSAULT`) |
| `category` | Our group: Disorderly, Assault, Theft, Domestic, Narcotics |

## Totals

| Category | Calls | Avg per day | Avg per month |
|---|---|---|---|
| Disorderly | 61,396 | 184 | 5,581 |
| Theft (larceny, auto theft, theft from auto, burglary, robbery) | 44,024 | 132 | 4,002 |
| Assault (common + aggravated) | 31,203 | 93 | 2,837 |
| Domestic (family disturbance + protective order) | 18,021 | 54 | 1,638 |
| Narcotics | 14,384 | 43 | 1,308 |

## Loading it

```python
import pandas as pd
df = pd.read_csv("data/calls_2026.csv", parse_dates=["callDateTime"])
```

## Refreshing it

```bash
pip install -r requirements.txt
python fetch_data.py                          # all of 2026
python fetch_data.py 2026-06-01 2026-07-01    # a date range
```

## What's NOT in this data

The data does not say how many officers responded to each call. For the simulation, use placeholder values. One reference point: about 2.1 officers per domestic violence call (BJS study). Another: BPD's 2018 staffing study recommended 910 patrol officers.
