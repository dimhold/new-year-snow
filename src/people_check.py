"""Check published statements about holiday snow against our series
(CRITERIA.md, section "after the topic was closed", part A).

Reads results/year-city.csv (31 December), data/snow-dates.csv (Moscow
1 January) and the raw ECA&D blend files for 24-26 December (national
pieces only, quality flag 0; GTS pieces are not used, as in the merge).
Writes results/people-check.csv: one row per statement and test.

With NYS_DAY=0101 (CRITERIA.md, section of 2026-12-17, part C) the New Year
statements are tested on 1 January (results/jan1/year-city.csv) and written to
results/jan1/people-check.csv; the Christmas statements are left out.

Usage: python -I src/people_check.py
"""
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from day import DATA, JAN1, RES  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw" / "ecad"
OUT = RES / "people-check.csv"
DAY = "1 Jan" if JAN1 else "31 Dec"

YC = list(csv.DictReader((RES / "year-city.csv").open(encoding="utf-8")))
ECAD = {"Riga": 446, "Tallinn": 11363, "Warsaw": 209, "Vilnius": 202}


def col(city, field, y0=0, y1=9999):
    """{year: 0/1} of a year-city column, known years only."""
    return {int(r["year"]): int(r[field]) for r in YC
            if r["city"] == city and r[field] != "" and y0 <= int(r["year"]) <= y1}


def ecad_day(staid, month, day):
    """{year: depth cm} from the national pieces of an ECA&D blend, flag 0."""
    out = {}
    for line in (RAW / ("SD_STAID%06d.txt" % staid)).read_text(encoding="latin-1").splitlines():
        p = [x.strip() for x in line.split(",")]
        if len(p) != 5 or not p[2].isdigit() or len(p[2]) != 8:
            continue
        if int(p[1]) >= 900000 or p[4] != "0" or p[3] == "-9999":
            continue
        if int(p[2][4:6]) == month and int(p[2][6:]) == day:
            out[int(p[2][:4])] = int(p[3])
    return out


def share(d):
    n = len(d)
    w = sum(d.values())
    return w, n, (round(w / n, 2) if n else "")


def last(d, k=30):
    ys = sorted(d)[-k:]
    return {y: d[y] for y in ys}


ROWS = []


def add(statement, source, place, test, ours, verdict, note=""):
    ROWS.append(dict(statement=statement, source=source, place=place, test=test,
                     ours=ours, verdict=verdict, note=note))


def fmt(d):
    w, n, s = share(d)
    return "%d of %d white (%s)%s" % (w, n, s, (", %d-%d" % (min(d), max(d))) if d else "")


