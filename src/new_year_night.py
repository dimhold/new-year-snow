"""Part D of CRITERIA.md, section of 2026-12-17: nights when the snow was gone by
the morning of 1 January (and, for balance, nights when it arrived).

Reads results/merged.csv (31 December) and results/jan1/merged.csv (1 January),
the per-source rows of both mornings (data/snow-dates.csv, data/jan1/snow-dates.csv),
the raw station files again for 29 December - 2 January (through src/series.py),
SYNOP (results/ogimet-1231.csv, results/jan1/ogimet-0101.csv), GHCN Daily
TMAX/TMIN/PRCP and, if present, data/raw/isd/isd-0101.csv (hours of the night).
Writes
  results/jan1/snow-gone-overnight.csv     white on 31 Dec, green on 1 Jan
  results/jan1/snow-arrived-overnight.csv  green on 31 Dec, white on 1 Jan
  results/jan1/thaw-base-rate.csv          the thaw mark over every city year with both
                                           mornings known (after the science review 04)
The thaw mark is the rule of CRITERIA (D): TMAX above 0 degC on 31 December or
1 January, or rain in the night (ISD). An ISD night temperature above 0 degC, which the
first version also counted, is not in the rule and was dropped after review 04 (it
changed no count). thaw_without_tmax_1jan leaves out TMAX of 1 January, which can fall
after the morning reading. For arrivals the verdict is "doubtful" when another
measured record already had the snow on 31 December (review 04, M2, post hoc).
Usage: python -I src/new_year_night.py   (after both runs of the pipeline)
"""
import csv
import os
import sys
from pathlib import Path

os.environ["NYS_DAY"] = "1231"  # raw readers in their 31 December form; days set below
sys.path.insert(0, str(Path(__file__).resolve().parent))
import series  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
RES = ROOT / "results"
OUT = RES / "jan1"
STATION_SOURCES = ("ecad", "ecad_gts", "ghcn", "hsdsd", "imgw", "lhmt", "rihmi", "rihmi_letter")
WMO = {"Minsk": "26850", "Brest": "33008", "Kaliningrad": "26702", "Kyiv": "33345",
       "Riga": "26422", "Tallinn": "26038", "Vilnius": "26730", "Rostov-on-Don": "34730",
       "Saint Petersburg": "26063", "Voronezh": "34123", "Moscow": "27612", "Kazan": "27595",
       "Nizhny Novgorod": "27459", "Yekaterinburg": "28440", "Almaty": "36870", "Astana": "35188",
       "Grodno": "26825", "Gomel": "33041", "Mogilev": "26863", "Vitebsk": "26666"}
ISD_RAIN = {str(c) for c in list(range(50, 68)) + list(range(80, 83)) + [91, 92]}  # drizzle, rain, showers of rain
ISD_SNOW = {str(c) for c in list(range(68, 80)) + list(range(83, 91))}


def read(path):
    return list(csv.DictReader(l for l in path.open(encoding="utf-8") if not l.startswith("#")))


def merged(path):
    out = {}
    for r in read(path):
        if r["threshold"] == "1" and r["source"]:
            out[(r["city"], int(r["year"]))] = (float(r["depth_cm"]), r["source"])
    return out


def per_source(path, mmdd):
    """(city, year) -> {source: depth} for one morning, valid values only."""
    out = {}
    for r in read(path):
        if r["date"][5:] != mmdd or r["status"] != "value" or (r["depth_cm"] == "" and r["cover"] == ""):
            continue
        if r["depth_cm"] == "":  # IMS gives cover only: 1 = snow in the cell
            r["depth_cm"] = r["cover"]
        y = int(r["date"][:4]) - (1 if mmdd == "01-01" else 0)
        out.setdefault((r["city"], y), {}).setdefault(r["source"], []).append(float(r["depth_cm"]))
    return out


def profiles():
    """(city, source) -> {date: [depth]} for 29 Dec - 2 Jan, from the raw station files."""
    days = {(12, 29), (12, 30), (12, 31), (1, 1), (1, 2)}
    series.wanted = lambda city, m, d: (m, d) in days
    st = series.stations()
    out = {}
    for gen in (series.ecad(st), series.ghcn(st, []), series.hsdsd(st), series.imgw(st), series.rihmi(st)):
        for city, src, station, date, depth, cover, status, obs in gen:
            if depth != "":
                out.setdefault((city, src), {}).setdefault(date, []).append(float(depth))
    return out


