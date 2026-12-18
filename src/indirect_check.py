"""Set the indirect labels (photos, video, news of the New Year night) against
the station series, ERA5-Land and IMS (CRITERIA.md, after the topic was
closed, part B).

Input: data/indirect-labels.csv, results/year-city.csv, results/belarus-synop.csv,
results/synop-cities.csv (the snow group of the raw 06 UTC report: white or green
where it answers; added after the science review of 14 December, B2).
Output: results/indirect-check.csv (one row per city-year with a label and the
three series) and results/indirect-agreement.csv (agreement counts).

Agreement counts only white/green labels against 1/0; patchy is counted apart.
"no service" leaves out labels resting only on a weather-service statement.

With NYS_DAY=0101 (CRITERIA.md, section of 2026-12-17, part C) the same labels
are set against the 1 January results (results/jan1/), and a second label set is
rebuilt by the same rule from the items whose scene time starts with "01.01"
(data/indirect-items.csv); a column label_set tells them apart.

Usage: python -I src/indirect_check.py
"""
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from day import JAN1, RES  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
LAB = [r for r in csv.DictReader(l for l in (ROOT / "data" / "indirect-labels.csv").open(encoding="utf-8")
                                 if not l.startswith("#"))]
YC = {(r["city"], r["year"]): r for r in csv.DictReader((RES / "year-city.csv").open(encoding="utf-8"))}
SYNOP = {}
for _fn in ("belarus-synop.csv", "synop-cities.csv"):
    for _r in csv.DictReader((RES / _fn).open(encoding="utf-8")):
        SYNOP[(_r["city"], _r["year"])] = {"white": "1", "green": "0"}.get(_r["synop_state"], "")
SERIES = ("station_white", "synop_white", "era5land_white", "ims_white")


def jan1_labels():
    """City-year labels from the items whose scene time starts with 01.01, by the rule of part B."""
    items = [r for r in csv.DictReader(l for l in (ROOT / "data" / "indirect-items.csv").open(encoding="utf-8")
                                       if not l.startswith("#"))]
    got = {}
    for r in items:
        if r["excluded"] or not r["scene_time"].strip().startswith("01.01") \
                or r["label_used"] not in ("white", "green", "patchy"):
            continue
        got.setdefault((r["city"], r["year"]), []).append(r)
    out = []
    for (c, y), its in sorted(got.items()):
        labs = {r["label_used"] for r in its}
        lab = "conflict" if {"white", "green"} <= labs else "white" if "white" in labs else \
            "green" if "green" in labs else "patchy"
        out.append(dict(city=c, year=y, label=lab,
                        service_only=str(int(all(r["type"].startswith("service") for r in its)))))
    return out


def main():
    rows = []
    sets = [("all items", LAB)] + ([("items of 1 January", jan1_labels())] if JAN1 else [])
    for name, labels in sets:
        for l in labels:
            if l["label"] == "none":
                continue
            y = YC.get((l["city"], l["year"]), {})
            rows.append(dict(**({"label_set": name} if JAN1 else {}),
                             city=l["city"], year=l["year"], label=l["label"], service_only=l["service_only"],
                             **{s: y.get(s, "") for s in SERIES if s != "synop_white"},
                             synop_white=SYNOP.get((l["city"], l["year"]), "")))
    with (RES / "indirect-check.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    out = []
    groups = (("cities with a station value", lambda r: r["station_white"] != ""),
              ("cities without a station value", lambda r: r["station_white"] == ""),
              ("without a station value or a SYNOP answer",
               lambda r: r["station_white"] == "" and r["synop_white"] == ""),
              ("all city-years", lambda r: True))
    for name, _ in sets:
        for s in SERIES:
            for scope in ("all", "no service"):
                for group, cond in groups:
                    sel = [r for r in rows if r.get("label_set", "all items") == name and cond(r)
                           and r[s] != "" and (scope == "all" or r["service_only"] == "0")]
                    wg = [r for r in sel if r["label"] in ("white", "green")]
                    agree = [r for r in wg if (r["label"] == "white") == (r[s] == "1")]
                    dis = ["%s %s %s/%s" % (r["city"], r["year"], r["label"], r[s]) for r in wg if r not in agree]
                    pat = [r for r in sel if r["label"] == "patchy"]
                    out.append(dict(**({"label_set": name} if JAN1 else {}), series=s, scope=scope, group=group,
                                    white_green_labels=len(wg), agree=len(agree),
                                    green_label_series_white=sum(r["label"] == "green" and r[s] == "1" for r in wg),
                                    white_label_series_green=sum(r["label"] == "white" and r[s] == "0" for r in wg),
                                    patchy=len(pat), patchy_series_white=sum(r[s] == "1" for r in pat),
                                    disagreements="; ".join(dis)))
    with (RES / "indirect-agreement.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]))
        w.writeheader()
        w.writerows(out)


if __name__ == "__main__":
    main()
