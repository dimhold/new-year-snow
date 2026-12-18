"""Meteosat snow mask H SAF H10 on 31 December 2011-2025 at the city points
(CRITERIA.md, sections of 2026-12-13 and the note on class codes of 2026-12-14).

Input: data/raw/hsaf/files/h10_YYYY1231_day_merged.H5 (the H SAF order, not in
git; see README), data/cities.csv, results/year-city.csv,
results/indirect-check.csv (photo, video and news labels).
Output: results/hsaf-nights.csv (one row per city night) and
results/hsaf-agreement.csv (answer rate and agreement counts).

Classes: 0 snow -> white, 85 snow-free land -> green, anything else no answer.
Point = the pixel nearest the city point; sensitivity = majority of the 3 x 3
pixels around it, counting only pixels that answer (tie = no answer).

Needs h5py and numpy (the only script of the topic that does).
Usage: python -I src/hsaf_check.py
"""
import csv
from pathlib import Path

import h5py
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw" / "hsaf" / "files"
YEARS = range(2011, 2026)
CLASS = {0: "white", 85: "green"}
MAX_DEG = 0.1  # nearest pixel farther than this: city outside the H10 area
OUTSIDE = {"Almaty", "Astana"}  # east of 45 E, outside the H10 area (CRITERIA); Astana sits on the disk edge


def read_csv(path):
    with path.open(encoding="utf-8") as f:
        return list(csv.DictReader(l for l in f if not l.startswith("#")))


def label_3x3(block):
    votes = [CLASS[v] for v in block.ravel().tolist() if v in CLASS]
    w, g = votes.count("white"), votes.count("green")
    return "white" if w > g else "green" if g > w else ""


def main():
    cities = read_csv(ROOT / "data" / "cities.csv")
    yc = {(r["city"], r["year"]): r for r in read_csv(ROOT / "results" / "year-city.csv")}
    photo = {(r["city"], r["year"]): r["label"] for r in read_csv(ROOT / "results" / "indirect-check.csv")}

    rows = []
    for year in YEARS:
        fn = RAW / f"h10_{year}1231_day_merged.H5"
        if not fn.exists():
            for c in cities:
                rows.append(dict(city=c["city"], year=year, h10_code="", h10="missing file", h10_3x3=""))
            continue
        with h5py.File(fn, "r") as f:
            sc = f["SC"][:]
            lat = f["LAT"][:] / 100.0
            lon = f["LON"][:] / 100.0
        valid = (np.abs(lat) <= 90) & (lat != 90)
        for c in cities:
            la, lo = float(c["lat"]), float(c["lon"])
            d = np.where(valid, (lat - la) ** 2 + ((lon - lo) * np.cos(np.radians(la))) ** 2, np.inf)
            i, j = np.unravel_index(np.argmin(d), d.shape)
            if c["city"] in OUTSIDE or np.sqrt(d[i, j]) > MAX_DEG:
                rows.append(dict(city=c["city"], year=year, h10_code="", h10="outside area", h10_3x3=""))
                continue
            code = int(sc[i, j])
            rows.append(dict(city=c["city"], year=year, h10_code=code, h10=CLASS.get(code, ""),
                             h10_3x3=label_3x3(sc[max(i - 1, 0):i + 2, max(j - 1, 0):j + 2])))

    for r in rows:
        y = yc.get((r["city"], str(r["year"])), {})
        r["station_white"] = y.get("station_white", "")
        r["era5land_white"] = y.get("era5land_white", "")
        r["ims_white"] = y.get("ims_white", "")
        r["photo_label"] = photo.get((r["city"], str(r["year"])), "")

    with (ROOT / "results" / "hsaf-nights.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    out = []
    inside = [r for r in rows if r["h10"] not in ("outside area", "missing file")]
    for view in ("h10", "h10_3x3"):
        ans = [r for r in inside if r[view] in ("white", "green")]
        out.append(dict(view=view, measure="answer rate", n=len(inside), agree=len(ans),
                        white_vs_0="", green_vs_1="", detail=f"{len(ans)}/{len(inside)} = {len(ans) / len(inside):.0%}"))
        for ref, wanted in (("station_white", ("0", "1")), ("ims_white", ("0", "1")), ("era5land_white", ("0", "1"))):
            both = [r for r in ans if r[ref] in wanted]
            agree = sum((r[view] == "white") == (r[ref] == "1") for r in both)
            w0 = [r for r in both if r[view] == "white" and r[ref] == "0"]
            g1 = [r for r in both if r[view] == "green" and r[ref] == "1"]
            out.append(dict(view=view, measure=f"vs {ref}", n=len(both), agree=agree, white_vs_0=len(w0),
                            green_vs_1=len(g1),
                            detail="; ".join(f"{r['city']} {r['year']} {r[view]}/{r[ref]}" for r in w0 + g1)))
        both = [r for r in ans if r["photo_label"] in ("white", "green")]
        agree = sum(r[view] == r["photo_label"] for r in both)
        out.append(dict(view=view, measure="vs photo label", n=len(both), agree=agree, white_vs_0="", green_vs_1="",
                        detail="; ".join(f"{r['city']} {r['year']} {r[view]}/{r['photo_label']}"
                                         for r in both if r[view] != r["photo_label"])))
        open_ = [r for r in ans if r["station_white"] == ""]
        out.append(dict(view=view, measure="no station value", n=len(open_),
                        agree=sum(r[view] == "white" for r in open_), white_vs_0="", green_vs_1="",
                        detail="white count in agree; " + "; ".join(
                            f"{r['city']} {r['year']} {r[view]} (IMS {r['ims_white'] or '-'}, "
                            f"ERA5 {r['era5land_white'] or '-'}, photo {r['photo_label'] or '-'})" for r in open_)))
    with (ROOT / "results" / "hsaf-agreement.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]))
        w.writeheader()
        w.writerows(out)
    for o in out:
        print(o["view"], o["measure"], o["n"], o["agree"], o["white_vs_0"], o["green_vs_1"], o["detail"][:300])


if __name__ == "__main__":
    main()