def main():
    # --- Moscow ---------------------------------------------------------
    m = col("Moscow", "station_white")
    green = sorted(y for y, v in m.items() if v == 0)
    add("only one New Year without snow in 90 years, 2017", "S03 Central UGMS (mentoday.ru 2026)",
        "Moscow", "green years on %s, all known years" % DAY,
        "green: %s; %d known years %d-%d" % (green, len(m), min(m), max(m)),
        "match" if green == [2017] else "partly", "1951 is green in our series (see note in text)")
    jan1 = {}
    for r in csv.DictReader((DATA / "snow-dates.csv").open(encoding="utf-8")):
        if r["city"] == "Moscow" and r["date"][5:] == "01-01" and r["depth_cm"] != "":
            jan1.setdefault(int(r["date"][:4]), {})[r["source"]] = float(r["depth_cm"])
    for y, said in ((2008, 2), (2014, 3), (2016, 3), (2018, 0), (2020, 1)):
        v = jan1.get(y, {})
        add("1 Jan %d: %s cm" % (y, said), "Vilfand via Izvestia 2020; lenta.ru 2025 (S02)", "Moscow",
            "1 January depth by source", "; ".join("%s %g" % kv for kv in sorted(v.items())) or "no value",
            "match" if v and any(abs(x - said) <= 2 for x in v.values()) else "no match / no value")

    # --- Belarus, Belhydromet via neg.by ---------------------------------
    mn = col("Minsk", "station_white")
    for label, d in (("all known years", mn), ("last 30 known years", last(mn))):
        add("centre: a New Year without snow once in 4-5 years (white 75-80%)", "neg.by 2025, 'experts'",
            "Minsk (centre)", "station %s, " % DAY + label, fmt(d), "")
    br = col("Brest", "station_white")
    for label, d in (("all known years", br), ("last 30 known years", last(br))):
        add("south: every second New Year without snow (white 50%)", "neg.by 2025, 'experts'",
            "Brest (south-west)", "station %s, " % DAY + label, fmt(d), "")
    for city, said in (("Gomel", "south: white 50%"), ("Vitebsk", "north: once in 8 years green (white 87.5%)"),
                       ("Minsk", "centre: white 75-80%"), ("Brest", "south: white 50%")):
        for field in ("era5land_white", "ims_white"):
            d = col(city, field, 1991, 2025) if field == "era5land_white" else col(city, field)
            add(said, "neg.by 2025, 'experts'", city, "%s %s, %d-%d" % (field, DAY, min(d), max(d)), fmt(d),
                "", "ERA5-Land overestimates white (C11)" if field.startswith("era5") else "satellite, 00 UTC")
    # charter97 labels each entry by the New Year it begins: "2024" is the night 31.12.2023
    e, i = col("Minsk", "era5land_white").get(2023), col("Minsk", "ims_white").get(2023)
    add("Minsk, New Year 2024: celebrated without snow cover", "charter97 2026 (Belhydromet archive)", "Minsk",
        ("night 2023 (%s): station / ERA5-Land / IMS" % DAY) if JAN1 else "31 Dec 2023: station / ERA5-Land / IMS", "station none; ERA5-Land %s; IMS %s" % (e, i),
        "match" if e == 0 and i == 0 else "partly")

    # --- Kaliningrad, public weather channel via newkaliningrad.ru 2024 --
    said = {2005, 2007, 2010, 2011, 2014, 2017, 2021}  # snow cover on 31 Dec, 2004-2023
    for field in ("station_white", "era5land_white", "ims_white"):
        d = col("Kaliningrad", field, 2004, 2023)
        agree = sum(int(y in said) == v for y, v in d.items())
        miss = sorted(y for y, v in d.items() if int(y in said) != v)
        add("snow cover on 31 Dec in 2005, 2007, 2010, 2011, 2014, 2017, 2021 only (2004-2023)",
            "weather channel 'Погода и метеоявления' via newkaliningrad.ru 2024", "Kaliningrad",
            "%s %s 2004-2023" % (field, DAY), "agree %d of %d; differ: %s" % (agree, len(d), miss), "",
            "channel's station not named; 'cover' threshold not given")

    # --- Lithuania, LRT --------------------------------------------------
    for field in ("station_white", "era5land_white", "ims_white"):
        d = col("Vilnius", field, 2005, 2024)
        add("Vilnius: winter holidays snowless in 11 of the past 20 years", "LRT 2025", "Vilnius",
            "%s %s 2005-2024" % (field, DAY), "green %d of %d known" % (len(d) - sum(d.values()), len(d)), "",
            "'winter holidays' not defined")

    if JAN1:
        return write()

    # --- Latvia, LCEGM via bb.lv: Christmas ------------------------------
    riga = {dd: ecad_day(ECAD["Riga"], 12, dd) for dd in (24, 25, 26)}
    ys = sorted(set(riga[24]) & set(riga[25]) & set(riga[26]))
    xmas = {y: int(max(riga[d][y] for d in (24, 25, 26)) >= 1) for y in ys}
    for y in (1951, 1960, 1974, 2006, 2013, 2015, 2016, 2019):
        v = [riga[d].get(y) for d in (24, 25, 26)]
        add("no snow anywhere in Latvia at Christmas %d" % y, "LCEGM via bb.lv 2025", "Riga",
            "ECA&D 24/25/26 Dec depth", "%s" % v,
            "match" if all(x == 0 for x in v if x is not None) and any(x is not None for x in v) else
            ("no value" if all(x is None for x in v) else "no match"))
    for (a, b), said in (((1961, 1990), "77%"), ((1991, 2020), "63%")):
        d = {y: v for y, v in xmas.items() if a <= y <= b}
        add("white Christmas in %s of years %d-%d (country average)" % (said, a, b), "LCEGM via bb.lv 2025",
            "Riga", "ECA&D: >=1 cm on any of 24-26 Dec", fmt(d), "", "country average vs one coastal city")

    # --- Estonia, Postimees: Christmas Eve, Tallinn ----------------------
    t24 = ecad_day(ECAD["Tallinn"], 12, 24)
    d = {y: int(v >= 1) for y, v in t24.items() if 1966 <= y <= 2015}
    add("Tallinn: snow on Christmas Eve in about half of the last 50 years", "Estonian Weather Service via Postimees 2016",
        "Tallinn", "ECA&D 24 Dec, 1966-2015", fmt(d), "")

    # --- Poland, OKO.press: Christmas 2001, 2002, 2010, 2021 --------------
    w24 = ecad_day(ECAD["Warsaw"], 12, 24)
    d = {y: int(v >= 1) for y, v in w24.items() if 2000 <= y <= 2021}
    add("white Christmas in 2001, 2002, 2010, 2021 only (Gdansk, Krakow, Poznan, Lublin, Lodz)",
        "IMGW via OKO.press 2025", "Warsaw (not in their list)", "ECA&D 24 Dec 2000-2021, white years",
        "white: %s" % sorted(y for y, v in d.items() if v), "", "different cities")
    d = {y: int(v >= 1) for y, v in w24.items() if 1971 <= y <= 2021}
    add("white Christmas about once a decade, 1971-2021", "IMGW via OKO.press 2025", "Warsaw (not in their list)",
        "ECA&D 24 Dec 1971-2021", fmt(d), "", "different cities")
    write()


def write():
    with OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(ROWS[0]))
        w.writeheader()
        w.writerows(ROWS)


if __name__ == "__main__":
    main()
