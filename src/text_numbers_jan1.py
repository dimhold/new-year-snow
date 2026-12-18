"""Every number quoted in the 1 January section, read back from results/jan1/.

Writes results/jan1/text-numbers.csv (claim, key, value), the 1 January
counterpart of src/text_numbers.py, so that the 31 December file stays as it
was. Run after the NYS_DAY=0101 chain and src/new_year_night.py.

Usage: python -I src/text_numbers_jan1.py
"""
import csv
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
J = ROOT / "results" / "jan1"


def read(name):
    return list(csv.DictReader((J / name).open(encoding="utf-8")))


def main():
    out = []

    def put(claim, key, value):
        out.append([claim, key, value])

    # C54 both mornings, station series
    dv = read("dec31-vs-jan1.csv")
    for t in ("1", "10"):
        rows = [r for r in dv if r["depth_cm"] == t]
        s = {k: sum(int(r[k]) for r in rows) for k in ("both_known", "white_white", "white_then_green",
                                                        "green_then_white", "green_green")}
        put("C54", t + " cm: both known; white-white; white-green; green-white; green-green",
            "%(both_known)d; %(white_white)d; %(white_then_green)d; %(green_then_white)d; %(green_green)d" % s)
    for c in ("Kaliningrad", "Rostov-on-Don"):
        r = [x for x in dv if x["depth_cm"] == "1" and x["city"] == c][0]
        put("C68", c + " known years 31 Dec / 1 Jan", "%s / %s" % (r["known_31dec"], r["known_1jan"]))
    r = [x for x in dv if x["depth_cm"] == "1" and x["city"] == "Tallinn"][0]
    put("C55", "Tallinn white then green; green then white", "%s; %s" % (r["white_then_green"], r["green_then_white"]))

    # C55-C57 conclusions of the article on 1 January
    con = read("conclusions.csv")
    g = [r for r in con if r["check"] == "group"]
    put("C55", "cities in the same group on both mornings", "%d of %d" % (sum(r["changed"] == "no" for r in g), len(g)))
    for r in g:
        if r["changed"] == "yes" or r["city"] in ("Kazan", "Yekaterinburg", "Nizhny Novgorod", "Astana"):
            put("C55", r["city"] + " group 31 Dec -> 1 Jan", "%s -> %s" % (r["31_december"], r["1_january"]))
    for chk in ("normal", "normal 2 cm", "normal 10 cm"):
        for r in con:
            if r["check"] == chk:
                put("C56", "%s %s 1 Jan" % (chk, r["city"]), r["1_january"])
    for r in con:
        if r["check"] in ("normal", "normal 10 cm") and r["city"] in ("Brest", "Tallinn", "Voronezh"):
            put("C56", "%s %s 31 Dec" % (r["check"], r["city"]), r["31_december"])
    mj = [r for r in read("merged.csv") if r["threshold"] == "1" and r["source"]]
    for c in ("Brest", "Warsaw"):
        r = [x for x in mj if x["city"] == c and x["year"] == "2025"][0]
        put("C57", c + " night 2025 (1 January 2026)", "%s cm, white %s" % (r["depth_cm"], r["white"]))
    for r in con:
        if r["check"] == "green run" and r["city"] in ("Brest", "Warsaw", "Vienna", "Kaliningrad", "Tallinn"):
            put("C57", r["city"] + " longest green run 31 Dec / 1 Jan", "%s / %s" % (r["31_december"], r["1_january"]))

    # C58-C60 Belhydromet
    bm = read("belhydromet-minsk.csv")
    known = [r for r in bm if r["ours_part_b"] != "unknown"]
    put("C58", "Minsk 1 Jan 1975-2025: years; read; agree; disagree; unknown", "%d; %d; %d; %d; %d" % (
        len(bm), len(known), sum(r["agree"] == "yes" for r in known), sum(r["agree"] == "no" for r in known),
        len(bm) - len(known)))
    put("C58", "disagree", "; ".join("%s (night %s) Belhydromet %s, ours %s %s %s" % (
        r["year_1_january"], r["night"], r["belhydromet"], r["ours_part_b"], r["source"], r["detail"])
        for r in known if r["agree"] == "no"))
    nod = [r for r in known if r["mark"] != "depth only"]
    put("C58", "without depth-only years: read; agree", "%d; %d" % (len(nod), sum(r["agree"] == "yes" for r in nod)))
    put("C58", "unknown years (1 January)", " ".join(r["year_1_january"] for r in bm if r["ours_part_b"] == "unknown"))
    for r in read("belhydromet-quotes.csv"):
        put("C59", "%s %s %s" % (r["city"], r["statement"][:40], r["years"]),
            "%s of %s; %s" % (r["count"], r["known_years"], r["years_listed"]))
    sy = [r for r in read("belarus-synop.csv") if r["city"] == "Minsk" and 2000 <= int(r["year"]) <= 2024]
    silent = [str(int(r["year"]) + 1) for r in sy if r["synop_state"] == "silent"]
    listed = {r["year_1_january"] for r in bm if r["belhydromet"] == "absent" and int(r["year_1_january"]) >= 2001}
    put("C60", "Minsk SYNOP silent on 1 Jan 2001-2025 (year of 1 Jan); Belhydromet list 2001-2025",
        "%s; %s" % (" ".join(silent), " ".join(sorted(listed))))
    put("C60", "Minsk SYNOP 1 Jan 2001-2025 white; silent", "%d; %d" % (
        sum(r["synop_state"] == "white" for r in sy), len(silent)))

    # C61, C62 photos and news of the night
    ia = {(r["label_set"], r["series"], r["scope"], r["group"]): r for r in read("indirect-agreement.csv")}
    for ls in ("all items", "items of 1 January"):
        r = ia[(ls, "station_white", "no service", "cities with a station value")]
        put("C61", ls + " vs station: labels; agree; disagreements", "%s; %s; %s" % (
            r["white_green_labels"], r["agree"], r["disagreements"]))
    r = ia[("all items", "synop_white", "no service", "all city-years")]
    put("C62", "photos vs SYNOP: labels; agree; photo green report snow; reverse", "%s; %s; %s; %s" % (
        r["white_green_labels"], r["agree"], r["green_label_series_white"], r["white_label_series_green"]))
    for s in ("era5land_white", "ims_white"):
        r = ia[("all items", s, "no service", "without a station value or a SYNOP answer")]
        put("C62", s + " vs photos without station or SYNOP: labels; photo green series white; reverse",
            "%s; %s; %s" % (r["white_green_labels"], r["green_label_series_white"], r["white_label_series_green"]))

    # C63 people's statements
    for r in read("people-check.csv"):
        if r["place"].startswith(("Moscow", "Minsk (centre)", "Brest (south", "Kaliningrad", "Vilnius")):
            put("C63", "%s | %s" % (r["place"], r["test"]), "%s %s" % (r["ours"], r["verdict"]))

    # C64 ISD/GSOD
    for r in read("isd-calibration.csv"):
        put("C64", r["what"] + ": " + r["group"], "n %s; agree or white %s; %s" % (r["n"], r["agree_or_white"],
                                                                                    r["list"] if r["what"] == "open" else ""))

    # C65 forums and service reviews posted on 1 January
    fr = [r for r in csv.DictReader(l for l in (ROOT / "data" / "forum-review-items.csv").open(encoding="utf-8")
                                    if not l.startswith("#"))]
    days = Counter(r["post_time"][:5] for r in fr)
    put("C65", "forum and review items; post days", "%d; %s" % (
        len(fr), " ".join("%s:%d" % kv for kv in sorted(days.items()))))

    # C66, C67 snow gone overnight
    go = read("snow-gone-overnight.csv")
    for t in ("1", "10"):
        rows = [r for r in go if r["threshold_cm"] == t]
        v = Counter(r["verdict"] for r in rows)
        put("C66" if t == "1" else "C67", t + " cm gone overnight: nights; confirmed; doubtful; series only",
            "%d; %d; %d; %d" % (len(rows), v["confirmed"], v["doubtful"], v["series only"]))
        wx = [r for r in rows if r["tmax_31dec"] or r["isd_night_max_temp"]]
        put("C66" if t == "1" else "C67", t + " cm: nights with weather; thaw among them",
            "%d; %d" % (len(wx), sum(r["thaw"] == "1" for r in wx)))
        put("C66" if t == "1" else "C67", t + " cm list (verdict)", "; ".join(
            "%s %s %s->%s (%s)" % (r["city"], r["year"], r["depth_31dec"], r["depth_1jan"], r["verdict"]) for r in rows))
        if t == "1":
            put("C66", "depth on 31 Dec 1 to 4 cm", "%d of %d" % (
                sum(1 <= float(r["depth_31dec"]) <= 4 for r in rows), len(rows)))
            put("C66", "one-night snow", " ".join("%s %s" % (r["city"], r["year"]) for r in rows
                                                  if r["one_night_snow"] == "1"))
            put("C66", "no weather", " ".join("%s %s" % (r["city"], r["year"]) for r in rows if r not in wx))
            nights = Counter(r["year"] for r in rows)
            put("C66", "nights with 2 or more cities", "; ".join(
                "%s: %s" % (y, " ".join(r["city"] for r in rows if r["year"] == y))
                for y in sorted(nights) if nights[y] > 1))
            for c, y in (("Kaliningrad", "1964"), ("Warsaw", "2017"), ("Brest", "2017"), ("Kaliningrad", "2017"),
                         ("Kaliningrad", "2014"), ("Rostov-on-Don", "2014")):
                r = [x for x in rows if x["city"] == c and x["year"] == y][0]
                put("C66", "%s %s: cm; TMAX 31/1; PRCP 31/1; ISD night max, rain; ERA5" % (c, y),
                    "%s->%s; %s/%s; %s/%s; %s, %s; %s" % (r["depth_31dec"], r["depth_1jan"], r["tmax_31dec"],
                                                           r["tmax_1jan"], r["prcp_31dec"], r["prcp_1jan"],
                                                           r["isd_night_max_temp"], r["isd_night_rain"],
                                                           r["era5land_31dec_1jan"]))
        else:
            drop = sorted(float(r["depth_31dec"]) - float(r["depth_1jan"]) for r in rows)
            put("C67", "10 cm: drop of 1-3 cm; median drop", "%d of %d; %s" % (
                sum(d <= 3 for d in drop), len(drop), drop[len(drop) // 2] if len(drop) % 2 else
                (drop[len(drop) // 2 - 1] + drop[len(drop) // 2]) / 2))
    ar = read("snow-arrived-overnight.csv")
    for t in ("1", "10"):
        put("C54", t + " cm arrived overnight (list file)", sum(r["threshold_cm"] == t for r in ar))

    # C68 RIHMI-WDC letter for 1 January (src/rihmi_letter.py with NYS_DAY=0101)
    for r in read("rihmi-letter-summary.csv"):
        put("C68", "letter %s: rows; valid; overlap; agree; open; answered; white; detail; vs ERA5; vs IMS; vs photo; unanswered"
            % r["city"], "; ".join(r[k] for k in ("rows", "valid", "overlap", "agree", "open_in_file", "open_answered",
                                                   "open_white", "open_detail", "open_vs_era5land_white",
                                                   "open_vs_ims_white", "open_vs_photo", "open_unanswered")))
    mj = [r for r in read("merged.csv") if r["threshold"] == "1" and r["source"]]
    for c in ("Kaliningrad", "Rostov-on-Don"):
        put("C68", c + " 1 Jan years from the letter", " ".join(
            r["year"] for r in mj if r["city"] == c and r["source"] == "rihmi_letter"))

    # after the science review 04 (M1-M4, m4)
    k = [r for r in mj if r["city"] == "Kaliningrad" and 1991 <= int(r["year"]) <= 2020]
    for lab, sel in (("letter", [r for r in k if r["source"] == "rihmi_letter"]),
                     ("other sources", [r for r in k if r["source"] != "rihmi_letter"])):
        put("C57", "Kaliningrad 1 Jan 1991-2020 from %s: years; white" % lab,
            "%d; %d" % (len(sel), sum(r["white"] == "1" for r in sel)))
    ks = [r for r in read("synop-cities.csv") if r["city"] == "Kaliningrad" and 2011 <= int(r["year"]) <= 2024]
    put("C57", "Kaliningrad SYNOP on 1 January of nights 2011-2024", " ".join(
        "%s %d" % (k, v) for k, v in sorted(Counter(r["synop_state"] for r in ks).items())))
    # unrounded per-city chance (review 04, round 2, B5): analyze.p_run on the 1 January series
    sys.path.insert(0, str(ROOT / "src"))
    from analyze import p_run  # noqa: E402
    runs = {r["city"]: int(r["longest_green_run"]) for r in read("green-runs.csv")}
    for c in ("Kaliningrad", "Brest"):
        v = [r for r in mj if r["city"] == c]
        q = sum(r["white"] == "0" for r in v) / len(v)
        pc = p_run(len(v), runs[c], q)
        put("C57", "chance that at least 1 of 36 city mornings has a run as unlikely as %s's (per city %.5f)"
            % (c, pc), "%.2f" % (1 - (1 - pc) ** 36))
    tab = Counter((r["belhydromet"], r["ours_part_b"], r["mark"] == "depth only") for r in bm)
    put("C58", "listed absent: ours absent with cover state; absent depth only; snow; unknown", "%d; %d; %d; %d" % (
        tab[("absent", "absent", False)], tab[("absent", "absent", True)], tab[("absent", "snow", False)],
        tab[("absent", "unknown", False)]))
    put("C58", "not listed: ours snow; absent; unknown", "%d; %d; %d" % (
        sum(v for (b_, o, d), v in tab.items() if b_ == "snow" and o == "snow"),
        sum(v for (b_, o, d), v in tab.items() if b_ == "snow" and o == "absent"),
        sum(v for (b_, o, d), v in tab.items() if b_ == "snow" and o == "unknown")))
    for r in read("thaw-base-rate.csv"):
        put("C66", "thaw base rate %s %s: city years with weather; thaw" % (r["mornings"], r["cities"]),
            "%s; %s" % (r["city_years_with_weather"], r["thaw"]))
    go2 = read("snow-gone-overnight.csv")
    put("C66", "thaw only by TMAX of 1 January (1 cm)", " ".join(
        "%s %s" % (r["city"], r["year"]) for r in go2 if r["threshold_cm"] == "1" and r["thaw"] == "1"
        and r["thaw_without_tmax_1jan"] == "0"))
    for t in ("1", "10"):
        rows = [r for r in ar if r["threshold_cm"] == t]
        put("C54", t + " cm arrived: total; doubtful (another record white on 31 Dec); list", "%d; %d; %s" % (
            len(rows), sum(r["verdict"] == "doubtful" for r in rows),
            " ".join("%s %s" % (r["city"], r["year"]) for r in rows if r["verdict"] == "doubtful")))
        rows = [r for r in go2 if r["threshold_cm"] == t]
        put("C54", t + " cm gone: total; not doubtful", "%d; %d" % (len(rows), sum(r["verdict"] != "doubtful" for r in rows)))
    ta = [r for r in ar if r["threshold_cm"] == "1" and r["city"] == "Tallinn" and 1991 <= int(r["year"]) <= 2020]
    put("C56", "Tallinn 1991-2020 green on 31 Dec, white on 1 Jan: years (depth on 1 Jan)", " ".join(
        "%s (%s)" % (r["year"], r["depth_1jan"]) for r in ta))
    for r in read("ghcn-validation.csv"):
        if r["threshold"] == "1" and r["city"] in ("Brest", "Warsaw"):
            put("C69", "GHCN validation on 1 January " + r["city"], "%s; agreement %s" % (r["own_validation"],
                                                                                        r.get("agreement", "")))

    # C69 SYNOP on 1 January
    cal = read("ogimet-calibration.csv")
    g4 = [r for r in cal if r["group"].startswith("4") and r["synop_state"] in ("white", "green", "patchy")]
    put("C69", "calibration, group 4 present: city-years; agree", "%d; %d" % (
        len(g4), sum((float(r["national_cm"]) >= 1) == (r["synop_state"] == "white") for r in g4)))
    sil = [r for r in cal if r["report_06"] == "1" and not r["group"].startswith("4")]
    put("C69", "calibration, 06 report without group 4: city-years; national below 1 cm", "%d; %d" % (
        len(sil), sum(float(r["national_cm"]) < 1 for r in sil)))
    ov = read("synop-overlap.csv")
    g4n = [r for r in ov if r["check"] == "group4"]
    put("C69", "new overlap: city-years; agree", "%d; %d" % (
        len(g4n), sum((float(r["national_cm"]) >= 1) == (r["synop_state"] == "white") for r in g4n)))
    cs = [r for r in ov if r["check"] == "cis_silent"]
    put("C69", "CIS silent 06 reports: city-years; national below 1 cm; silent with snow", "%d; %d; %s" % (
        len(cs), sum(float(r["national_cm"]) < 1 for r in cs), " ".join(
            "%s %s %s cm" % (r["city"], r["year"], r["national_cm"]) for r in cs if float(r["national_cm"]) >= 1)))
    sc = read("synop-cities.csv")
    for c in ("Minsk", "Vitebsk", "Mogilev", "Gomel", "Grodno"):
        rows = [r for r in read("belarus-synop.csv") if r["city"] == c]
        put("C69", c + " 1 Jan 2000-2025 by report", " ".join("%s %d" % (k, v) for k, v in
                                                            sorted(Counter(r["synop_state"] for r in rows).items())))
    put("C69", "synop-cities rows", len(sc))

    out.sort()
    with (J / "text-numbers.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["claim", "key", "value"])
        w.writerows(out)
    for row in out:
        print(" | ".join(map(str, row)))


if __name__ == "__main__":
    main()
