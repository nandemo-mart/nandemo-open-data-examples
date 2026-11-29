#!/usr/bin/env python3
"""Find the next weekday outside the official Japan holiday sample."""
import argparse
import csv
from datetime import date, timedelta
from hashlib import sha256
from io import StringIO
import json
from urllib.parse import urlsplit
from urllib.request import Request, urlopen


ORIGIN = "https://nandemo-collector.mp-hayashi0507.workers.dev"
CATALOG = ORIGIN + "/market/samples.json?via=github"


def download(url, limit):
    target, expected = urlsplit(url), urlsplit(ORIGIN)
    if (target.scheme, target.netloc) != (expected.scheme, expected.netloc):
        raise ValueError("Unexpected catalog origin")
    with urlopen(Request(url, headers={"User-Agent": "NANDEMO-business-day-example/1"}), timeout=15) as response:
        final = urlsplit(response.geturl())
        if (final.scheme, final.netloc) != (expected.scheme, expected.netloc):
            raise ValueError("Unexpected response origin")
        data = response.read(limit + 1)
    if len(data) > limit:
        raise ValueError("Unexpected response size")
    return data


def next_business_day(start, opener=download):
    catalog = json.loads(opener(CATALOG, 256_000))
    item = next(entry for entry in catalog["items"] if entry["id"] == "japan-holidays-2027")
    contents = opener(item["url"], 128_000)
    if sha256(contents).hexdigest() != item["sha256"]:
        raise ValueError("CSV hash does not match the catalog")
    rows = list(csv.reader(StringIO(contents.decode("utf-8-sig"), newline="")))
    holidays = {date.fromisoformat(row[0]) for row in rows[1:]}
    if len(holidays) != item["rows"] or any(day.year != 2027 for day in holidays):
        raise ValueError("Unexpected holiday coverage")
    if start.year != 2027:
        raise ValueError("This sample covers 2027 only")
    day = start + timedelta(days=1)
    while day.year == 2027:
        if day.weekday() < 5 and day not in holidays:
            return day
        day += timedelta(days=1)
    raise ValueError("The next business day is outside the sample coverage")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("date", type=date.fromisoformat, help="Date in 2027 (YYYY-MM-DD)")
    args = parser.parse_args()
    try:
        print(next_business_day(args.date))
    except (OSError, ValueError, KeyError, StopIteration) as error:
        parser.exit(1, f"NANDEMO: {error}\n")
