"""Part A of CRITERIA.md, "1 January": the two mornings side by side.

Reads the 31 December results (results/) and the 1 January results
(results/jan1/), both made by the same scripts (src/day.py switch).
Writes
  results/jan1/dec31-vs-jan1.csv  per city and depth threshold (1 and 10 cm,
      read from the depths of the primary series), on the
      years both mornings are known in the station series: white -> white,
      white -> green (snow gone overnight), green -> white (snow fell),
      green -> green, the years of each change, the median depth change
  results/jan1/conclusions.csv    the article's conclusions on both mornings
      and whether each counts as changed by the rule in CRITERIA.md
  results/jan1/depth-thresholds.csv  decades and normals at 10 cm (and the
      2 cm sensitivity) on both mornings, by the functions of analyze.py

Note: "threshold" 1, 10, 30 in merged.csv is the GHCN neighbouring-winter
condition, not a depth; only the primary run (1) is read here.
and prints both.

Usage: python -I src/jan1_compare.py   (after both runs)
"""
import csv
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from analyze import series_tables  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
R31 = ROOT / "results"
R01 = ROOT / "results" / "jan1"


def read(path):
    return list(csv.DictReader(path.open(encoding="utf-8")))


def series(path, depth=1):
    """Primary station series (GHCN condition 1); white = depth >= the given number of cm."""
    out = {}
    for r in read(path):
        if r["threshold"] == "1" and r["source"]:
            d = float(r["depth_cm"])
            out.setdefault(r["city"], {})[int(r["year"])] = (int(d >= depth), d, r["source"])
    return out


def group(s):
    if not s:
        return "no data"
    share = sum(w for w, _, _ in s.values()) / len(s)
    return "always white" if share == 1 else ("mostly white" if share >= 2 / 3 else "often green")


