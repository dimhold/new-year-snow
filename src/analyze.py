"""All counts of the article, from data/snow-dates.csv and results/merged.csv.

Writes to results/:
  decades.csv          station series: white / known per city and decade,
                       Wilson 95% interval, median depth (thresholds 1, 10, 30)
  (decades.csv and normals.csv also hold "stations_without_zero_winter_rule",
  threshold 1: the sensitivity run for the zero-winter rule)
  normals.csv          1961-1990 vs 1991-2020: shares, difference (later minus
                       earlier) with Newcombe 95% interval, Fisher exact p,
                       Holm-adjusted p over the cities compared
  era5land-decades.csv, era5land-normals.csv   the same for ERA5-Land (model)
  crosscheck.csv       every pair of station sources per city: shared years,
                       agreement on white, depth within 2 cm, origin of each,
                       independent or same origin, flag > 10% (independent)
  disagreements.csv    every city-year where two station sources disagree
  model-vs-stations.csv  ERA5-Land and IMS against the merged station series
  vienna-check.csv     24 December per decade vs GeoSphere (S01)
  moscow-check.csv     Moscow 1 January (and 31 December 2017) by source
  green-runs.csv       longest run of consecutive known green 31 Decembers, and the
                       chance of a run at least this long in the city's known years
                       if years were independent with the city's green share
  (decades.csv and normals.csv also hold "stations_2cm": white = at least 2 cm,
  a threshold sensitivity added after the science review, and
  "stations_without_letter": the series without the RIHMI values sent by
  letter, folded in after they were seen; green-runs-without-letter.csv the same)
  year-city.csv        one row per city and year: station, ERA5-Land, IMS
  table-decades-*.md   decade tables for the text: white/known; "(k/n)" when
                       fewer than 7 of 10 years (4 of 6 in 2020-25) are known
Rules: CRITERIA.md (all dated sections).

Usage: python -I src/analyze.py
"""
import csv
import math
import statistics
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from day import DATA, JAN1, RES, named_year  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
IMS_SENS = "ims_jan2" if JAN1 else "ims_jan1"  # IMS file one day later: sensitivity
Z = 1.959963984540054
DECADES = [(1950, 1959), (1960, 1969), (1970, 1979), (1980, 1989), (1990, 1999), (2000, 2009),
           (2010, 2019), (2020, 2025)]
N1, N2 = (1961, 1990), (1991, 2020)
STATION_SOURCES = ("ecad", "ecad_gts", "hsdsd", "rihmi", "rihmi_letter", "imgw", "lhmt", "ghcn")
EX_USSR = {"Minsk", "Brest", "Grodno", "Gomel", "Mogilev", "Vitebsk", "Moscow", "Saint Petersburg", "Voronezh",
           "Rostov-on-Don", "Nizhny Novgorod", "Kaliningrad", "Kazan", "Yekaterinburg", "Kyiv", "Vilnius", "Riga",
           "Tallinn", "Almaty", "Astana"}
NATIONAL_SERVICE = {"Warsaw": "IMGW", "Brest": "IMGW (Terespol)", "Vienna": "GeoSphere", "Tallinn": "Estonia",
                    "Riga": "Latvia", "Vilnius": "LHMT"}


def wilson(k, n):
    if n == 0:
        return None, None
    p = k / n
    den = 1 + Z * Z / n
    c = (p + Z * Z / (2 * n)) / den
    h = Z * math.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n)) / den
    return max(0.0, c - h), min(1.0, c + h)


def newcombe(k1, n1, k2, n2):
    """Difference p2 - p1 with the hybrid score interval (Newcombe 1998, method 10)."""
    p1, p2 = k1 / n1, k2 / n2
    l1, u1 = wilson(k1, n1)
    l2, u2 = wilson(k2, n2)
    d = p2 - p1
    return d, d - math.sqrt((p2 - l2) ** 2 + (u1 - p1) ** 2), d + math.sqrt((u2 - p2) ** 2 + (p1 - l1) ** 2)


def fisher(k1, n1, k2, n2):
    """Two-sided Fisher exact p for a 2x2 table (sum of tables no more likely than observed)."""
    a, b, c, d = k1, n1 - k1, k2, n2 - k2
    r1, c1, n = a + b, a + c, a + b + c + d

    def pr(x):
        return math.comb(c1, x) * math.comb(n - c1, r1 - x) / math.comb(n, r1)
    p0 = pr(a)
    lo, hi = max(0, r1 - (n - c1)), min(r1, c1)
    return min(1.0, sum(pr(x) for x in range(lo, hi + 1) if pr(x) <= p0 * (1 + 1e-9)))