def ghcn_weather():
    """(city, date) -> {TMAX, TMIN, PRCP} in degC and mm, from the city's GHCN station."""
    ids = {r["ghcn"]: r["city"] for r in read(ROOT / "data" / "stations.csv") if r["ghcn"]}
    out = {}
    for gid, city in ids.items():
        p = ROOT / "data" / "raw" / "ghcn" / (gid + ".dly")
        if not p.exists():
            continue
        for line in p.open(encoding="latin-1"):
            el, y, m = line[17:21], int(line[11:15]), int(line[15:17])
            if el not in ("TMAX", "TMIN", "PRCP") or m not in (12, 1):
                continue
            for d in ((30, 31) if m == 12 else (1, 2)):
                v, q = line[21 + 8 * (d - 1):26 + 8 * (d - 1)], line[27 + 8 * (d - 1)]
                if v.strip() != "-9999" and q == " ":
                    out.setdefault((city, "%04d-%02d-%02d" % (y, m, d)), {})[el] = int(v) / 10
    return out


def synop():
    out = {}
    for path, k in ((RES / "ogimet-1231.csv", 0), (RES / "jan1" / "ogimet-0101.csv", 1)):
        for r in read(path):
            if r["report_06"] == "1" or r["group"]:
                out.setdefault((r["wmo"], int(r["year"])), ["", ""])[k] = \
                    (r["group"] if r["group"].startswith("4") else "silent" if r["report_06"] == "1" else "")
    return out


def isd_night():
    """(city, year) -> (max temp degC, rain reported, snow reported) from 31 Dec 06 UTC to 1 Jan 09 UTC."""
    p = ROOT / "data" / "raw" / "isd" / "isd-0101.csv"
    out = {}
    if not p.exists():
        return out
    for r in read(p):
        d = r["DATE"]
        if d[5:10] == "12-31" and d[11:13] >= "06":
            y = int(d[:4])
        elif d[5:10] == "01-01" and d[11:13] <= "09":
            y = int(d[:4]) - 1
        else:
            continue
        t = r.get("TMP", "")[:5]
        o = out.setdefault((r["city"], y), [None, 0, 0])
        if t and t not in ("+9999", "") and r.get("TMP", "")[6:7] in ("1", "5", "0", "4", "9", "A", "C", "I", "M", "P", "R", "U"):
            v = int(t) / 10
            o[0] = v if o[0] is None else max(o[0], v)
        codes = [r.get(k, "")[:2] for k in ("MW1", "MW2", "MW3")] + [r.get(k, "")[:2] for k in ("AW1", "AW2", "AW3")]
        o[1] |= any(c in ISD_RAIN for c in codes if c)
        o[2] |= any(c in ISD_SNOW for c in codes if c)
    return out


def fmt(v):
    return "" if v is None else ("%g" % v)


