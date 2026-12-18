"""Snow on the ground on 31 December from raw SYNOP reports (OGIMET archive).

Reads data/raw/ogimet/synop-1231.txt: the reports of 31 December, 00 to 09
UTC, as OGIMET's getsynop returns them, one per line:
  IIiii,YYYY,MM,DD,HH,mm,AAXX ...

Section 3 of a SYNOP report (after "333") may carry
  3Ejjj   state of the ground without snow or measurable ice cover (E 0-9)
  4E'sss  state of the ground with snow (E' 0-9) and depth sss in cm:
          001-996 cm, 997 less than 0.5 cm, 998 cover not continuous,
          999 measurement impossible
Groups 3 and 4 come before the 5, 6, 7, 8 and 9 groups, and after a 55
group the digits 3 and 4 mean radiation, so only the groups before the
first group starting with 5 to 9 are read.

The 06 UTC report is used (the morning snow observation in this region);
if it has neither group, the 03 and 09 UTC reports are tried.

Writes results/ogimet-1231.csv:
  wmo, year, hour, depth_cm, state, group, report_06
report_06: 1 if the 06 UTC report exists and has a section 3 (needed for
rule Z in CRITERIA.md: such a report without group 4 may mean no snow)
state (rule S, silence is unknown): white (>= 1 cm), green (bare ground:
group 3 with E given, or sss 997), patchy (998), unknown (no report, or
neither group, or 999)

Usage: python -I src/ogimet_snow.py
"""
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from day import JAN1, RES  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw" / "ogimet" / ("synop-0101.txt" if JAN1 else "synop-1231.txt")
OUT = RES / ("ogimet-0101.csv" if JAN1 else "ogimet-1231.csv")  # year = night (1 January y+1 -> y)
MD = ("01", "01") if JAN1 else ("12", "31")


def section3(report):
    g = report.replace("=", " ").split()
    if "333" not in g:
        return []
    out = []
    for x in g[g.index("333") + 1:]:
        if x in ("444", "555") or (len(x) == 5 and x[0] in "56789"):
            break
        out.append(x)
    return out


def read(report):
    """(depth_cm, state, group) from one report, or None if it says nothing."""
    groups = [x for x in section3(report) if len(x) == 5]
    # a snow group wins over a bare ground group in the same report
    groups.sort(key=lambda x: x[0] != "4")
    for x in groups:
        if x[0] == "4" and x[1] != "/" and x[2:] != "///":
            sss = int(x[2:]) if x[2:].isdigit() else None
            if sss is None or sss == 999:
                return ("", "unknown", x)
            if sss == 997:
                return ("0", "green", x)
            if sss == 998:
                return ("", "patchy", x)
            if 1 <= sss <= 996:
                return (str(sss), "white", x)
        if x[0] == "3" and x[1].isdigit():
            return ("0", "green", x)
    return None


def main():
    reps = {}
    for line in RAW.open(encoding="utf-8"):
        p = line.strip().split(",", 6)
        if len(p) < 7 or (p[2], p[3]) != MD:
            continue
        reps[(p[0], int(p[1]) - JAN1, int(p[4]))] = p[6]
    keys = sorted({(w, y) for w, y, _ in reps})
    rows = []
    for w, y in keys:
        r06 = int("333" in reps.get((w, y, 6), "").replace("=", " ").split())
        got = None
        for h in (6, 3, 9):
            if (w, y, h) in reps:
                got = read(reps[(w, y, h)])
                if got:
                    rows.append([w, y, h] + list(got) + [r06])
                    break
        if not got:
            rows.append([w, y, "", "", "unknown", "", r06])
    with OUT.open("w", newline="", encoding="utf-8") as f:
        wr = csv.writer(f)
        wr.writerow(["wmo", "year", "hour", "depth_cm", "state", "group", "report_06"])
        wr.writerows(rows)


if __name__ == "__main__":
    main()