def p_run(n, k, q):
    """Probability of at least one run of >= k green years in n independent years with green share q
    (exact, by dynamic programming over the length of the current run)."""
    state = [1.0] + [0.0] * (k - 1)  # state[j]: no run of k yet, current run length j
    hit = 0.0
    for _ in range(n):
        new = [0.0] * k
        for j, pr in enumerate(state):
            new[0] += pr * (1 - q)
            if j + 1 == k:
                hit += pr * q
            else:
                new[j + 1] += pr * q
        state = new
    return hit


def holm(ps):
    order = sorted(range(len(ps)), key=lambda i: ps[i])
    adj, run = [0.0] * len(ps), 0.0
    for rank, i in enumerate(order):
        run = max(run, min(1.0, (len(ps) - rank) * ps[i]))
        adj[i] = run
    return adj


def fmt(x, nd=3):
    return "" if x is None else round(x, nd)


def series_tables(series, cities, label, thresholds):
    """series[(t, city)] = {year: (white, depth)} -> decade and normal rows."""
    dec_rows, norm_rows = [], []
    for t in thresholds:
        for city in cities:
            s = series.get((t, city), {})
            for a, b in DECADES:
                ys = [y for y in range(a, b + 1) if y in s]
                need = 7 if b - a == 9 else 4
                k = sum(s[y][0] for y in ys)
                lo, hi = wilson(k, len(ys))
                enough = len(ys) >= need
                depths = [s[y][1] for y in ys if s[y][1] is not None]
                dec_rows.append([label, t, city, "%d-%d" % (a, b), k, len(ys), b - a + 1,
                                 fmt(k / len(ys)) if ys and enough else "", fmt(lo) if enough else "",
                                 fmt(hi) if enough else "", "" if enough else "not enough data",
                                 fmt(statistics.median(depths), 1) if depths and enough else ""])
            y1 = [y for y in range(N1[0], N1[1] + 1) if y in s]
            y2 = [y for y in range(N2[0], N2[1] + 1) if y in s]
            k1, k2 = sum(s[y][0] for y in y1), sum(s[y][0] for y in y2)
            ok = len(y1) >= 24 and len(y2) >= 24
            row = [label, t, city, k1, len(y1), k2, len(y2)]
            if ok:
                d, lo, hi = newcombe(k1, len(y1), k2, len(y2))
                row += [fmt(k1 / len(y1)), fmt(k2 / len(y2)), fmt(d, 4), fmt(lo, 4), fmt(hi, 4),
                        fisher(k1, len(y1), k2, len(y2)), ""]
            else:
                row += ["", "", "", "", "", "", "not enough data"]
            norm_rows.append(row)
    # Holm within each label and threshold over the cities compared
    for t in thresholds:
        idx = [i for i, r in enumerate(norm_rows) if r[1] == t and r[12] != ""]
        adj = holm([norm_rows[i][12] for i in idx])
        for i, a in zip(idx, adj):
            norm_rows[i][12] = fmt(norm_rows[i][12], 4)
            norm_rows[i].insert(13, fmt(a, 4))
        for i, r in enumerate(norm_rows):
            if r[1] == t and len(r) == 14:
                r.insert(13, "")
    return dec_rows, norm_rows


def write(name, header, rows):
    with (RES / name).open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def origin(source, city, station):
    if source in ("ghcn", "ecad_gts"):
        return "GTS"
    if source in ("hsdsd", "rihmi", "rihmi_letter"):
        return "RIHMI"
    if source == "imgw":
        return "IMGW"
    if source == "lhmt":
        return "LHMT"
    if source == "ecad":
        sou = int(station.split(":")[1])
        if 17000 <= sou <= 17999 and city in EX_USSR:
            return "RIHMI"
        if city == "Brest" and sou == 140613:
            return "IMGW"
        return NATIONAL_SERVICE.get(city, "national")
    return source


