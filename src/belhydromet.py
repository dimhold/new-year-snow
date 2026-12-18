"""Part B of CRITERIA.md, "1 January": Belhydromet's criterion and its list.

A New Year without snow (S10, S11) is a 1 January on which the snow cover
"was absent altogether": patches, traces and depths below 0.5 cm count as
snow. The morning value of 1 January is read from the raw files:
  HSDSD   absent if SD = 0 with SDC blank, 1 or 2 and the state of cover 0%
          (SCP 0 with SCC 0 or 2); SDC 3 or 4, or cover above 0%, is snow.
          If the state of cover is not valid (SCQ not 0), the site value
          alone decides and the row is marked.
  RIHMI   absent if Q1 = 1; Q1 = 2 or 3, or H >= 1 cm, is snow. The same rule
          reads the RIHMI-WDC letter of 2026-12-17 (1 January, Minsk to 1992).
  ECA&D   depth only: 0 cm is read as absent and marked "depth only".
  SYNOP   absent if the morning report has group 3 and no group 4; group 4
          with 997 or 998, or a depth, is snow; silence is unknown.
Order: HSDSD, RIHMI, RIHMI letter, ECA&D, SYNOP (CRITERIA.md, 2026-12-17). ERA5-Land (0.00 m = absent) and IMS (no
snow in the cell = absent) are shown beside, never deciding. Quality rules
as in the station series (HSDSD SDQ 0, RIHMI Q2 = Q3 = 0, ECA&D flag 0).

Writes
  results/jan1/belhydromet-minsk.csv   Minsk, 1 January 1975-2025, row by row
  results/jan1/belhydromet-quotes.csv  the 15 cm statement and the regional odds
and prints the summary.

Run after the 1 January pipeline (NYS_DAY=0101: series, merge, analyze,
ogimet_snow). Usage: python -I src/belhydromet.py
"""
import csv
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
RES = ROOT / "results" / "jan1"
# S11 (31 December 2025): "В последние 50 лет новый год без снега встречали в Минске в ..."
BELHYDROMET_MINSK = {1975, 1976, 1985, 1990, 1995, 2005, 2007, 2014, 2018, 2024, 2025}
FIRST, LAST = 1975, 2025  # years of 1 January
# city: (HSDSD index, RIHMI index, ECA&D STAID, SYNOP WMO indexes, RIHMI letter index)
CITIES = {"Minsk": ("26850", "", "399", ["26850"], "26850"),
          "Brest": ("33008", "33008", "653", ["33008"], ""),
          "Vitebsk": ("", "", "", ["26666"], "")}
# S11: "1 раз в 4-5 лет в центральной части, на севере 1 раз в 8 лет, а на крайнем юго-западе ... каждый второй"
REGION = {"Minsk": ("centre", "once in 4-5 years", 1 / 5, 1 / 4),
          "Vitebsk": ("north", "once in 8 years", 1 / 8, 1 / 8),
          "Brest": ("far south-west", "every second year", 1 / 2, 1 / 2)}


def hsdsd(idx):
    """{year of 1 January: (state, detail, mark)}"""
    out = {}
    if not idx:
        return out
    zf = zipfile.ZipFile(RAW / "hsdsd" / "soviet_snow_depth.zip")
    for line in zf.read("soviet_snow_depth/daily_data/dat%s.dat" % idx).decode("latin-1").splitlines():
        p = line.split(",")
        if len(p) < 9 or int(p[1]) != 1 or int(p[2]) != 1:
            continue
        y = int(p[0])
        scp, scc, scq = p[3].strip(), p[4].strip(), p[5].strip()
        sd = int(p[7])
        code = p[8].rjust(2)
        sdc = 0 if code[0] == " " else int(code[0])
        sdq = int(code[1])
        detail = "SD=%d SDC=%d SDQ=%d SCP=%s SCC=%s SCQ=%s" % (sd, sdc, sdq, scp, scc, scq)
        if sdq != 0 or sdc in (5, 9) or sd == 999:
            continue
        if sd >= 1 and sdc in (0, 6, 7):
            out[y] = ("snow", detail, "")
        elif sdc in (3, 4):
            out[y] = ("snow", detail, "")
        elif scq != "0":
            out[y] = ("absent", detail, "cover state not valid, site value only")
        elif scc == "1" or (scc in ("0", "2") and scp != "0"):
            out[y] = ("snow", detail, "")
        else:
            out[y] = ("absent", detail, "")
    return out


