"""Belarusian cities on 31 December 2000-2025 from raw SYNOP reports
(results/ogimet-1231.csv), read by rule S of CRITERIA.md (a report without
the snow group is unknown), next to ERA5-Land and IMS (results/year-city.csv).

Mogilev reports as 26863 and, in later years, as 26862; 26863 is used
first. Writes results/belarus-synop.csv and prints per city the counts of
white, not white (green or patchy), silent (06 UTC report without snow
group) and no report, and the agreement with ERA5-Land and IMS on the
years SYNOP decides.

Usage: python -I src/belarus_synop.py   (after src/ogimet_snow.py)
"""
import csv
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from day import DATA, JAN1, RES, named_year  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OG = RES / ("ogimet-0101.csv" if JAN1 else "ogimet-1231.csv")
CITIES = [("Grodno", ["26825"]), ("Vitebsk", ["26666"]), ("Mogilev", ["26863", "26862"]),
          ("Gomel", ["33041"]), ("Minsk", ["26850"]), ("Brest", ["33008"])]


def main():
    og = {(r["wmo"], int(r["year"])): r
          for r in csv.DictReader(OG.open(encoding="utf-8"))}
    yc = {(r["city"], int(r["year"])): r
          for r in csv.DictReader((RES / "year-city.csv").open(encoding="utf-8"))}
    rows = []
    for city, ws in CITIES:
        for y in range(2000, 2026):
            got = None
            for w in ws:
                x = og.get((w, y))
                if x and x["state"] != "unknown":
                    got = (w, x)
                    break
            if not got:
                w = next((w for w in ws if (w, y) in og), ws[0])
                x = og.get((w, y))
                state = "no report" if not x else ("silent" if x["report_06"] == "1" else "unknown")
                got = (w, {"state": state, "depth_cm": "", "group": ""})
            w, x = got
            q = yc.get((city, y), {})
            rows.append([city, y, w, x["state"], x["depth_cm"], x["group"],
                         q.get("station_depth_cm", ""), q.get("era5land_white", ""), q.get("ims_white", "")])
    with (RES / "belarus-synop.csv").open("w", newline="", encoding="utf-8") as f:
        wr = csv.writer(f)
        wr.writerow(["city", "year", "wmo", "synop_state", "synop_cm", "group",
                     "station_cm", "era5land_white", "ims_white"])
        wr.writerows(rows)
    for city, _ in CITIES:
        x = [r for r in rows if r[0] == city]
        c = Counter("not white" if r[3] in ("green", "patchy") else r[3] for r in x)
        known = [r for r in x if r[3] in ("white", "green", "patchy")]
        era = [r for r in known if r[7] != ""]
        ims = [r for r in known if r[8] != ""]
        ae = sum((r[3] == "white") == (r[7] == "1") for r in era)
        ai = sum((r[3] == "white") == (r[8] == "1") for r in ims)
        silent_era_white = sum(r[7] == "1" for r in x if r[3] == "silent")
        silent_ims_white = sum(r[8] == "1" for r in x if r[3] == "silent")
        print("%-8s white %2d, not white %d, silent %2d, no report %d | ERA5-Land agrees %d/%d, IMS %d/%d"
              " | silent years white in ERA5-Land %d, IMS %d" % (
                  city, c["white"], c["not white"], c["silent"], c["no report"] + c["unknown"],
                  ae, len(era), ai, len(ims), silent_era_white, silent_ims_white))


if __name__ == "__main__":
    main()
