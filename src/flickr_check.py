"""Flickr geotagged photos of the New Year night: blind tile labels -> city-night
labels -> agreement with the station (calibration) and, if that passes, labels
for the open city-years (CRITERIA.md, 2026-12-14: geotagged photos and the
Flickr amendment).

Input (data/raw/flickr, not in git): out/sheet-keys.tsv (sheet id -> city|year),
out/tiles.tsv (sheet, tile, server/id_secret), labels-*.csv (sheet,tile,label
from the blind rater). results/year-city.csv for the station and gridded series.
Output: data/flickr-photos.csv (public: city, year, photo link, label),
results/flickr-nights.csv, results/flickr-agreement.csv.

Usage: python -I src/flickr_check.py
"""
import csv
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw" / "flickr"
YC = {(r["city"], r["year"]): r for r in csv.DictReader((ROOT / "results" / "year-city.csv").open(encoding="utf-8"))}


def read_tsv(p):
    return [l.rstrip("\n").split("\t") for l in p.open(encoding="utf-8") if l.strip()]


def photo_rule(c):
    w, g = c["white"], c["green"]
    if w and g:
        return "conflict"
    if w:
        return "white"
    if g:
        return "green"
    return "patchy" if c["patchy"] else "unclear"


def majority(c):
    w, g = c["white"], c["green"]
    if w == g:
        return "conflict" if w else ("patchy" if c["patchy"] else "unclear")
    return "white" if w > g else "green"


def main():
    keys = dict(read_tsv(RAW / "out" / "sheet-keys.tsv"))
    tiles = {(s, t): p for s, t, p in read_tsv(RAW / "out" / "tiles.tsv")}
    labels = {}
    for f in sorted(RAW.glob("labels-*.csv")):
        for r in csv.DictReader(f.open(encoding="utf-8")):
            labels[(r["sheet"].strip(), str(int(r["tile"])))] = r["label"].strip()

    photos, nights = [], []
    for sid, key in keys.items():
        city, year = key.split("|")
        c = Counter()
        for (s, t), p in tiles.items():
            if s != sid:
                continue
            lab = labels.get((s, t), "missing")
            c[lab] += 1
            photos.append(dict(city=city, year=year, url="https://www.flickr.com/photo.gne?id=" + p.split("/")[1].split("_")[0],
                               label=lab))
        rated = c["white"] + c["green"] + c["patchy"]
        y = YC.get((city, year), {})
        nights.append(dict(city=city, year=year, kind="calibration" if y.get("station_white", "") != "" else "open",
                           photos=sum(c.values()), white=c["white"], green=c["green"], patchy=c["patchy"],
                           unclear=c["unclear"], missing=c["missing"],
                           label=photo_rule(c) if rated >= 3 else "too few",
                           majority=majority(c) if rated >= 3 else "too few",
                           station_white=y.get("station_white", ""), station_depth_cm=y.get("station_depth_cm", ""),
                           era5land_white=y.get("era5land_white", ""), ims_white=y.get("ims_white", "")))
    photos.sort(key=lambda r: (r["city"], r["year"], r["url"]))
    nights.sort(key=lambda r: (r["kind"], r["city"], r["year"]))

    with (ROOT / "data" / "flickr-photos.csv").open("w", newline="", encoding="utf-8") as f:
        f.write("# Flickr photos geotagged within 5 km of the city point, taken on 31 December or 1 January\n"
                "# (exact date known), first 20 in Flickr's order; label from a blind rater who saw only\n"
                "# the thumbnails. Year = year of 31 December. Links only; see CRITERIA.md (2026-12-14).\n")
        w = csv.DictWriter(f, fieldnames=list(photos[0]))
        w.writeheader()
        w.writerows(photos)
    with (ROOT / "results" / "flickr-nights.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(nights[0]))
        w.writeheader()
        w.writerows(nights)

    out = []
    for col in ("label", "majority"):
        for ser in ("station_white", "era5land_white", "ims_white"):
            for kind in ("calibration", "open"):
                rs = [r for r in nights if r["kind"] == kind and r[ser] != "" and r[col] in ("white", "green")]
                agree = sum((r[col] == "white") == (r[ser] == "1") for r in rs)
                pat = [r for r in nights if r["kind"] == kind and r[ser] != "" and r[col] == "patchy"]
                out.append(dict(night_label=col, series=ser, nights=kind, compared=len(rs), agree=agree,
                                share=f"{agree / len(rs):.2f}" if rs else "",
                                white_vs_0=sum(r[col] == "white" and r[ser] == "0" for r in rs),
                                green_vs_1=sum(r[col] == "green" and r[ser] == "1" for r in rs),
                                patchy=len(pat), patchy_series_white=sum(r[ser] == "1" for r in pat),
                                conflict=sum(r[col] == "conflict" for r in nights if r["kind"] == kind and r[ser] != ""),
                                too_few_or_unclear=sum(r[col] in ("too few", "unclear") for r in nights
                                                       if r["kind"] == kind and r[ser] != "")))
    with (ROOT / "results" / "flickr-agreement.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]))
        w.writeheader()
        w.writerows(out)
    for r in out:
        print(r)


if __name__ == "__main__":
    main()
