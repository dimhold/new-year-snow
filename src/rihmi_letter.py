"""RIHMI-WDC snow depth on 31 December sent by letter on 2026-12-14 (and on
1 January, sent on 2026-12-17: run with NYS_DAY=0101, results in results/jan1/) for
Kaliningrad 26702, Minsk 26850, Kyiv 33345 and Rostov-on-Don 34730
(CRITERIA.md, section of 2026-12-14 "RIHMI-WDC data by letter").

Input: data/raw/rihmi-letter/files/*.csv (cp1251, ';', not in git: data
sent to the owner), results/year-city.csv, results/merged.csv, results/synop-cities.csv,
results/belarus-synop.csv, data/indirect-labels.csv.
Output: results/rihmi-letter.csv (one row per station year) and
results/rihmi-letter-summary.csv (overlap agreement and open years answered).

Usage: python -I src/rihmi_letter.py
"""
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from day import JAN1, RES  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw" / "rihmi-letter" / ("files-0101" if JAN1 else "files")
MD = ("1", "1") if JAN1 else ("12", "31")
CITY = {"26702": "Kaliningrad", "26850": "Minsk", "33345": "Kyiv", "34730": "Rostov-on-Don"}
SYNOP_ANSWER = {"white", "green", "patchy"}


def value(p):
    """Rule of "RIHMI added": H not 9999, Q1 not 9, Q2 = Q3 = 0; Q1 1-3 is 0 cm."""
    h, q1, q2, q3 = p[4].strip(), p[6].strip(), p[7].strip(), p[8].strip()
    if h in ("", "9999") or q1 == "9" or q2 != "0" or q3 != "0":
        return None
    return 0 if q1 in ("1", "2", "3") else int(h)


def main():
    yc = {(r["city"], int(r["year"])): r for r in csv.DictReader((RES / "year-city.csv").open(encoding="utf-8"))}
    # since the fold-in the series holds the letter itself: the reference is the station value
    # from any other source (results/merged.csv, threshold 1, source not rihmi_letter)
    other = {(r["city"], int(r["year"])): r for r in csv.DictReader((RES / "merged.csv").open(encoding="utf-8"))
             if r["threshold"] == "1" and r["source"] not in ("", "rihmi_letter")}
    synop = {}
    for fn in ("synop-cities.csv", "belarus-synop.csv"):
        for r in csv.DictReader((RES / fn).open(encoding="utf-8")):
            synop[(r["city"], int(r["year"]))] = r["synop_state"]

    label = {(r["city"], int(r["year"])): r["label"]
             for r in csv.DictReader(l for l in (ROOT / "data" / "indirect-labels.csv").open(encoding="utf-8")
                                     if not l.startswith("#"))}

    rows = []
    for fn in sorted(RAW.glob("*.csv")):
        lines = fn.read_text(encoding="cp1251").splitlines()
        for line in lines[1:]:
            p = line.split(";")
            if len(p) < 9 or not p[1].strip().isdigit():
                continue
            if (p[2].strip(), p[3].strip()) != MD:
                continue
            city, year = CITY[p[0].strip()], int(p[1]) - (1 if JAN1 else 0)
            cm = value(p)
            y = yc.get((city, year), {})
            o = other.get((city, year))
            sw = o["white"] if o else ""
            st = synop.get((city, year), "")
            is_open = 2000 <= year <= 2025 and sw == "" and st not in SYNOP_ANSWER
            rows.append(dict(city=city, wmo=p[0].strip(), year=year, raw=";".join(x.strip() for x in p[4:9]),
                             letter_cm="" if cm is None else cm,
                             letter_white="" if cm is None else int(cm >= 1),
                             station_white=sw, station_cm=o["depth_cm"] if o else "", synop_state=st,
                             era5land_white=y.get("era5land_white", ""), ims_white=y.get("ims_white", ""),
                             photo_label=label.get((city, year), ""), open_year=int(is_open)))

    with (RES / "rihmi-letter.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    out = []
    for city in sorted(set(r["city"] for r in rows)) + ["all"]:
        rs = [r for r in rows if city in ("all", r["city"])]
        valid = [r for r in rs if r["letter_white"] != ""]
        both = [r for r in valid if r["station_white"] != ""]
        agree = [r for r in both if str(r["letter_white"]) == r["station_white"]]
        dis = [r for r in both if str(r["letter_white"]) != r["station_white"]]
        opn = [r for r in rs if r["open_year"]]
        ans = [r for r in opn if r["letter_white"] != ""]
        out.append(dict(city=city, years=f"{min(r['year'] for r in rs)}-{max(r['year'] for r in rs)}", rows=len(rs),
                        valid=len(valid), overlap=len(both), agree=len(agree),
                        disagreements="; ".join(f"{r['year']} letter {r['letter_cm']} cm / station {r['station_cm']}" for r in dis),
                        open_in_file=len(opn), open_answered=len(ans),
                        open_white=sum(r["letter_white"] == 1 for r in ans),
                        open_detail="; ".join(f"{r['year']} {r['letter_cm']}" for r in ans),
                        **{f"open_vs_{k}": "%d/%d" % (
                            sum(str(r["letter_white"]) == r[k] for r in ans if r[k] in ("0", "1")),
                            sum(r[k] in ("0", "1") for r in ans)) for k in ("era5land_white", "ims_white")},
                        open_vs_photo="%d/%d" % (
                            sum((r["letter_white"] == 1) == (r["photo_label"] == "white") for r in ans
                                if r["photo_label"] in ("white", "green")),
                            sum(r["photo_label"] in ("white", "green") for r in ans)),
                        open_unanswered="; ".join(f"{r['year']} ({r['raw'] or 'no row'})" for r in opn if r["letter_white"] == "")))
    with (RES / "rihmi-letter-summary.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]))
        w.writeheader()
        w.writerows(out)
    for o in out:
        print(o)


if __name__ == "__main__":
    main()