def main():
    rows = []
    for t in (1, 10):
        a, b = series(R31 / "merged.csv", t), series(R01 / "merged.csv", t)
        for city in sorted(set(a) | set(b)):
            sa, sb = a.get(city, {}), b.get(city, {})
            ys = sorted(set(sa) & set(sb))
            ww = [y for y in ys if sa[y][0] and sb[y][0]]
            wg = [y for y in ys if sa[y][0] and not sb[y][0]]
            gw = [y for y in ys if not sa[y][0] and sb[y][0]]
            gg = [y for y in ys if not sa[y][0] and not sb[y][0]]
            dd = [sb[y][1] - sa[y][1] for y in ys]
            only31 = sorted(set(sa) - set(sb))
            only01 = sorted(set(sb) - set(sa))
            rows.append([t, city, len(sa), len(sb), len(ys), len(ww), len(wg), len(gw), len(gg),
                         " ".join(map(str, wg)), " ".join(map(str, gw)),
                         statistics.median(dd) if dd else "", len(only31), len(only01)])
    with (R01 / "dec31-vs-jan1.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["depth_cm", "city", "known_31dec", "known_1jan", "both_known", "white_white",
                    "white_then_green", "green_then_white", "green_green", "years_snow_gone",
                    "years_snow_fell", "median_depth_change_cm", "known_only_31dec", "known_only_1jan"])
        w.writerows(rows)
    print("depth_cm city known31 known01 both  WW  WG  GW  GG | gone | fell")
    for r in rows:
        print("%2d %-16s %3d %3d %3d %3d %3d %3d %3d | %s | %s" % tuple(r[:11]))

    con = []
    # 1. city groups, threshold 1, whole record
    a, b = series(R31 / "merged.csv", 1), series(R01 / "merged.csv", 1)
    for city in sorted(set(a) | set(b)):
        ga, gb = group(a.get(city)), group(b.get(city))
        sh = lambda s: "%d/%d" % (sum(w for w, _, _ in s.values()), len(s)) if s else ""
        con.append(["group", city, 1, "%s %s" % (ga, sh(a.get(city, {}))), "%s %s" % (gb, sh(b.get(city, {}))),
                    "yes" if ga != gb else "no"])
    # 2. normals: sign and whether the interval excludes 0 (31 Dec with and without the letter)
    n31 = {(r["series"], r["threshold"], r["city"]): r for r in read(R31 / "normals.csv")}
    n01 = {(r["series"], r["threshold"], r["city"]): r for r in read(R01 / "normals.csv")}
    nh = ["series", "threshold", "city", "white_1961_1990", "known_1961_1990", "white_1991_2020",
          "known_1991_2020", "share_1961_1990", "share_1991_2020", "difference", "newcombe_low",
          "newcombe_high", "fisher_p", "holm_p", "note"]
    dep = []
    for day, path, store in (("31_december", R31, n31), ("1_january", R01, n01)):
        for cm in (2, 10):
            sr = {(1, c): {y: (w, d) for y, (w, d, _) in ys.items()} for c, ys in series(path / "merged.csv", cm).items()}
            dec, norm = series_tables(sr, sorted(c for _, c in sr), "stations_%dcm" % cm, (1,))
            for r in norm:
                rr = dict(zip(nh, r))
                rr["threshold"] = "1"
                store[("depth_%d" % cm, "1", rr["city"])] = rr
                dep.append([day, "normal"] + r)
            dep += [[day, "decade"] + r for r in dec]
    with (R01 / "depth-thresholds.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["morning", "table", "series", "threshold", "city", "a", "b", "c", "d", "e", "f", "g", "h", "i",
                    "j", "k", "l"])
        w.writerows(dep)

    def desc(r):
        if r is None or r["note"]:
            return "not enough data", None
        d, lo, hi = float(r["difference"]), float(r["newcombe_low"]), float(r["newcombe_high"])
        sign = "fall" if d < 0 else ("rise" if d > 0 else "none")
        ex = lo > 0 or hi < 0
        return ("%s %+.0f points (%+.0f to %+.0f)%s, %s/%s -> %s/%s, Holm p %s" % (
            sign, 100 * d, 100 * lo, 100 * hi, ", excludes 0" if ex else "", r["white_1961_1990"],
            r["known_1961_1990"], r["white_1991_2020"], r["known_1991_2020"], r["holm_p"]), (sign, ex))

    for label, s31s, s01, cm in (("normal", ("stations", "stations_without_letter"), "stations", 1),
                                 ("normal 2 cm", ("depth_2",), "depth_2", 2),
                                 ("normal 10 cm", ("depth_10",), "depth_10", 10)):
        for city in sorted({k[2] for k in n31}):
            for s31 in s31s:
                d31, k31 = desc(n31.get((s31, "1", city)))
                d01, k01 = desc(n01.get((s01, "1", city)))
                if k31 is None and k01 is None:
                    continue
                changed = "yes" if k31 != k01 else "no"
                con.append([label + ("" if s31 != "stations_without_letter" else " (31 Dec without letter)"),
                            city, cm, d31, d01, changed])
    # 3. longest green runs, Brest and Warsaw (and every city, for the record)
    g31 = {r["city"]: r for r in read(R31 / "green-runs.csv")}
    g01 = {r["city"]: r for r in read(R01 / "green-runs.csv")}
    for city in sorted(g31):
        x, y = g31[city], g01.get(city, {})
        fa = "%s (%s-%s), p %s" % (x["longest_green_run"], x["from"], x["to"], x["p_run_this_long_by_chance"])
        fb = ("%s (%s-%s), p %s" % (y["longest_green_run"], y["from"], y["to"], y["p_run_this_long_by_chance"])
              if y else "")
        con.append(["green run", city, 1, fa, fb,
                    "yes" if (x["longest_green_run"], x["from"], x["to"]) !=
                    (y.get("longest_green_run"), y.get("from"), y.get("to")) else "no"])
    with (R01 / "conclusions.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["check", "city", "threshold", "31_december", "1_january", "changed"])
        w.writerows(con)
    print()
    for c in con:
        if c[0] != "green run" or c[1] in ("Brest", "Warsaw") or c[5] == "yes":
            print(" | ".join(map(str, c)))


if __name__ == "__main__":
    main()
