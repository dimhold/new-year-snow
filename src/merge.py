"""GHCN rule (validation per station) and the merged 31 December series.

Reads data/snow-dates.csv, data/ghcn-winters.csv, data/national-winters.csv.
Writes:
  results/ghcn-validation.csv  confusion matrix per GHCN station and threshold
  results/ghcn-read.csv        what GHCN gives for each city-year and threshold
  results/merged.csv           one value per city, year, threshold (31 Dec)
  results/m6-dropped.csv       city-years dropped by the empty-winter clause
  results/zero-winters.csv     national 31 December zeros from a winter in which
                               that series is 0 cm every day, and the decision
  results/merged-without-zero-winter-rule.csv   sensitivity (threshold 1 only)

Rules: CRITERIA.md, dated sections "after the material review", "after
round 2", "after round 3", "after the cross-check", "after the science review". Thresholds: 1 (primary), 10, 30.

Usage: python -I src/merge.py
"""
import csv
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from day import DATA, RES, named_year  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
THRESHOLDS = (1, 10, 30)
YEARS = range(1950, 2026)
NATIONAL = ("ecad", "hsdsd", "rihmi", "rihmi_letter", "imgw", "lhmt")  # merge priority inside the national tier
COUNTRY = {"Minsk": "BY", "Brest": "BY", "Grodno": "BY", "Gomel": "BY", "Mogilev": "BY", "Vitebsk": "BY",
           "Moscow": "RU", "Saint Petersburg": "RU", "Voronezh": "RU", "Rostov-on-Don": "RU",
           "Nizhny Novgorod": "RU", "Kaliningrad": "RU", "Kazan": "RU", "Yekaterinburg": "RU", "Kyiv": "UA",
           "Vilnius": "LT", "Riga": "LV", "Tallinn": "EE", "Warsaw": "PL", "Almaty": "KZ", "Astana": "KZ",
           "Vienna": "AT"}


def load():
    rows = defaultdict(dict)  # (city, source) -> {year: row} for 31 December
    for r in csv.DictReader((DATA / "snow-dates.csv").open(encoding="utf-8")):
        y = named_year(r["date"])
        if y is not None:
            rows[(r["city"], r["source"])][y] = r
    winters = defaultdict(int)
    for r in csv.DictReader((DATA / "ghcn-winters.csv").open(encoding="utf-8")):
        winters[(r["city"], int(r["winter_from_nov"]))] = int(r["snwd_values_nov_mar"])
    nat = {}
    for r in csv.DictReader((DATA / "national-winters.csv").open(encoding="utf-8")):
        nat[(r["city"], r["source"], int(r["winter_from_nov"]))] = (int(r["valid_days_nov_mar"]),
                                                                   int(r["days_ge_1cm"]))
    return rows, winters, nat


ZERO_WINTER_MIN_DAYS = 60  # of 151-152 days, November to March (100 before the science review)
EX_USSR = {"Minsk", "Brest", "Grodno", "Gomel", "Mogilev", "Vitebsk", "Moscow", "Saint Petersburg", "Voronezh",
           "Rostov-on-Don", "Nizhny Novgorod", "Kaliningrad", "Kazan", "Yekaterinburg", "Kyiv", "Vilnius", "Riga",
           "Tallinn", "Almaty", "Astana"}


def ecad_is_rihmi_copy(city, r):
    """ECA&D national piece supplied by RIHMI (SOUID 1 17xxx, file SOUID 17xxx) for a former USSR city."""
    sou = int(r["station"].split(":")[1])
    return city in EX_USSR and 17000 <= sou <= 17999


def order(rows, city, y):
    """Merge priority. The original archive comes before its copy: for a year whose ECA&D value is a
    RIHMI copy, RIHMI and HSDSD are tried first (CRITERIA.md, "after the science review")."""
    r = rows.get((city, "ecad"), {}).get(y)
    if r and r["status"] == "value" and ecad_is_rihmi_copy(city, r):
        return ("rihmi", "hsdsd", "ecad", "rihmi_letter", "imgw", "lhmt")
    return NATIONAL
ZERO_LOG = {}


def ims_green(rows, city, y):
    r = rows.get((city, "ims"), {}).get(y)
    return bool(r) and r["status"] == "value" and r["cover"] == "0"


def national(rows, city, y, nat=None, rule=True):
    """First national value in priority order. Zero-winter rule (CRITERIA.md,
    "after the cross-check"): a 0 cm from a winter in which the same series has
    >= 60 valid days and not one day with >= 1 cm is used only if IMS (file
    named 31 December) also shows no snow; otherwise it is unknown and the next
    source is tried."""
    for s in (order(rows, city, y) if rule else NATIONAL):
        r = rows.get((city, s), {}).get(y)
        if r and r["status"] == "value":
            d = float(r["depth_cm"])
            if rule and nat is not None and d < 1:
                valid, snowy = nat.get((city, s, y), (0, 0))
                if valid >= ZERO_WINTER_MIN_DAYS and snowy == 0:
                    used = ims_green(rows, city, y)
                    ZERO_LOG[(city, y, s)] = (r["station"], valid, "used: IMS green" if used else "not used")
                    if not used:
                        continue
            return s, d
    return None, None


def neighbours(y):
    return (2023, 2024) if y == 2025 else (y - 1, y + 1)


