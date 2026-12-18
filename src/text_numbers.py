"""Every number quoted in paper/new-year-snow.md, read back from results/.

Writes results/text-numbers.csv (claim, key, value). The text and CLAIMS.md
are checked against this file before each commit of the text, so a number
from an older run cannot survive a rerun.

Usage: python -I src/text_numbers.py
"""
import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RES = ROOT / "results"


def read(name):
    return list(csv.DictReader((RES / name).open(encoding="utf-8")))


def pts(x):
    return round(100 * float(x))


def main():
    out = []

    def put(claim, key, value):
        out.append([claim, key, value])

    merged = [r for r in read("merged.csv") if r["threshold"] == "1" and r["source"]]
    by = defaultdict(list)
    for r in merged:
        by[r["city"]].append(r)
    for c in ("Kazan", "Yekaterinburg", "Nizhny Novgorod", "Moscow", "Astana"):
        v = by[c]
        put("C03/C04", c + " white/known 1950-2025",
            "%d/%d" % (sum(int(r["white"]) for r in v), len(v)))
        put("C03/C04", c + " green years", " ".join(r["year"] for r in v if r["white"] == "0"))

    val = [r for r in read("ghcn-validation.csv") if r["threshold"] == "1"]
    tested = [r for r in val if int(r["n"]) > 0]
    put("C01", "GHCN stations tested / passed", "%d / %d" % (len(tested), sum(r["own_validation"] == "pass" for r in tested)))
    fz = [float(r["false_zero_share"]) for r in tested if r["own_validation"] == "fail" and r["false_zero_share"]]
    put("C02", "failing stations with a white year; false zero range", "%d; %d%% to %d%%" % (len(fz), round(100 * min(fz)), round(100 * max(fz))))

    norm = {(r["series"], r["city"]): r for r in read("normals.csv") if r["threshold"] == "1"}
    for series in ("stations", "stations_2cm", "stations_without_zero_winter_rule"):
        rows = [r for (s, c), r in norm.items() if s == series and r["difference"]]
        d = [float(r["difference"]) for r in rows]
        put("C05", series + " cities compared; down/same/up",
            "%d; %d/%d/%d" % (len(rows), sum(x < 0 for x in d), sum(x == 0 for x in d), sum(x > 0 for x in d)))
        put("C05", series + " smallest raw Fisher p; smallest Holm p",
            "%s; %s" % (min(float(r["fisher_p"]) for r in rows), min(float(r["holm_p"]) for r in rows)))
    for c in ("Kaliningrad", "Tallinn", "Saint Petersburg", "Warsaw", "Brest", "Moscow", "Voronezh",
              "Nizhny Novgorod"):
        r = norm[("stations", c)]
        put("C06/C07", c + " normals",
            "%s of %s -> %s of %s; %+d points (%+d to %+d)" % (r["white_1961_1990"], r["known_1961_1990"],
                                                             r["white_1991_2020"], r["known_1991_2020"],
                                                             pts(r["difference"]), pts(r["newcombe_low"]),
                                                             pts(r["newcombe_high"])))
    r = norm[("stations", "Kaliningrad")]
    put("C05", "Kaliningrad interval high end (points, 2 decimals); Fisher p; Holm p", "%.2f; %s; %s" % (
        100 * float(r["newcombe_high"]), r["fisher_p"], r["holm_p"]))
    r = norm[("stations_2cm", "Kaliningrad")]
    put("C25", "Kaliningrad at 2 cm", "%s of %s -> %s of 30; %+d points; Holm p %s" % (
        r["white_1961_1990"], r["known_1961_1990"], r["white_1991_2020"], pts(r["difference"]), r["holm_p"]))
    r = norm[("stations_without_zero_winter_rule", "Nizhny Novgorod")]
    put("C17", "Nizhny Novgorod without corrections", "%s of %s -> %s of %s" % (
        r["white_1961_1990"], r["known_1961_1990"], r["white_1991_2020"], r["known_1991_2020"]))
    r = norm[("stations_2cm", "Saint Petersburg")]
    put("C25", "Saint Petersburg at 2 cm", "%s of 30 -> %s of 30; %+d points (%+d to %+d)" % (
        r["white_1961_1990"], r["white_1991_2020"], pts(r["difference"]), pts(r["newcombe_low"]), pts(r["newcombe_high"])))
    r = norm[("stations_2cm", "Warsaw")]
    put("C25", "Warsaw at 2 cm", "%s of 30 -> %s of 30; %+d points (%+d to %+d)" % (
        r["white_1961_1990"], r["white_1991_2020"], pts(r["difference"]), pts(r["newcombe_low"]), pts(r["newcombe_high"])))

    for r in read("green-runs.csv"):
        if r["city"] in ("Warsaw", "Brest", "Vienna", "Tallinn", "Kaliningrad"):
            put("C08/C09", r["city"] + " longest green run",
                "%s (%s-%s), chance %s" % (r["longest_green_run"], r["from"], r["to"], r["p_run_this_long_by_chance"]))
    dec = {(r["series"], r["city"], r["period"]): r for r in read("decades.csv") if r["threshold"] == "1"}
    for c in ("Warsaw", "Brest", "Tallinn", "Riga", "Vilnius"):
        r = dec[("stations", c, "2020-2025")]
        put("C08", c + " 2020-2025 white/known", "%s/%s" % (r["white"], r["known"]))
    for c in ("Kazan", "Yekaterinburg"):
        md = [dec[("stations", c, p)]["median_depth_cm"] for p in
              ("1950-1959", "1960-1969", "1970-1979", "1980-1989", "1990-1999", "2000-2009", "2010-2019", "2020-2025")]
        put("C26", c + " median depth by decade, cm", " ".join(md))

    enorm = [r for r in read("era5land-normals.csv") if r["difference"]]
    d = [float(r["difference"]) for r in enorm]
    put("C10", "ERA5-Land cities; down/same/up; at 100% in both periods",
        "%d; %d/%d/%d; %d" % (len(enorm), sum(x < 0 for x in d), sum(x == 0 for x in d), sum(x > 0 for x in d),
                              sum(r["share_1961_1990"] == "1.0" and r["share_1991_2020"] == "1.0" for r in enorm)))
    put("C10", "ERA5-Land smallest Holm p", min(float(r["holm_p"]) for r in enorm))
    for r in read("model-vs-stations.csv"):
        if r["city"] == "ALL":
            sg = int(r["model_white_station_green"]) + int(r["model_green_station_green"])
            sw = int(r["model_white_station_white"]) + int(r["model_green_station_white"])
            put("C11/C12", r["source"] + " vs stations",
                "%s years; white in %s of %d station-green; green in %s of %d station-white; agreement %s" % (
                    r["shared_years"], r["model_white_station_green"], sg, r["model_green_station_white"], sw,
                    r["agreement"]))
    ed = {(r["city"], r["period"]): r for r in read("era5land-decades.csv")}
    for c in ("Gomel", "Mogilev", "Vitebsk", "Grodno"):
        r = ed[(c, "2020-2025")]
        put("C13", c + " ERA5-Land 2020-2025", "%s/%s" % (r["white"], r["known"]))

    vc = read("vienna-check.csv")
    put("C14", "Vienna decades checked / passed",
        "%d / %d" % (sum(r["result"] != "not enough data" for r in vc), sum(r["result"] == "pass" for r in vc)))
    zw = read("zero-winters.csv")
    put("C22", "zero-winter cases", "; ".join("%s %s %s" % (r["city"], r["year"], r["decision"]) for r in zw))
    # C33: Rostov-on-Don, the ECA&D copy against GHCN and IMS (src/check_rostov.py)
    zr = read("rostov-zero-runs.csv")
    long_runs = [r for r in zr if int(r["days"]) > 1000]
    put("C33", "Rostov zero runs over 1000 days", "; ".join(
        "%s-%s %s days" % (r["first_day"], r["last_day"], r["days"]) for r in long_runs))
    put("C33", "Rostov longest other zero run", max(int(r["days"]) for r in zr if int(r["days"]) <= 1000))
    rw = {int(r["winter_from_nov"]): r for r in read("rostov-winters.csv")}

    def span(ws, col):
        x = [int(rw[w][col]) for w in ws]
        return "%d to %d" % (min(x), max(x))
    for label, ws in (("1992-1995 (zero)", range(1992, 1996)), ("2007 (zero)", [2007]),
                      ("1996-2005 (normal)", range(1996, 2006))):
        put("C33", "Rostov winters " + label + ": TMAX<0 days; precip at TMAX<=0 days; ECA&D snow days",
            "%s; %s; %s" % (span(ws, "ghcn_days_tmax_below_0"), span(ws, "ghcn_days_precip_tmax_0_or_below"),
                            span(ws, "ecad_days_ge_1cm")))
    yc = [r for r in read("year-city.csv") if r["city"] == "Rostov-on-Don" and r["year"] in ("2006", "2007", "2008")]
    put("C33", "Rostov IMS 31 Dec 2006-2008 white", " ".join("%s:%s" % (r["year"], r["ims_white"]) for r in yc))
    cc = [r for r in read("crosscheck.csv") if r["kind"] == "independent" and r["flag"]]
    put("C27", "independent pairs flagged > 10%", "; ".join("%s %s/%s %s of %s" % (
        r["city"], r["source_a"], r["source_b"], r["agree_white"], r["shared_years"]) for r in cc))
    # C29: share white over all known years
    for c in ("Vienna", "Rostov-on-Don", "Warsaw", "Brest"):
        v = by[c]
        w = sum(int(r["white"]) for r in v)
        put("C29", c + " white/known, all years", "%d/%d = %d%%" % (w, len(v), round(100 * w / len(v))))
    # C24: Brest years from Terespol (ECA&D piece not copied from RIHMI) against RIHMI Brest
    sd = defaultdict(dict)
    for r in csv.DictReader((ROOT / "data" / "snow-dates.csv").open(encoding="utf-8")):
        if r["city"] == "Brest" and r["date"][5:] == "12-31" and r["status"] == "value" and r["depth_cm"]:
            sd[r["date"][:4]][r["source"]] = (float(r["depth_cm"]), r["station"])
    ter = [y for y, v in sd.items() if "ecad" in v and not 17000 <= int(v["ecad"][1].split(":")[1]) <= 17999]
    both = [y for y in ter if "rihmi" in sd[y]]
    agree = sum((sd[y]["ecad"][0] >= 1) == (sd[y]["rihmi"][0] >= 1) for y in both)
    put("C24", "Brest Terespol years; with RIHMI Brest; agree", "%d; %d; %d" % (len(ter), len(both), agree))
    # C31: years without a value in Brest and Warsaw, and GHCN sources in the merged series
    for c in ("Brest", "Warsaw"):
        put("C31", c + " years without a value", " ".join(r["year"] for r in read("merged.csv")
                                                       if r["threshold"] == "1" and r["city"] == c and not r["source"]))
    put("C31", "merged rows from GHCN, all thresholds",
        sum(r["source"].startswith("ghcn") for r in read("merged.csv")))
    # C41: calibration of the SYNOP reading (src/ogimet_calibrate.py)
    cal = read("ogimet-calibration.csv")
    g4 = [r for r in cal if r["group"].startswith("4") and r["synop_state"] in ("white", "green", "patchy")]
    put("C41", "group 4 present: city-years; agree", "%d; %d" % (
        len(g4), sum((float(r["national_cm"]) >= 1) == (r["synop_state"] == "white") for r in g4)))
    sil = [r for r in cal if r["report_06"] == "1" and not r["group"].startswith("4")]
    put("C41", "06 report without group 4: city-years; national below 1 cm", "%d; %d" % (
        len(sil), sum(float(r["national_cm"]) < 1 for r in sil)))
    put("C41", "silent with national >= 1 cm", " ".join(
        "%s %s" % (r["city"], r["year"]) for r in sil if float(r["national_cm"]) >= 1))
    put("C41", "Brest silent years; national 0", "%d; %d" % (
        sum(r["city"] == "Brest" for r in sil), sum(r["city"] == "Brest" and float(r["national_cm"]) < 1 for r in sil)))
    # C42: Belarus from SYNOP, 2000-2025 (src/belarus_synop.py)
    bs = read("belarus-synop.csv")
    for c in ("Grodno", "Vitebsk", "Mogilev", "Gomel", "Minsk"):
        x = [r for r in bs if r["city"] == c]
        n = lambda st: sum(r["synop_state"] in st for r in x)
        put("C42", c + " 2000-2025 white; not white; silent; no report", "%d; %d; %d; %d" % (
            n(("white",)), n(("green", "patchy")), n(("silent",)), n(("no report", "unknown"))))
        put("C42", c + " 2020-2025 white by SYNOP", sum(
            r["synop_state"] == "white" and int(r["year"]) >= 2020 for r in x))
    put("C42", "Minsk 2008-2025 white by SYNOP", sum(
        r["city"] == "Minsk" and int(r["year"]) >= 2008 and r["synop_state"] == "white" for r in bs))
    put("C42", "Grodno years without any report", " ".join(
        r["year"] for r in bs if r["city"] == "Grodno" and r["synop_state"] in ("no report", "unknown")))
    four = [r for r in bs if r["city"] in ("Grodno", "Vitebsk", "Mogilev", "Gomel")]
    dec = [r for r in four if r["synop_state"] in ("white", "green", "patchy") and r["era5land_white"] != ""]
    put("C42", "4 centres, SYNOP decides: ERA5-Land agrees", "%d/%d" % (
        sum((r["synop_state"] == "white") == (r["era5land_white"] == "1") for r in dec), len(dec)))
    sil4 = [r for r in four if r["synop_state"] == "silent"]
    put("C42", "4 centres, silent years; ERA5-Land white", "%d; %d" % (
        len(sil4), sum(r["era5land_white"] == "1" for r in sil4)))
    # C43: GHCN against SYNOP reports with snow
    vg = read("ogimet-vs-ghcn.csv")
    for w, name in (("26825", "Grodno"), ("26863", "Mogilev"), ("26422", "Riga")):
        x = [r for r in vg if r["wmo"] == w]
        put("C43", name + " SYNOP white; GHCN has a value", "%d; %d" % (len(x), sum(r["ghcn_cm"] != "" for r in x)))
    # C44: group 4 on the new overlap; CIS silence, post hoc (src/synop_cities.py)
    ov = read("synop-overlap.csv")
    g4n = [r for r in ov if r["check"] == "group4"]
    put("C44", "new overlap: city-years; agree", "%d; %d" % (
        len(g4n), sum((float(r["national_cm"]) >= 1) == (r["synop_state"] == "white") for r in g4n)))
    put("C44", "new overlap: city-years by station", " ".join(
        "%s %d" % (c, sum(r["city"] == c for r in g4n)) for c in sorted({r["city"] for r in g4n})))
    cs = [r for r in ov if r["check"] == "cis_silent"]
    put("C44", "CIS silent 06 reports (post hoc): city-years; national below 1 cm", "%d; %d" % (
        len(cs), sum(float(r["national_cm"]) < 1 for r in cs)))
    put("C44", "CIS silent with national >= 1 cm", " ".join(
        "%s %s %s cm" % (r["city"], r["year"], r["national_cm"]) for r in cs if float(r["national_cm"]) >= 1))
    # C45: other cities, years without a station value (src/synop_cities.py)
    sc = read("synop-cities.csv")
    for c in ("Astana", "Almaty", "Kyiv", "Vilnius", "Kaliningrad", "Riga", "Rostov-on-Don"):
        x = [r for r in sc if r["city"] == c and r["station_cm"] == ""]
        n = lambda st: sum(r["synop_state"] in st for r in x)
        if not x:  # every year has a station value (Kaliningrad since the RIHMI letter)
            put("C45", c + " years without a station value: years; white; not white; silent; no report", "none")
            continue
        put("C45", c + " years without a station value: years; white; not white; silent; no report",
            "%s-%s %d; %d; %d; %d; %d" % (x[0]["year"], x[-1]["year"], len(x), n(("white",)),
                                          n(("green", "patchy")), n(("silent",)), n(("no report", "unknown"))))
        put("C45", c + " not white years", " ".join(
            "%s %s" % (r["year"], r["synop_state"]) for r in x if r["synop_state"] in ("green", "patchy")))
        put("C45", c + " silent years", " ".join(r["year"] for r in x if r["synop_state"] == "silent"))
    put("C45", "Kyiv 2020-2024 green", sum(
        r["city"] == "Kyiv" and 2020 <= int(r["year"]) <= 2024 and r["synop_state"] == "green" for r in sc))
    put("C45", "Rostov-on-Don silent years with IMS white", " ".join(
        r["year"] for r in sc if r["city"] == "Rostov-on-Don" and r["synop_state"] == "silent" and r["ims_white"] == "1"))
    put("C45", "Rostov-on-Don silent years with station >= 1 cm", " ".join(
        "%s %s cm" % (r["year"], r["station_cm"]) for r in sc if r["city"] == "Rostov-on-Don"
        and r["synop_state"] == "silent" and r["station_cm"] and float(r["station_cm"]) >= 1))
    put("C45", "Rostov-on-Don years without any report", " ".join(
        r["year"] for r in sc if r["city"] == "Rostov-on-Don" and r["synop_state"] in ("no report", "unknown")))

    # FINDINGS-only numbers (checks after closing), read back since the science review of 14 December (M3)
    yc = {(r["city"], r["year"]): r for r in read("year-city.csv")}
    syn = {}
    for fn in ("belarus-synop.csv", "synop-cities.csv"):
        for r in read(fn):
            syn[(r["city"], r["year"])] = r["synop_state"]
    isd = {(r["city"], r["year"]): r["isd_state"] for r in read("isd-1231.csv")}
    open_ = [k for k, r in yc.items() if 2000 <= int(k[1]) <= 2025 and r["station_white"] == ""
             and syn.get(k, "") not in ("white", "green", "patchy")]
    put("C51", "city years 2000-2025 without station value or SYNOP answer", len(open_))
    put("C46", "of these answered by ISD", " ".join("%s %s" % k for k in sorted(open_)
                                                    if isd.get(k) in ("white", "green")))
    put("C51", "without any measured value (also no ISD)",
        sum(isd.get(k) not in ("white", "green") for k in open_))
    for c in ("Minsk", "Kyiv", "Almaty", "Astana", "Kaliningrad", "Rostov-on-Don"):
        ys = [int(r["year"]) for r in merged if r["city"] == c]
        put("C23", c + " last year with a station value", max(ys))
    put("C23", "Rostov-on-Don years without a station value", " ".join(
        str(y) for y in range(1950, 2026) if not any(r["city"] == "Rostov-on-Don" and int(r["year"]) == y
                                                     for r in merged)))
    ia = {(r["series"], r["scope"], r["group"]): r for r in read("indirect-agreement.csv")}
    r = ia[("station_white", "no service", "cities with a station value")]
    put("C37", "photo labels vs station: white/green; agree; photo green station white; photo white station green",
        "%s; %s; %s; %s" % (r["white_green_labels"], r["agree"], r["green_label_series_white"],
                            r["white_label_series_green"]))
    r = ia[("synop_white", "no service", "all city-years")]
    put("C52", "photo labels vs SYNOP snow group: white/green; agree; photo green SYNOP white; reverse",
        "%s; %s; %s; %s" % (r["white_green_labels"], r["agree"], r["green_label_series_white"],
                            r["white_label_series_green"]))
    put("C52", "photo green, SYNOP white", r["disagreements"])
    for s in ("era5land_white", "ims_white"):
        r = ia[(s, "no service", "without a station value or a SYNOP answer")]
        put("C38", s + " vs photos without station or SYNOP: labels; photo green series white; reverse",
            "%s; %s; %s" % (r["white_green_labels"], r["green_label_series_white"], r["white_label_series_green"]))
    lab = [r for r in csv.DictReader(l for l in (ROOT / "data" / "indirect-labels.csv").open(encoding="utf-8")
                                     if not l.startswith("#"))]
    l25 = [r for r in lab if r["year"] == "2025" and r["label"] in ("white", "green")]
    put("C40", "night of 2025: white of labelled cities; green", "%d of %d; %s" % (
        sum(r["label"] == "white" for r in l25), len(l25), " ".join(r["city"] for r in l25 if r["label"] == "green")))
    for r in read("isd-calibration.csv"):
        put("C46/C47", r["what"] + ": " + r["group"], "n %s; agree or white %s" % (r["n"], r["agree_or_white"]))
    fr = [r for r in csv.DictReader(l for l in (ROOT / "data" / "forum-review-items.csv").open(encoding="utf-8")
                                    if not l.startswith("#"))]
    # outside the rule set in advance (science review 14 December, M2): evening guess of depth; inferred from 27 Dec
    outside = {("Nizhny Novgorod", "2025"), ("Kyiv", "2017")}
    syncm = {}
    for fn in ("belarus-synop.csv", "synop-cities.csv"):
        for r in read(fn):
            syncm[(r["city"], r["year"])] = r["synop_cm"]
    meas, depth = {}, {}
    for k, r in yc.items():
        if r["station_white"] != "":
            meas[k], depth[k] = r["station_white"], r["station_depth_cm"] + " cm station"
        elif syn.get(k) in ("white", "green"):
            meas[k] = "1" if syn[k] == "white" else "0"
            depth[k] = (syncm.get(k) or "0") + " cm SYNOP"
    nights = {}
    for r in fr:
        nights.setdefault((r["city"], r["year"]), set()).add(r["label"])
    cal = [(k, v) for k, v in nights.items() if k in meas]
    wg = [(k, v) for k, v in cal if v & {"white", "green"} and not ({"white", "green"} <= v)]
    agree = sum(("white" in v) == (meas[k] == "1") for k, v in wg)
    put("C48", "forum/service vs measured (station or SYNOP): white/green nights; agree", "%d; %d" % (len(wg), agree))
    put("C48", "forum/service patchy on measured nights", " ".join(
        "%s %s (measured %s)" % (k[0], k[1], depth[k]) for k, v in sorted(cal) if v == {"patchy"}))
    ans = [(k, v) for k, v in sorted(nights.items()) if k in open_ and k not in outside and v & {"white", "green"}
           and isd.get(k) not in ("white", "green")]
    put("C48", "open city years answered within the rule", "%d: %s" % (len(ans), "; ".join(
        "%s %s %s" % (k[0], k[1], "/".join(sorted(v))) for k, v in ans)))
    put("C48", "outside the rule", " ".join("%s %s" % k for k in sorted(outside)))
    for r in read("hsaf-agreement.csv"):
        put("C50", r["view"] + " " + r["measure"], "%s; %s; %s; %s" % (r["n"], r["agree"], r["white_vs_0"],
                                                                        r["green_vs_1"]))
    hn = read("hsaf-nights.csv")
    inside = [r for r in hn if r["h10"] not in ("outside area", "missing file")]
    codes = defaultdict(int)
    for r in inside:
        codes[r["h10_code"]] += 1
    put("C50", "codes at the city point (20 cities x 14 nights)", " ".join(
        "%s:%d" % (k, v) for k, v in sorted(codes.items(), key=lambda x: int(x[0]))))
    ex = [r for r in inside if r["city"] not in ("Kazan", "Yekaterinburg")]
    put("C50", "answer rate without Kazan and Yekaterinburg", "%d of %d" % (
        sum(r["h10"] in ("white", "green") for r in ex), len(ex)))
    for r in read("rihmi-letter-summary.csv"):
        if r["city"] == "all":
            put("C51", "letter: overlap; agree; open answered; open white; vs ERA5; vs IMS; vs photos",
                "; ".join(r[k] for k in ("overlap", "agree", "open_answered", "open_white", "open_vs_era5land_white",
                                         "open_vs_ims_white", "open_vs_photo")))
    for r in read("flickr-agreement.csv"):
        if r["series"] == "station_white" and r["night_label"] == "label" and r["nights"] == "calibration":
            put("C49", "Flickr label vs station (calibration): n; agree", "%s; %s" % (r["compared"], r["agree"]))
    out.sort()
    with (RES / "text-numbers.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["claim", "key", "value"])
        w.writerows(out)
    for row in out:
        print(" | ".join(map(str, row)))


if __name__ == "__main__":
    main()