def main():
    rows = list(csv.DictReader((DATA / "snow-dates.csv").open(encoding="utf-8")))
    for r in rows:
        r["year"] = named_year(r["date"])
    merged = list(csv.DictReader((RES / "merged.csv").open(encoding="utf-8")))
    cities = sorted({r["city"] for r in merged})

    # station series (merged) and ERA5-Land
    st = defaultdict(dict)
    for r in merged:
        if r["source"]:
            st[(int(r["threshold"]), r["city"])][int(r["year"])] = (int(r["white"]), float(r["depth_cm"]))
    dec, norm = series_tables(st, cities, "stations", (1, 10, 30))
    st0 = defaultdict(dict)
    for r in csv.DictReader((RES / "merged-without-zero-winter-rule.csv").open(encoding="utf-8")):
        if r["source"]:
            st0[(1, r["city"])][int(r["year"])] = (int(r["white"]), float(r["depth_cm"]))
    dec0, norm0 = series_tables(st0, cities, "stations_without_zero_winter_rule", (1,))
    st2 = defaultdict(dict)
    for (t, c), ys in st.items():
        if t == 1:
            st2[(1, c)] = {y: (int(d >= 2), d) for y, (w, d) in ys.items()}
    dec2, norm2 = series_tables(st2, cities, "stations_2cm", (1,))
    # without the letter: the letter only fills years no other source has (CRITERIA, correction of
    # 2026-12-14), so dropping its rows gives the series as it stood before the fold-in
    stl = defaultdict(dict)
    for r in merged:
        if r["source"] and r["source"] != "rihmi_letter" and r["threshold"] == "1":
            stl[(1, r["city"])][int(r["year"])] = (int(r["white"]), float(r["depth_cm"]))
    decl, norml = series_tables(stl, cities, "stations_without_letter", (1,))
    dec += dec0 + dec2 + decl
    norm += norm0 + norm2 + norml
    era = defaultdict(dict)
    for r in rows:
        if r["source"] == "era5_land" and r["year"] is not None and r["status"] == "value":
            era[(1, r["city"])][r["year"]] = (int(r["cover"]), float(r["depth_cm"]))
    edec, enorm = series_tables(era, cities, "era5_land", (1,))
    dh = ["series", "threshold", "city", "period", "white", "known", "years_in_period", "share", "wilson_low",
          "wilson_high", "note", "median_depth_cm"]
    nh = ["series", "threshold", "city", "white_1961_1990", "known_1961_1990", "white_1991_2020",
          "known_1991_2020", "share_1961_1990", "share_1991_2020", "difference", "newcombe_low",
          "newcombe_high", "fisher_p", "holm_p", "note"]
    write("decades.csv", dh, dec)
    write("normals.csv", nh, norm)
    write("era5land-decades.csv", dh, edec)
    write("era5land-normals.csv", nh, enorm)

    # cross check of station sources, 31 December, explicit values only
    val = defaultdict(dict)
    for r in rows:
        if r["source"] in STATION_SOURCES and r["year"] is not None and r["status"] == "value":
            val[(r["city"], r["source"])][r["year"]] = (float(r["depth_cm"]), r["station"])
    cc, dis = [], []
    for city in cities:
        srcs = [s for s in STATION_SOURCES if (city, s) in val]
        for i, a in enumerate(srcs):
            for b in srcs[i + 1:]:
                ys = sorted(set(val[(city, a)]) & set(val[(city, b)]))
                if not ys:
                    continue
                agree = within = 0
                pair_orig = set()
                for y in ys:
                    (da, sa), (db, sb) = val[(city, a)][y], val[(city, b)][y]
                    oa, ob = origin(a, city, sa), origin(b, city, sb)
                    pair_orig.add((oa, ob))
                    wa, wb = da >= 1, db >= 1
                    agree += wa == wb
                    within += abs(da - db) <= 2
                    if wa != wb:
                        dis.append([city, y, a, sa, da, oa, b, sb, db, ob])
                indep = all(oa != ob for oa, ob in pair_orig)
                same = all(oa == ob for oa, ob in pair_orig)
                kind = "independent" if indep else ("same origin (parsing check)" if same else "mixed")
                share = agree / len(ys)
                cc.append([city, a, b, len(ys), "%d-%d" % (ys[0], ys[-1]), agree, fmt(share),
                           fmt(within / len(ys)), "; ".join(sorted("%s/%s" % p for p in pair_orig)), kind,
                           "flag: disagreement > 10%" if kind == "independent" and share < 0.9 else ""])
    write("crosscheck.csv", ["city", "source_a", "source_b", "shared_years", "years", "agree_white",
                             "agreement", "depth_within_2cm", "origins", "kind", "flag"], cc)
    write("disagreements.csv", ["city", "year", "source_a", "station_a", "depth_a", "origin_a", "source_b",
                                "station_b", "depth_b", "origin_b"], dis)

    # models and maps against the merged station series (threshold 1)
    cover = defaultdict(dict)
    for r in rows:
        if r["source"] in ("era5_land", "ims", IMS_SENS) and r["year"] is not None and r["status"] == "value":
            cover[(r["city"], r["source"])][r["year"]] = int(r["cover"])
    mv = []
    for src in ("era5_land", "ims", IMS_SENS):
        for city in cities + ["ALL"]:
            m = defaultdict(int)
            for c in (cities if city == "ALL" else [city]):
                s = st.get((1, c), {})
                for y, v in cover.get((c, src), {}).items():
                    if y in s:
                        m[(v, s[y][0])] += 1
            n = sum(m.values())
            if n:
                mv.append([src, city, n, m[(1, 1)], m[(0, 1)], m[(1, 0)], m[(0, 0)],
                           fmt((m[(1, 1)] + m[(0, 0)]) / n)])
    write("model-vs-stations.csv", ["source", "city", "shared_years", "model_white_station_white",
                                    "model_green_station_white", "model_white_station_green",
                                    "model_green_station_green", "agreement"], mv)

    # Vienna check: 24 December, ECA&D national pieces (the station series for Vienna)
    v = {}
    for r in rows:
        if r["city"] == "Vienna" and r["source"] == "ecad" and r["date"][5:] == "12-24" and r["status"] == "value":
            v[int(r["date"][:4])] = float(r["depth_cm"]) >= 1
    if JAN1:  # the 24 December check belongs to the 31 December run
        v = {}
    geo = {1950: 3, 1960: 6, 1970: 3, 1980: 2, 1990: 2, 2000: 2, 2010: 2, 2020: 0}
    vr = []
    for a, b in DECADES:
        b2 = 2024 if a == 2020 else b  # GeoSphere's 2020s cover 2020-2024
        ys = [y for y in range(a, b2 + 1) if y in v]
        full = b2 - a + 1
        ok = len(ys) >= (7 if full == 10 else 4)
        k = sum(v[y] for y in ys)
        vr.append([a, k, len(ys), full, geo[a], (k - geo[a]) if ok else "",
                   ("pass" if abs(k - geo[a]) <= 1 else "fail") if ok else "not enough data",
                   " ".join(str(y) for y in ys if v[y])])
    write("vienna-check.csv", ["decade", "white_24dec", "known", "years", "geosphere", "difference", "result",
                               "white_years"], vr)

    # Moscow check
    mrows = []
    for r in rows:
        if r["city"] == "Moscow" and r["status"] == "value" and r["source"] in STATION_SOURCES and (
                r["date"] in ("2008-01-01", "2014-01-01", "2016-01-01", "2018-01-01", "2017-12-31")):
            mrows.append([r["date"], r["source"], r["station"], r["depth_cm"]])
    expect = {"2008-01-01": "2 cm", "2014-01-01": "3 cm", "2016-01-01": "3 cm", "2018-01-01": "0 cm",
              "2017-12-31": "no snow (quote, S03)"}
    mrows.sort()
    write("moscow-check.csv", ["date", "source", "station", "depth_cm", "published"],
          [r + [expect[r[0]]] for r in mrows])
    # tables for the text: station and ERA5-Land decades (threshold 1), year x city grid
    def md(rows_, label):
        cell = {(r[2], r[3]): (r[4], r[5], r[7]) for r in rows_ if r[0] == label and r[1] == 1}
        per = ["%d-%d" % p for p in DECADES]
        out = ["| City | " + " | ".join(("%ds" % int(p[:4])) if p != "2020-2025" else "2020-25" for p in per) + " |",
               "|---|" + "---|" * len(per)]
        for c in cities:
            cells = []
            for p in per:
                k, n, share = cell.get((c, p), (0, 0, ""))
                cells.append("%d/%d" % (k, n) if share != "" else ("(%d/%d)" % (k, n) if n else "."))
            out.append("| %s | %s |" % (c, " | ".join(cells)))
        return "\n".join(out) + "\n"
    (RES / "table-decades-stations.md").write_text(md(dec, "stations"), encoding="utf-8")
    (RES / "table-decades-era5land.md").write_text(md(edec, "era5_land"), encoding="utf-8")
    grid = []
    for c in cities:
        s1 = st.get((1, c), {})
        e1 = era.get((1, c), {})
        for y in range(1950, 2026):
            grid.append([c, y, s1[y][0] if y in s1 else "", s1[y][1] if y in s1 else "",
                         e1[y][0] if y in e1 else "", e1[y][1] if y in e1 else "",
                         cover.get((c, "ims"), {}).get(y, "")])
    write("year-city.csv", ["city", "year", "station_white", "station_depth_cm", "era5land_white",
                            "era5land_depth_cm", "ims_white"], grid)
    # longest run of consecutive known green years per city (station series, threshold 1)
    for name, series in (("green-runs.csv", st), ("green-runs-without-letter.csv", stl)):
        write(name, ["city", "longest_green_run", "from", "to", "known_years", "green_share",
                     "p_run_this_long_by_chance"], green_runs(series, cities))
    print("done", len(dec), len(norm), len(cc), len(dis), len(mv))


def green_runs(st, cities):
    runs = []
    for c in cities:
        s1 = st.get((1, c), {})
        best, cur, start = (0, None, None), 0, None
        for y in range(1950, 2026):
            if y in s1 and s1[y][0] == 0:
                if cur == 0:
                    start = y
                cur += 1
                if cur > best[0]:
                    best = (cur, start, y)
            else:
                cur = 0
        known = [s1[y][0] for y in range(1950, 2026) if y in s1]
        q = (len(known) - sum(known)) / len(known) if known else 0
        runs.append([c, best[0], best[1] or "", best[2] or "", len(known), fmt(q),
                     fmt(p_run(len(known), best[0], q)) if best[0] else ""])
    return runs


if __name__ == "__main__":
    main()
