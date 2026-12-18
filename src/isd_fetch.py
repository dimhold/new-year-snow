"""Fetch NOAA ISD (global-hourly) and GSOD rows for 31 December of every year.

Runs on a server, not on the laptop: about 1400 station-year files of a few MB
each are streamed from NOAA's open-data bucket and only the rows dated
31 December are kept. CRITERIA.md, section of 2026-12-14.

    python3 isd_fetch.py OUTDIR

Writes OUTDIR/isd-1231.csv (hourly rows) and OUTDIR/gsod-1231.csv (daily rows).

With NYS_DAY=0101 (CRITERIA.md, section of 2026-12-17): the rows of 31 December
and 1 January of every year file, 1973-2026, with temperature and precipitation
added, to OUTDIR/isd-0101.csv and OUTDIR/gsod-0101.csv.
"""
import csv
import io
import os
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

# city -> ISD ids (USAF+WBAN); several ids where the station changed its number
STATIONS = {
    "Minsk": ["26850099999"],
    "Brest": ["33008099999"],
    "Grodno": ["26825099999", "26666199999"],
    "Gomel": ["33041099999"],
    "Mogilev": ["26863099999", "26114999999"],
    "Vitebsk": ["26666099999"],
    "Moscow": ["27612099999"],
    "Saint Petersburg": ["26063099999"],
    "Voronezh": ["34123099999"],
    "Rostov-on-Don": ["34731099999", "34730099999"],
    "Nizhny Novgorod": ["27459099999"],
    "Kaliningrad": ["26702099999"],
    "Kazan": ["27595099999"],
    "Yekaterinburg": ["28440099999"],
    "Kyiv": ["33345099999"],
    "Vilnius": ["26730099999"],
    "Riga": ["26422099999", "26422599999"],
    "Tallinn": ["26038099999"],
    "Warsaw": ["12375099999"],
    "Almaty": ["36870099999"],
    "Astana": ["35188099999"],
    "Vienna": ["11035099999"],
}
JAN1 = os.environ.get("NYS_DAY", "1231") == "0101"
YEARS = range(1973, 2027 if JAN1 else 2026)
DAYS = ("12-31", "01-01") if JAN1 else ("12-31",)
TAG = "0101" if JAN1 else "1231"
HOURLY = "https://noaa-global-hourly-pds.s3.amazonaws.com/{y}/{s}.csv"
GSOD = "https://www.ncei.noaa.gov/data/global-summary-of-the-day/access/{y}/{s}.csv"
KEEP = ["STATION", "DATE", "REPORT_TYPE", "SOURCE", "MW1", "MW2", "MW3",
        "AW1", "AW2", "AW3", "AJ1", "AY1"] + (["TMP", "AA1", "AA2"] if JAN1 else [])


def get(url):
    for attempt in range(3):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return r.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            time.sleep(5)
        except Exception:
            time.sleep(5)
    return "ERROR"


def hourly(job):
    city, s, y = job
    text = get(HOURLY.format(y=y, s=s))
    if text in (None, "ERROR"):
        return [(city, s, y, text or "missing")]
    out = []
    for row in csv.DictReader(io.StringIO(text)):
        if row["DATE"][5:10] in DAYS:
            out.append([city] + [row.get(k, "") for k in KEEP])
    return out or [(city, s, y, "no 31 Dec rows")]


def daily(job):
    city, s, y = job
    text = get(GSOD.format(y=y, s=s))
    if text in (None, "ERROR"):
        return []
    out = []
    for row in csv.DictReader(io.StringIO(text)):
        if row["DATE"][5:10] in DAYS:
            out.append([city, s, row["DATE"], row["SNDP"].strip(), row["FRSHTT"].strip(),
                        row["TEMP"].strip(), row["PRCP"].strip()]
                       + ([row["MAX"].strip(), row["MIN"].strip()] if JAN1 else []))
            if not JAN1:
                break
    return out


def main(outdir):
    jobs = [(c, s, y) for c, ids in STATIONS.items() for s in ids for y in YEARS]
    with ThreadPoolExecutor(6) as ex:
        h = list(ex.map(hourly, jobs))
    rows = [r for part in h for r in part]
    with open(f"{outdir}/isd-{TAG}.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["city"] + KEEP)
        w.writerows(r for r in rows if len(r) != 4)
    with open(f"{outdir}/isd-missing{'-0101' if JAN1 else ''}.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["city", "station", "year", "status"])
        w.writerows(r for r in rows if len(r) == 4)
    with ThreadPoolExecutor(4) as ex:
        d = list(ex.map(daily, jobs))
    with open(f"{outdir}/gsod-{TAG}.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["city", "station", "date", "SNDP", "FRSHTT", "TEMP", "PRCP"]
                   + (["MAX", "MIN"] if JAN1 else []))
        for part in d:
            for r in part:
                w.writerow(r)


if __name__ == "__main__":
    main(sys.argv[1])
