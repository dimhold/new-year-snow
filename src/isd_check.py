"""NOAA ISD and GSOD on 31 December: snow depth and snowfall that day.

Reads data/raw/isd/isd-1231.csv and gsod-1231.csv (from src/isd_fetch.py),
results/year-city.csv (station series), results/ogimet-1231.csv is not needed.
CRITERIA.md, section of 2026-12-14.

Snow depth: ISD AJ1 group of the 06 UTC report, else 03 or 09 UTC. The codes
were matched against the raw SYNOP reports of the same mornings (OGIMET):
  depth 1-998 cm                  -> white
  depth 0                         -> green
  9999 with condition 3 (sss 997) -> green (less than 0.5 cm)
  9999 with condition 2 (sss 998) -> patchy (cover not continuous)
  anything else, or no AJ1        -> unknown (rule S)
Snowfall on 31 December: ISD present weather MW (ww 68-79, 83-88) or
automatic AW (WMO 4680 codes 67-78, 85-87) between 00 and 21 UTC, or the
GSOD daily snow flag (FRSHTT third digit; the GSOD day runs 00-24 UTC).

Writes
  results/isd-1231.csv          city, year, isd_state, isd_cm, hour, snowfall,
                                snowfall_source, station_white, station_cm
  results/isd-calibration.csv   agreement and snowfall tables
With NYS_DAY=0101 (CRITERIA.md, section of 2026-12-17, part C): the same reading
on the 1 January rows of data/raw/isd/isd-0101.csv and gsod-0101.csv (snowfall
00-21 UTC of 1 January), the year named by 31 December, against
results/jan1/year-city.csv; writes results/jan1/isd-0101.csv and
results/jan1/isd-calibration.csv, with the open city years (no station value,
no SYNOP answer) that ISD answers.
Usage: python -I src/isd_check.py
"""
import csv
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from day import JAN1, MMDD, RES  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw" / "isd"
TAG = "0101" if JAN1 else "1231"
OUT = RES / ("isd-%s.csv" % TAG)
CAL = RES / "isd-calibration.csv"


def named(date):
    return int(date[:4]) - (1 if JAN1 else 0)
SNOW_MW = set(range(68, 80)) | set(range(83, 89))
SNOW_AW = set(range(67, 79)) | {85, 86, 87}


def depth_state(aj1):
    a = aj1.split(",")
    if len(a) < 2:
        return None
    d, cond = a[0], a[1]
    if d == "9999":
        if cond == "3":
            return ("green", "0")
        if cond == "2":
            return ("patchy", "")
        return None
    if not d.isdigit():
        return None
    cm = int(d)
    return ("white", str(cm)) if cm >= 1 else ("green", "0")


def ww(field):
    v = field.split(",")[0] if field else ""
    return int(v) if v.isdigit() else None


