"""Download Baltimore 911 calls for the 5 project crime types into data/calls_2026.csv.

Usage:  python fetch_data.py            (full year so far)
        python fetch_data.py 2026-06-01 2026-07-01   (date range)
"""
import sys
import time
from pathlib import Path

import pandas as pd
import requests

URL = ("https://services1.arcgis.com/UWYHeuuJISiGmgXx/ArcGIS/rest/services/"
       "CallsForService_CurrentYear/FeatureServer/0/query")

# 911 'description' value -> project category
CATEGORIES = {
    "DISORDERLY": "Disorderly",
    "COMMON ASSAULT": "Assault", "AGGRAV ASSAULT": "Assault",
    "LARCENY": "Theft", "AUTO THEFT": "Theft", "LARCENY F/AUTO": "Theft",
    "BURGLARY": "Theft", "ROBBERY ARMED": "Theft", "ROBBERY UNARMED": "Theft",
    "FAMILY DISTURB": "Domestic", "PROTECTIVE ORDER": "Domestic",
    "NARCOTICS": "Narcotics",
}
FIELDS = "callNumber,callDateTime,priority,description"
PAGE = 2000  # the API's max records per request


def fetch(start="2026-01-01", end="2027-01-01"):
    codes = ",".join(f"'{c}'" for c in CATEGORIES)
    where = (f"description IN ({codes}) AND callDateTime >= TIMESTAMP '{start} 00:00:00' "
             f"AND callDateTime < TIMESTAMP '{end} 00:00:00'")
    rows, offset = [], 0
    while True:
        r = requests.get(URL, params={
            "where": where, "outFields": FIELDS, "returnGeometry": "false",
            "orderByFields": "ESRI_OID",
            "resultOffset": offset, "resultRecordCount": PAGE, "f": "json",
        }, timeout=60)
        r.raise_for_status()
        feats = r.json().get("features", [])
        rows.extend(f["attributes"] for f in feats)
        print(f"  {len(rows):,} rows", end="\r")
        if len(feats) < PAGE:
            break
        offset += PAGE
        time.sleep(0.2)  # be polite to the city's server
    df = pd.DataFrame(rows)
    df["callDateTime"] = pd.to_datetime(df["callDateTime"], unit="ms")
    df["category"] = df["description"].map(CATEGORIES)
    return df


if __name__ == "__main__":
    start, end = (sys.argv[1], sys.argv[2]) if len(sys.argv) == 3 else ("2026-01-01", "2027-01-01")
    df = fetch(start, end)
    Path("data").mkdir(exist_ok=True)
    out = Path("data") / "calls_2026.csv"
    df.to_csv(out, index=False)
    print(f"\nSaved {len(df):,} calls to {out}")
    print(df["category"].value_counts())