def main():
    a, b = merged(RES / "merged.csv"), merged(OUT / "merged.csv")
    s31 = per_source(ROOT / "data" / "snow-dates.csv", "12-31")
    s01 = per_source(ROOT / "data" / "jan1" / "snow-dates.csv", "01-01")
    prof, wx, syn, isd = profiles(), ghcn_weather(), synop(), isd_night()
    if not isd:
        print("warning: data/raw/isd/isd-0101.csv missing; the night weather columns stay empty", file=sys.stderr)
    head = ["threshold_cm", "city", "year", "depth_31dec", "depth_1jan", "source_31dec", "source_1jan",
            "same_source_29dec_2jan", "one_night_snow", "other_station_sources",
            "synop_31dec", "synop_1jan", "ims_31dec_1jan_2jan", "era5land_31dec_1jan",
            "tmax_31dec", "tmax_1jan", "tmin_1jan", "prcp_31dec", "prcp_1jan",
            "isd_night_max_temp", "isd_night_rain", "isd_night_snow", "thaw", "thaw_without_tmax_1jan",
            "verdict", "same_night_elsewhere"]
    for kind in ("gone", "arrived"):
      rows = []
      for t in (1, 10):
        gone = sorted(k for k in a if k in b and a[k][0] >= t and b[k][0] < t)
        came = sorted(k for k in a if k in b and a[k][0] < t and b[k][0] >= t)
        nights = {}
        for c, y in gone:
            nights.setdefault(y, []).append(c)
        for c, y in (gone if kind == "gone" else came):
            d31, src31 = a[(c, y)]
            d01, src01 = b[(c, y)]
            dates = ["%04d-12-29" % y, "%04d-12-30" % y, "%04d-12-31" % y, "%04d-01-01" % (y + 1), "%04d-01-02" % (y + 1)]
            p = prof.get((c, src31), {})
            vals = [p.get(d) for d in dates]
            # several ECA&D or GHCN stations per source: keep the one that gives the merged value on 31 Dec
            pick = []
            for v in vals:
                pick.append("" if not v else fmt(v[0] if len(v) == 1 else min(v, key=lambda x: abs(x - d31))))
            one_night = int(pick[1] != "" and float(pick[1]) < t) if kind == "gone" else ""
            others, measured_snow_1jan, measured_drop, measured_snow_31dec = [], False, False, False
            for src in STATION_SOURCES:
                if src in (src31,):
                    continue
                x31 = s31.get((c, y), {}).get(src)
                x01 = s01.get((c, y + 0), {}).get(src)
                if x31 or x01:
                    others.append("%s %s/%s" % (src, fmt(x31[0]) if x31 else "-", fmt(x01[0]) if x01 else "-"))
                    if x01 and x01[0] >= t and src != src01:
                        measured_snow_1jan = True
                    if x31 and x31[0] >= t and src not in ("ims", "era5_land"):
                        measured_snow_31dec = True
                    if x31 and x01 and x31[0] >= t and x01[0] < t:
                        measured_drop = True
            g = syn.get((WMO.get(c, ""), y), ["", ""])
            if g[1].startswith("4") and g[1][2:] not in ("997", "998", "999") and int(g[1][2:]) >= t:
                measured_snow_1jan = True
            if g[0].startswith("4") and g[0][2:] not in ("997", "998", "999") and int(g[0][2:]) >= t:
                measured_snow_31dec = True
            if g[0].startswith("4") and g[1].startswith("4"):
                s0 = g[0][2:] not in ("997", "999") and ((g[0][2:] == "998" and t == 1) or (g[0][2:] != "998" and int(g[0][2:]) >= t))
                s1 = g[1][2:] not in ("998",) and (g[1][2:] in ("997",) or int(g[1][2:]) < t)
                measured_drop |= s0 and s1
            ims = [s31.get((c, y), {}).get("ims"), s01.get((c, y), {}).get("ims"), s01.get((c, y), {}).get("ims_jan2")]
            era = [s31.get((c, y), {}).get("era5_land"), s01.get((c, y), {}).get("era5_land")]
            w31, w01, w02 = wx.get((c, dates[2]), {}), wx.get((c, dates[3]), {}), wx.get((c, dates[4]), {})
            n = isd.get((c, y), [None, 0, 0])
            thaw = int((w31.get("TMAX", -99) > 0) or (w01.get("TMAX", -99) > 0) or bool(n[1]))
            thaw_early = int((w31.get("TMAX", -99) > 0) or bool(n[1]))
            if kind == "gone":
                back = pick[4] != "" and float(pick[4]) >= t
                no_fall = not (w01.get("PRCP", 0) > 0 or n[2])
                if measured_snow_1jan or (back and no_fall):
                    verdict = "doubtful"
                elif measured_drop:
                    verdict = "confirmed"
                else:
                    verdict = "series only"
                elsewhere = " ".join(x for x in nights.get(y, []) if x != c)
            else:
                verdict = "doubtful" if measured_snow_31dec else ""
                elsewhere = ""
            rows.append([t, c, y, fmt(d31), fmt(d01), src31, src01, " ".join(x or "-" for x in pick), one_night,
                         "; ".join(others), g[0], g[1],
                         "/".join(("-" if v is None else str(int(v[0] >= 1))) for v in ims),
                         "/".join(("-" if v is None else fmt(v[0])) for v in era),
                         fmt(w31.get("TMAX")), fmt(w01.get("TMAX")), fmt(w01.get("TMIN")),
                         fmt(w31.get("PRCP")), fmt(w01.get("PRCP")),
                         fmt(n[0]), n[1] if (c, y) in isd else "", n[2] if (c, y) in isd else "",
                         thaw, thaw_early, verdict, elsewhere])
      name = "snow-gone-overnight.csv" if kind == "gone" else "snow-arrived-overnight.csv"
      with (OUT / name).open("w", encoding="utf-8", newline="") as f:
          w = csv.writer(f, lineterminator="\n")
          w.writerow(head)
          w.writerows(rows)
      print(name, len(rows))
      for r in rows:
          print("  " + " | ".join(str(x) for x in r))
    # base rate of the thaw mark, 1 cm, every city year with both mornings known
    base = []
    gone_cities = {c for (c, y) in a if (c, y) in b and a[(c, y)][0] >= 1 and b[(c, y)][0] < 1}
    for (c, y) in sorted(k for k in a if k in b):
        w31, w01 = wx.get((c, "%04d-12-31" % y), {}), wx.get((c, "%04d-01-01" % (y + 1)), {})
        n = isd.get((c, y))
        if not w31 and not w01 and n is None:
            continue
        n = n or [None, 0, 0]
        cat = ("white" if a[(c, y)][0] >= 1 else "green") + "-" + ("white" if b[(c, y)][0] >= 1 else "green")
        base.append((cat, c in gone_cities, int((w31.get("TMAX", -99) > 0) or (w01.get("TMAX", -99) > 0) or bool(n[1]))))
    with (OUT / "thaw-base-rate.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["mornings", "cities", "city_years_with_weather", "thaw"])
        for cat in ("white-white", "white-green", "green-white", "green-green"):
            for scope, keep in (("all", lambda g: True), ("cities with snow gone", lambda g: g)):
                sel = [x for x in base if x[0] == cat and keep(x[1])]
                w.writerow([cat, scope, len(sel), sum(x[2] for x in sel)])
    print((OUT / "thaw-base-rate.csv").read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