def main():
    depth = {}   # (city, year) -> (state, cm, hour)
    fall = defaultdict(set)
    for r in csv.DictReader(open(RAW / ("isd-%s.csv" % TAG), encoding="utf-8")):
        if r["DATE"][5:10] != MMDD:
            continue
        key = (r["city"], named(r["DATE"]))
        hour = int(r["DATE"][11:13])
        if hour <= 21:
            for f in ("MW1", "MW2", "MW3"):
                if ww(r[f]) in SNOW_MW:
                    fall[key].add("ISD-MW")
            for f in ("AW1", "AW2", "AW3"):
                if ww(r[f]) in SNOW_AW:
                    fall[key].add("ISD-AW")
        if r["AJ1"] and hour in (3, 6, 9):
            s = depth_state(r["AJ1"])
            if s is None:
                continue
            old = depth.get(key)
            # 06 UTC first, then 03, then 09
            rank = {6: 0, 3: 1, 9: 2}[hour]
            if old is None or rank < old[3]:
                depth[key] = (s[0], s[1], hour, rank)
    gsod = set()
    for r in csv.DictReader(open(RAW / ("gsod-%s.csv" % TAG), encoding="utf-8")):
        if r["date"][5:10] != MMDD:
            continue
        key = (r["city"], named(r["date"]))
        gsod.add(key)
        if len(r["FRSHTT"]) == 6 and r["FRSHTT"][2] == "1":
            fall[key].add("GSOD")
    isd_years = {(r["city"], named(r["DATE"]))
                 for r in csv.DictReader(open(RAW / ("isd-%s.csv" % TAG), encoding="utf-8"))
                 if r["DATE"][5:10] == MMDD}
    station = {}
    for r in csv.DictReader(open(RES / "year-city.csv", encoding="utf-8")):
        station[(r["city"], int(r["year"]))] = (r["station_white"], r["station_depth_cm"])

    keys = sorted(set(depth) | isd_years | gsod)
    rows = []
    for k in keys:
        st = depth.get(k)
        sw, scm = station.get(k, ("", ""))
        has_wx = k in isd_years or k in gsod
        rows.append({
            "city": k[0], "year": k[1],
            "isd_state": st[0] if st else "unknown",
            "isd_cm": st[1] if st else "",
            "hour": st[2] if st else "",
            "snowfall": (1 if fall.get(k) else 0) if has_wx else "",
            "snowfall_source": "+".join(sorted(fall.get(k, ()))),
            "station_white": sw, "station_cm": scm,
        })
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    # calibration of depth: white/green from ISD against the station value
    cal = []
    known = [r for r in rows if r["station_white"] in ("0", "1")]
    wg = [r for r in known if r["isd_state"] in ("white", "green")]
    agree = sum((r["isd_state"] == "white") == (r["station_white"] == "1") for r in wg)
    cal.append(["depth", "city years with station value and ISD white/green", len(wg), agree,
                "; ".join(f'{r["city"]} {r["year"]} isd {r["isd_state"]} {r["isd_cm"]} / station {r["station_cm"]}'
                          for r in wg if (r["isd_state"] == "white") != (r["station_white"] == "1"))])
    for lo, hi in ((1973, 1999), (2000, 2025)):
        part = [r for r in wg if lo <= r["year"] <= hi]
        cal.append(["depth", f"same, {lo}-{hi}", len(part),
                    sum((r["isd_state"] == "white") == (r["station_white"] == "1") for r in part), ""])
    pat = [r for r in known if r["isd_state"] == "patchy"]
    cal.append(["depth", "ISD patchy, station white", len(pat),
                sum(r["station_white"] == "1" for r in pat), ""])
    # snowfall against the station morning value
    sf = [r for r in known if r["snowfall"] != ""]
    for flag in (1, 0):
        part = [r for r in sf if r["snowfall"] == flag]
        cal.append(["snowfall", f"snowfall={flag}: station white", len(part),
                    sum(r["station_white"] == "1" for r in part), ""])
    late = [r for r in sf if r["snowfall"] == 1 and r["station_white"] == "0"]
    cal.append(["snowfall", "snowfall with 0 cm in the morning", len(late), "",
                "; ".join(f'{r["city"]} {r["year"]}' for r in late)])
    if JAN1:  # open city years: no station value, no SYNOP answer
        syn = {}
        for fn in ("belarus-synop.csv", "synop-cities.csv"):
            for r in csv.DictReader(open(RES / fn, encoding="utf-8")):
                syn[(r["city"], int(r["year"]))] = r["synop_state"]
        op = [r for r in rows if r["station_white"] == "" and syn.get((r["city"], r["year"])) not in ("white", "green")
              and 2000 <= r["year"] <= 2025]
        ans = [r for r in op if r["isd_state"] in ("white", "green", "patchy")]
        cal.append(["open", "open 2000-2025 city years with an ISD row; answered", len(op), len(ans),
                    "; ".join(f'{r["city"]} {r["year"]} {r["isd_state"]} {r["isd_cm"]}' for r in ans)])
    with open(CAL, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["what", "group", "n", "agree_or_white", "list"])
        w.writerows(cal)
    for c in cal:
        print(c[:4], (c[4][:300] if c[4] else ""))


if __name__ == "__main__":
    main()