def rihmi(idx, letter=False):
    out = {}
    if not idx:
        return out
    if letter:
        path = RAW / "rihmi-letter" / "files-0101" / ("%s.csv" % idx)
        lines = path.read_text(encoding="cp1251").splitlines()[1:] if path.exists() else []
        if not lines:
            print("warning: %s missing (RIHMI-WDC letter, not in git); Minsk is read without it" % path.name,
                  file=sys.stderr)
    else:
        paths = sorted((RAW / "rihmi").glob("snow-daily-*.zip"))
        with zipfile.ZipFile(paths[-1]) as zf:
            name = [n for n in zf.namelist() if n.startswith("wr")][0]
            lines = zf.read(name).decode("cp1251").splitlines()
    if True:
        for line in lines:
            p = [x.strip() for x in line.split(";")]
            if len(p) != 9 or p[0] != idx or p[2] != "1" or p[3] != "1":
                continue
            h, s, q1, q2, q3 = p[4], p[5], p[6], p[7], p[8]
            if h in ("", "9999") or q1 == "9" or q2 != "0" or q3 != "0":
                continue
            detail = "H=%s S=%s Q1=%s" % (h, s, q1)
            if q1 == "1":
                out[int(p[1])] = ("absent", detail, "")
            elif q1 in ("2", "3") or int(h) >= 1 or s not in ("0", ""):
                out[int(p[1])] = ("snow", detail, "")
            else:
                out[int(p[1])] = ("absent", detail, "")
    return out


def ecad(staid):
    out = {}
    if not staid:
        return out
    path = RAW / "ecad" / ("SD_STAID%06d.txt" % int(staid))
    for line in path.read_text(encoding="latin-1").splitlines():
        p = [x.strip() for x in line.split(",")]
        if len(p) != 5 or not p[2].isdigit() or len(p[2]) != 8 or p[2][4:] != "0101":
            continue
        if p[4] != "0" or p[3] == "-9999" or int(p[1]) >= 900000:
            continue
        d = int(p[3])
        out[int(p[2][:4])] = ("snow" if d >= 1 else "absent", "SD=%d cm (SOUID %s)" % (d, p[1]),
                              "" if d >= 1 else "depth only")
    return out


def synop(wmos):
    og = {}
    for r in csv.DictReader((RES / "ogimet-0101.csv").open(encoding="utf-8")):
        og[(r["wmo"], int(r["year"]) + 1)] = r  # file year = night; key here = year of 1 January
    out = {}
    for y in range(1990, 2030):
        for w in wmos:
            r = og.get((w, y))
            if not r or r["state"] == "unknown":
                continue
            g = r["group"]
            if g.startswith("3"):
                out[y] = ("absent", "%s %02d UTC group %s" % (w, int(r["hour"]), g), "")
            elif g.startswith("4"):
                out[y] = ("snow", "%s %02d UTC group %s" % (w, int(r["hour"]), g), "")
            break
    return out


def side(city):
    """ERA5-Land and IMS on 1 January, and the Part A depth (threshold 1)."""
    era, ims = {}, {}
    for r in csv.DictReader((ROOT / "data" / "jan1" / "snow-dates.csv").open(encoding="utf-8")):
        if r["city"] != city or r["status"] != "value":
            continue
        y = int(r["date"][:4])
        if r["source"] == "era5_land":
            era[y] = "absent" if float(r["depth_cm"]) == 0 else "snow"
        elif r["source"] == "ims":
            ims[y] = "snow" if r["cover"] == "1" else "absent"
    parta = {}
    for r in csv.DictReader((RES / "merged.csv").open(encoding="utf-8")):
        if r["city"] == city and r["threshold"] == "1" and r["source"]:
            parta[int(r["year"]) + 1] = (float(r["depth_cm"]), r["source"])
    return era, ims, parta


def reading(city):
    h, ri, e, s, le = CITIES[city]
    srcs = [("hsdsd", hsdsd(h)), ("rihmi", rihmi(ri)), ("rihmi_letter", rihmi(le, letter=True)),
            ("ecad", ecad(e)), ("synop", synop(s))]
    out = {}
    for y in range(1950, 2027):
        for name, d in srcs:
            if y in d:
                out[y] = (name,) + d[y]
                break
    return out, dict(srcs)


