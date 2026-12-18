"""Rostov-on-Don: the ECA&D series (STAID 403, SOUID 117357) against
independent records of the same station.

The original archive (RIHMI-WDC) has no daily snow series for Rostov in its
open data set, so the copy cannot be checked against it. Instead this script
reads the raw ECA&D file and the GHCN Daily file of the same station
(RSM00034730: TMAX, PRCP) and writes

  results/rostov-zero-runs.csv   runs of 0 cm (flag 0) longer than 200 days and
                                 what follows them (a value or missing data)
  results/rostov-winters.csv     per winter, November to March: days with
                                 TMAX, days with TMAX below 0, days with
                                 precipitation at TMAX of 0 or lower, ECA&D
                                 days with at least 1 cm and valid days

Usage: python -I src/check_rostov.py
"""
import collections
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ECAD = ROOT / "data" / "raw" / "ecad" / "SD_STAID000403.txt"
GHCN = ROOT / "data" / "raw" / "ghcn" / "RSM00034730.dly"
RES = ROOT / "results"


def main():
    eca = {}
    for l in ECAD.open(encoding="latin-1"):
        p = l.split(",")
        if len(p) < 5 or not p[0].strip().isdigit():
            continue
        eca[p[2].strip()] = (int(p[3]), p[4].strip())

    runs, run = [], []
    for d in sorted(eca):
        sd, q = eca[d]
        if q == "0" and sd == 0:
            run.append(d)
            continue
        if len(run) > 200:
            runs.append((run[0], run[-1], len(run), "missing" if q == "9" else "value"))
        run = []
    if len(run) > 200:
        runs.append((run[0], run[-1], len(run), "end of file"))
    with (RES / "rostov-zero-runs.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["first_day", "last_day", "days", "followed_by"])
        w.writerows(runs)

    v = collections.defaultdict(dict)
    for l in GHCN.open():
        e = l[17:21]
        if e not in ("TMAX", "PRCP"):
            continue
        y, m = int(l[11:15]), int(l[15:17])
        for d in range(31):
            x = int(l[21 + 8 * d:26 + 8 * d])
            if x != -9999 and not l[27 + 8 * d].strip():
                v[(y, m, d + 1)][e] = x

    years = sorted({int(k[:4]) for k in eca})
    with (RES / "rostov-winters.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["winter_from_nov", "ghcn_tmax_days", "ghcn_days_tmax_below_0",
                    "ghcn_days_precip_tmax_0_or_below", "ecad_days_ge_1cm", "ecad_valid_days"])
        for yr in years:
            def inw(y, m):
                return (y == yr and m in (11, 12)) or (y == yr + 1 and m in (1, 2, 3))
            n = ice = sf = 0
            for (y, m, d), r in v.items():
                if inw(y, m) and "TMAX" in r:
                    n += 1
                    ice += r["TMAX"] < 0
                    sf += r["TMAX"] <= 0 and r.get("PRCP", 0) > 0
            es = ev = 0
            for k, (sd, q) in eca.items():
                if inw(int(k[:4]), int(k[4:6])) and q == "0":
                    ev += 1
                    es += sd > 0
            w.writerow([yr, n, ice, sf, es, ev])


if __name__ == "__main__":
    main()
