"""Raw SYNOP reports for the other cities with gaps (CRITERIA.md, "raw SYNOP
for the other cities with gaps"): Kyiv, Kaliningrad, Vilnius, Riga, Rostov
on Don, Almaty, Astana, 31 December 2000-2025, rule S (a report without the
snow group is unknown).

1. Group 4 on the new overlap with station values: Voronezh 34123 against
   RIHMI; Almaty, Astana, Kaliningrad, Rostov on Don against ECA&D.
2. Context only (post hoc): how often a 06 UTC report without the snow
   group had a national value below 1 cm at CIS stations (Saint
   Petersburg, Brest, Voronezh against RIHMI).
3. Known white years per city: results/synop-cities.csv.
Checks 1 and 2 row by row: results/synop-overlap.csv.

Usage: python -I src/synop_cities.py   (after src/ogimet_snow.py)
"""
import csv
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from day import DATA, JAN1, RES, named_year  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OG = RES / ("ogimet-0101.csv" if JAN1 else "ogimet-1231.csv")
CITIES = [("Kyiv", "33345"), ("Kaliningrad", "26702"), ("Vilnius", "26730"), ("Riga", "26422"),
          ("Rostov-on-Don", "34730"), ("Almaty", "36870"), ("Astana", "35188")]
# (wmo, city, source, station prefix in data/snow-dates.csv)
OVERLAP = [("34123", "Voronezh", "rihmi", ""), ("36870", "Almaty", "ecad", ""),
           ("35188", "Astana", "ecad", ""), ("26702", "Kaliningrad", "ecad", ""),
           ("34730", "Rostov-on-Don", "ecad", "")]
CIS = [("26063", "Saint Petersburg", "rihmi", ""), ("33008", "Brest", "rihmi", ""),
       ("34123", "Voronezh", "rihmi", "")]


def national(pairs):
    out = {}
    for r in csv.DictReader((DATA / "snow-dates.csv").open(encoding="utf-8")):
        if named_year(r["date"]) is None or r["status"] != "value" or r["depth_cm"] == "":
            continue
        for wmo, city, src, pre in pairs:
            if r["city"] == city and r["source"] == src and r["station"].startswith(pre):
                out[(wmo, named_year(r["date"]))] = float(r["depth_cm"])
    return out


def main():
    og = {(r["wmo"], int(r["year"])): r
          for r in csv.DictReader(OG.open(encoding="utf-8"))}
    merged = {(r["city"], int(r["year"])): r
              for r in csv.DictReader((RES / "year-city.csv").open(encoding="utf-8"))}

    nat = national(OVERLAP)
    g4 = [(k, d, og[k]) for k, d in sorted(nat.items())
          if k in og and og[k]["state"] in ("white", "green", "patchy")]
    agree = [x for x in g4 if (x[1] >= 1) == (x[2]["state"] == "white")]
    print("1. group 4 on the new overlap: %d city-years, agree %d" % (len(g4), len(agree)))
    for k, d, o in g4:
        if (d >= 1) != (o["state"] == "white"):
            print("   mismatch", k, d, o["state"], o["group"])

    cis = national(CIS)
    sil = [(k, d) for k, d in sorted(cis.items())
           if k in og and og[k]["report_06"] == "1" and not og[k]["group"].startswith("4")]
    print("2. (post hoc) CIS silent 06 reports: %d, national below 1 cm %d" % (
        len(sil), sum(d < 1 for _, d in sil)))
    for k, d in sil:
        if d >= 1:
            print("   silent with snow", k, d)
    names = {w: c for w, c, _, _ in OVERLAP + CIS}
    with (RES / "synop-overlap.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["check", "wmo", "city", "year", "national_cm", "synop_state", "group"])
        for (wmo, y), d, o in g4:
            w.writerow(["group4", wmo, names[wmo], y, d, o["state"], o["group"]])
        for (wmo, y), d in sil:
            w.writerow(["cis_silent", wmo, names[wmo], y, d, og[(wmo, y)]["state"], og[(wmo, y)]["group"]])

    rows = []
    for city, wmo in CITIES:
        for y in range(2000, 2026):
            o = og.get((wmo, y))
            if not o:
                state, cm, grp = "no report", "", ""
            elif o["state"] == "unknown":
                state, cm, grp = ("silent" if o["report_06"] == "1" else "unknown"), "", ""
            else:
                state, cm, grp = o["state"], o["depth_cm"], o["group"]
            m = merged.get((city, y), {})
            rows.append([city, y, wmo, state, cm, grp, m.get("station_depth_cm", ""),
                         m.get("era5land_white", ""), m.get("ims_white", "")])
    with (RES / "synop-cities.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["city", "year", "wmo", "synop_state", "synop_cm", "group",
                    "station_cm", "era5land_white", "ims_white"])
        w.writerows(rows)
    print("3. per city, 2000-2025 (years without a station value in brackets)")
    for city, _ in CITIES:
        x = [r for r in rows if r[0] == city]
        gap = [r for r in x if r[6] == ""]
        c = Counter("not white" if r[3] in ("green", "patchy") else r[3] for r in x)
        cg = Counter("not white" if r[3] in ("green", "patchy") else r[3] for r in gap)
        print("   %-14s white %2d (%2d), not white %d (%d), silent %2d (%2d), no report %2d (%2d) | gap years %d" % (
            city, c["white"], cg["white"], c["not white"], cg["not white"], c["silent"], cg["silent"],
            c["no report"] + c["unknown"], cg["no report"] + cg["unknown"], len(gap)))


if __name__ == "__main__":
    main()