def main():
    rows, quotes = [], []
    read_m, by_src = reading("Minsk")
    era, ims, parta = side("Minsk")
    for y in range(FIRST, LAST + 1):
        bh = "absent" if y in BELHYDROMET_MINSK else "snow"
        src, state, detail, mark = read_m.get(y, ("", "unknown", "", ""))
        agree = "" if state == "unknown" else ("yes" if state == bh else "no")
        pa = parta.get(y)
        others = "; ".join("%s: %s %s" % (n, d[y][0], d[y][1]) for n, d in by_src.items()
                           if y in d and n != src)
        rows.append([y, y - 1, bh, state, src, detail, mark, agree,
                     "" if pa is None else pa[0], "" if pa is None else pa[1],
                     era.get(y, ""), ims.get(y, ""), others])
    RES.mkdir(parents=True, exist_ok=True)
    with (RES / "belhydromet-minsk.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["year_1_january", "night", "belhydromet", "ours_part_b", "source", "detail", "mark",
                    "agree", "part_a_depth_cm", "part_a_source", "era5land", "ims", "other_sources"])
        w.writerows(rows)
    known = [r for r in rows if r[7]]
    dis = [r for r in known if r[7] == "no"]
    strict = [r for r in known if r[6] != "depth only"]
    print("Minsk 1 January %d-%d: %d years, known %d, agree %d, disagree %d, unknown %d" % (
        FIRST, LAST, len(rows), len(known), len(known) - len(dis), len(dis), len(rows) - len(known)))
    print("  without 'depth only' rows: known %d, agree %d" % (
        len(strict), sum(r[7] == "yes" for r in strict)))
    for r in dis:
        print("  disagree", r[0], "Belhydromet", r[2], "ours", r[3], r[4], r[5], r[6], "|", r[12])
    print("  unknown:", " ".join(str(r[0]) for r in rows if not r[7]))

    # quote 1: more than 15 cm in Minsk on 1 January: Part A station series, else the SYNOP tier depth
    for r in csv.DictReader((RES / "ogimet-0101.csv").open(encoding="utf-8")):
        y = int(r["year"]) + 1
        if r["wmo"] == "26850" and y not in parta and r["state"] in ("white", "green", "patchy") \
                and r["depth_cm"] != "":
            parta[y] = (float(r["depth_cm"]), "synop")
    ys = sorted(parta)
    big = [y for y in ys if parta[y][0] > 15]
    for lo, hi in ((min(ys), max(ys)), (FIRST, LAST)):
        k = [y for y in ys if lo <= y <= hi]
        b = [y for y in k if parta[y][0] > 15]
        quotes.append(["Minsk", "more than 15 cm about once in 4 years (S11; once in 3-4 years in S10)",
                       "%d-%d" % (lo, hi), len(b), len(k), round(len(b) / len(k), 3) if k else "",
                       " ".join(map(str, b))])
    k = [y for y in ys if 2012 <= y <= LAST]
    quotes.append(["Minsk", "not more than 15 cm since 2012 (S11)", "2012-%d" % LAST, len([y for y in k if parta[y][0] > 15]),
                   len(k), "", " ".join("%d:%g" % (y, parta[y][0]) for y in k)])
    print("Minsk > 15 cm on 1 January:", len(big), "of", len(ys), "known years", big)
    print("  2012-%d known:" % LAST, " ".join("%d:%g" % (y, parta[y][0]) for y in k))
    # quote 2: regional odds, read through one city each, Part B
    for city, (region, text, lo, hi) in REGION.items():
        rd = read_m if city == "Minsk" else reading(city)[0]
        k = [y for y in range(FIRST, LAST + 1) if y in rd]
        a = [y for y in k if rd[y][1] == "absent"]
        k2 = [y for y in k if rd[y][3] != "depth only"]
        a2 = [y for y in k2 if rd[y][1] == "absent"]
        quotes.append([city, "%s: snowless New Year %s (S11, region read through one city)" % (region, text),
                       "%d-%d" % (FIRST, LAST), len(a), len(k), round(len(a) / len(k), 3) if k else "",
                       " ".join(map(str, a))])
        print("%-8s %-15s snowless %d of %d known (%.2f; Belhydromet %.2f-%.2f); without depth-only %d of %d" % (
            city, region, len(a), len(k), len(a) / len(k) if k else 0, lo, hi, len(a2), len(k2)))
    with (RES / "belhydromet-quotes.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["city", "statement", "years", "count", "known_years", "share", "years_listed"])
        w.writerows(quotes)


if __name__ == "__main__":
    main()