def ghcn_candidate(rows, winters, city, y, t):
    """What GHCN would give before validation: ('depth', d) | ('zero', 0) | (None, reason)."""
    r = rows.get((city, "ghcn"), {}).get(y)
    if r is None:
        return None, "no row"
    if not all(winters[(city, w)] >= t for w in neighbours(y)):
        return None, "condition 2 (neighbouring winters)"
    if r["status"] == "value":
        return "depth", float(r["depth_cm"])
    if r["status"] == "flagged":
        return None, "flagged"
    if r["obs_day"] != "1":
        return None, "no report that day"
    if winters[(city, y)] < 1:
        return None, "empty winter (M6)"
    return "zero", 0.0


def main():
    rows, winters, nat = load()
    cities = sorted({c for c, _ in rows})
    RES.mkdir(parents=True, exist_ok=True)
    val = {}
    vrows = []
    for t in THRESHOLDS:
        for city in cities:
            if (city, "ghcn") not in rows:
                continue
            m = defaultdict(int)
            years = []
            for y in YEARS:
                kind, v = ghcn_candidate(rows, winters, city, y, t)
                src, nv = national(rows, city, y, nat)
                if kind is None or src is None:
                    continue
                g, n = int(v >= 1), int(nv >= 1)
                m[(g, n)] += 1
                years.append(y)
            tot = sum(m.values())
            agree = (m[(1, 1)] + m[(0, 0)]) / tot if tot else None
            nat_white = m[(1, 1)] + m[(0, 1)]
            false_zero = m[(0, 1)] / nat_white if nat_white else None
            ok = tot >= 20 and agree >= 0.95 and (false_zero is None or false_zero <= 0.05)
            val[(city, t)] = ok
            vrows.append([city, COUNTRY[city], t, tot, m[(1, 1)], m[(0, 1)], m[(1, 0)], m[(0, 0)],
                          "" if agree is None else round(agree, 3),
                          "" if false_zero is None else round(false_zero, 3),
                          "%d-%d" % (years[0], years[-1]) if years else "", "pass" if ok else "fail"])
    # country-only validation: cities with no national value at all
    own_ref = {c for c in cities if any((c, s) in rows and any(r["status"] == "value" for r in rows[(c, s)].values())
                                        for s in NATIONAL)}
    status = {}
    for t in THRESHOLDS:
        for city in cities:
            if (city, "ghcn") not in rows:
                continue
            if city in own_ref:
                status[(city, t)] = "validated" if val[(city, t)] else "failed"
            else:
                peers = [c for c in own_ref if COUNTRY[c] == COUNTRY[city] and (c, "ghcn") in rows]
                ok = bool(peers) and all(val[(c, t)] for c in peers)
                status[(city, t)] = "validated by country only" if ok else "failed (country)"
    for v in vrows:
        v.append(status[(v[0], v[2])])
    with (RES / "ghcn-validation.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["city", "country", "threshold", "n", "ghcn_white_nat_white", "ghcn_zero_nat_white",
                    "ghcn_white_nat_zero", "ghcn_zero_nat_zero", "agreement", "false_zero_share",
                    "years", "own_validation", "status"])
        w.writerows(vrows)

    gread, merged, dropped, norule = [], [], [], []
    for t in THRESHOLDS:
        for city in cities:
            for y in YEARS:
                kind, v = ghcn_candidate(rows, winters, city, y, t) if (city, "ghcn") in rows else (None, "no station")
                if kind is not None and not status[(city, t)].startswith("validated"):
                    # failed station: missing is unknown, so explicit depths would only add white years
                    kind, v = None, "station not validated"
                if kind is None and v == "empty winter (M6)":
                    dropped.append([t, city, y])
                gread.append([t, city, y, kind or "unknown", v if kind else "", "" if kind else v])
                src, d = national(rows, city, y, nat)
                if src is None and kind is not None:
                    src, d = "ghcn" + ("_inferred" if kind == "zero" else ""), v
                # ecad_gts is not merged (GTS reports, mostly snow days: CRITERIA, after the GHCN validation)
                flag = "validated by country only" if (src == "ghcn_inferred"
                                                       and status[(city, t)] == "validated by country only") else ""
                merged.append([t, city, y, src or "", "" if d is None else d,
                               "" if d is None else int(d >= 1), flag])
                if t == 1:
                    s0, d0 = national(rows, city, y, nat, rule=False)
                    if s0 is None and kind is not None:
                        s0, d0 = "ghcn" + ("_inferred" if kind == "zero" else ""), v
                    norule.append([t, city, y, s0 or "", "" if d0 is None else d0,
                                   "" if d0 is None else int(d0 >= 1), ""])
    with (RES / "ghcn-read.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["threshold", "city", "year", "ghcn", "depth_cm", "reason_unknown"])
        w.writerows(gread)
    with (RES / "merged.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["threshold", "city", "year", "source", "depth_cm", "white", "flag"])
        w.writerows(merged)
    with (RES / "merged-without-zero-winter-rule.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["threshold", "city", "year", "source", "depth_cm", "white", "flag"])
        w.writerows(norule)
    with (RES / "m6-dropped.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["threshold", "city", "year"])
        w.writerows(dropped)
    with (RES / "zero-winters.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["city", "year", "source", "station", "valid_days_nov_mar", "decision"])
        w.writerows([c, y, s, *v] for (c, y, s), v in sorted(ZERO_LOG.items()))
    print("zero-winter cases", len(ZERO_LOG))
    print("validation rows", len(vrows), "merged rows", len(merged), "m6 dropped", len(dropped))


if __name__ == "__main__":
    main()
