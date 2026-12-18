"""Calibrate the SYNOP reading (src/ogimet_snow.py) against national daily
values for the same station and 31 December.

Pairs (WMO index, city, national source, station field prefix in
data/snow-dates.csv):
  26063 Saint Petersburg  RIHMI
  33008 Brest             RIHMI
  26730 Vilnius           LHMT (2016-2025)
  26422 Riga              ECA&D piece 446:8883 (the airport series to 2008;
                          the later piece is another site)
  26038 Tallinn           ECA&D 11363

Writes results/ogimet-calibration.csv (one row per city-year) and prints
the two numbers CRITERIA.md asks for:
  - group 4 present: agreement of white (>= 1 cm) with the national value
  - no group 4 in an existing report: share with a national value below 1 cm

Also writes results/ogimet-vs-ghcn.csv: for each SYNOP report with snow,
whether GHCN Daily has a depth for that station and day.

Usage: python -I src/ogimet_calibrate.py   (after src/ogimet_snow.py)
"""
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from day import DATA, JAN1, RES, named_year  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OG = RES / ("ogimet-0101.csv" if JAN1 else "ogimet-1231.csv")
PAIRS = [
    ("26063", "Saint Petersburg", "rihmi", ""),
    ("33008", "Brest", "rihmi", ""),
    ("26730", "Vilnius", "lhmt", ""),
    ("26422", "Riga", "ecad", "446:8883"),
    ("26038", "Tallinn", "ecad", "11363:"),
]


def main():
    nat = {}
    for r in csv.DictReader((DATA / "snow-dates.csv").open(encoding="utf-8")):
        if named_year(r["date"]) is None or r["status"] != "value" or r["depth_cm"] == "":
            continue
        for wmo, city, src, pre in PAIRS:
            if r["city"] == city and r["source"] == src and r["station"].startswith(pre):
                nat[(wmo, named_year(r["date"]))] = float(r["depth_cm"])
    og = {(r["wmo"], int(r["year"])): r
          for r in csv.DictReader(OG.open(encoding="utf-8"))}
    rows = []
    for (wmo, y), d in sorted(nat.items()):
        o = og.get((wmo, y))
        if not o:
            continue
        city = [p[1] for p in PAIRS if p[0] == wmo][0]
        rows.append([city, wmo, y, d, o["report_06"], o["state"], o["depth_cm"], o["group"]])
    with (RES / "ogimet-calibration.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["city", "wmo", "year", "national_cm", "report_06", "synop_state",
                    "synop_cm", "group"])
        w.writerows(rows)

    g4 = [r for r in rows if r[7].startswith("4") and r[5] in ("white", "green", "patchy")]
    agree = sum((r[3] >= 1) == (r[5] == "white") for r in g4)
    print("group 4 present: %d city-years, agree %d (%.0f%%)" % (
        len(g4), agree, 100 * agree / len(g4) if g4 else 0))
    silent = [r for r in rows if r[4] == "1" and not r[7].startswith("4")]
    low = sum(r[3] < 1 for r in silent)
    print("06 report without group 4: %d city-years, national below 1 cm %d (%.0f%%)" % (
        len(silent), low, 100 * low / len(silent) if silent else 0))
    for r in rows:
        if (r in g4 and (r[3] >= 1) != (r[5] == "white")) or (r in silent and r[3] >= 1):
            print("  mismatch", r)


GHCN_IDS = {"26825": "BOM00026825", "26666": "BOM00026666", "26863": "BOM00026863",
            "26862": "BOM00026863", "33041": "BOM00033041", "26850": "BOM00026850",
            "33008": "BOM00033008", "26063": "RSM00026063", "26730": "LH000026730",
            "26422": "LG000026422", "26038": "EN000026038", "33345": "UPM00033345"}


def ghcn_1231(gid):
    """{year of the night: snow depth in cm} on 31 December (1 January in the 1 January run)
    from a GHCN Daily file (quality flag blank)."""
    out = {}
    f = ROOT / "data" / "raw" / "ghcn" / (gid + ".dly")
    mon, k = ("01", 0) if JAN1 else ("12", 30)
    for l in f.open():
        if l[17:21] == "SNWD" and l[15:17] == mon:
            v, q = int(l[21 + 8 * k:26 + 8 * k]), l[27 + 8 * k]
            if v != -9999 and not q.strip():
                out[int(l[11:15]) - JAN1] = v / 10
    return out


def versus_ghcn():
    """For each SYNOP report with group 4 showing snow: does GHCN have a value that day?

    Writes results/ogimet-vs-ghcn.csv and prints counts per station."""
    og = list(csv.DictReader(OG.open(encoding="utf-8")))
    rows = []
    for wmo, gid in GHCN_IDS.items():
        g = ghcn_1231(gid)
        for r in og:
            if r["wmo"] == wmo and r["state"] == "white":
                y = int(r["year"])
                rows.append([wmo, y, r["depth_cm"], g.get(y, "")])
    with (RES / "ogimet-vs-ghcn.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["wmo", "year", "synop_cm", "ghcn_cm"])
        w.writerows(rows)
    for wmo in GHCN_IDS:
        x = [r for r in rows if r[0] == wmo]
        if x:
            print("%s: SYNOP white %d, GHCN has a value %d" % (wmo, len(x), sum(r[3] != "" for r in x)))


if __name__ == "__main__":
    main()
    versus_ghcn()
