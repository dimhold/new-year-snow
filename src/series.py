"""Read every raw source and write one long table of snow on the dates we
need: data/snow-dates.csv, plus data/ghcn-winters.csv (SNWD counts per
station and winter, input of the GHCN rule in CRITERIA.md) and
data/national-winters.csv (valid days and days with >= 1 cm per national
series and winter, November to March: input of the zero-winter rule).

snow-dates.csv, one row per city, source, date. Columns:
  city, source, station, date, depth_cm, cover, status, obs_day
source:  ecad      ECA&D blend, national pieces; station "STAID:SOUID"
         ecad_gts  ECA&D blend, "Synoptical message from GTS" pieces
         hsdsd     NSIDC G01092 (former USSR, to 1995)
         imgw      IMGW-PIB synop daily, Warszawa-Okecie
         lhmt      LHMT api.meteo.lt, Vilniaus AMS, value at 06:00 UTC
         rihmi     RIHMI-WDC daily snow cover (AISORI-M), WMO index
         rihmi_letter  RIHMI-WDC 31 December values sent by letter on
                   2026-12-14 (Kaliningrad, Minsk, Kyiv, Rostov-on-Don)
         ghcn      GHCN-Daily SNWD, source flag S only (flag E = ECA&D copy,
                   dropped)
         era5_land ERA5-Land via Open-Meteo, at 06:00 local standard time
         ims, ims_jan1  IMS snow cover, file named 31 December / 1 January
                   (valid 00 UTC); depth_cm empty, cover 1 = snow, 0 = land
                   without snow
depth_cm: depth (0 = no snow); cover: 1 if depth >= 1 cm (or IMS snow), else 0
status:  value | missing | flagged (GHCN SNWD present but with a QC flag)
obs_day (GHCN only): 1 if the station reported TMAX, TMIN, TAVG or PRCP on
         that day with no quality flag, else 0.

Dates: 31 December in every source; 24 December too for Vienna (GeoSphere
check); 1 January for Moscow station sources (Moscow check). Flag rules:
CRITERIA.md.

Usage: python -I src/series.py
"""
import csv
import gzip
import io
import json
import math
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from day import DATA, JAN1, MMDD, RES, named_year  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
OUT = DATA / "snow-dates.csv"
WINTERS = DATA / "ghcn-winters.csv"

# ERA5-Land hour (UTC) = 06:00 local standard time, current offsets (CRITERIA.md)
UTC_OFFSET = {"Vienna": 1, "Warsaw": 1, "Kaliningrad": 2, "Kyiv": 2, "Vilnius": 2, "Riga": 2,
              "Tallinn": 2, "Yekaterinburg": 5, "Almaty": 6, "Astana": 6}  # others +3


NAT_WINTERS = DATA / "national-winters.csv"
WSTAT = {}  # (city, source, station, winter_from_nov) -> [valid days, days >= 1 cm], Nov-Mar


def wstat(city, source, station, y, m, depth):
    """Count a valid daily value of a national series in its winter (Nov of y to Mar of y+1)."""
    if m not in (11, 12, 1, 2, 3):
        return
    w = y if m >= 11 else y - 1
    c = WSTAT.setdefault((city, source, station, w), [0, 0])
    c[0] += 1
    c[1] += depth >= 1


def wanted(city, month, day):
    if JAN1:  # CRITERIA.md, "1 January": the morning of 1 January only
        return month == 1 and day == 1
    return ((month == 12 and day == 31) or (city == "Vienna" and month == 12 and day == 24)
            or (city == "Moscow" and month == 1 and day == 1))


def stations():
    return [r for r in csv.DictReader(l for l in (ROOT / "data" / "stations.csv").open(encoding="utf-8")
                                      if not l.startswith("#"))]


def row(city, source, station, date, depth, status, obs_day=""):
    cover = "" if depth == "" else int(float(depth) >= 1)
    return (city, source, station, date, depth, cover, status, obs_day)


def ecad(st):
    for r in st:
        if not r["ecad"]:
            continue
        path = RAW / "ecad" / ("SD_STAID%06d.txt" % int(r["ecad"]))
        for line in path.read_text(encoding="latin-1").splitlines():
            p = [x.strip() for x in line.split(",")]
            if len(p) != 5 or not p[2].isdigit() or len(p[2]) != 8:
                continue
            y, m, d = int(p[2][:4]), int(p[2][4:6]), int(p[2][6:])
            ok = p[4] == "0" and p[3] != "-9999"
            # SOUID >= 900000: "Synoptical message from GTS" pieces of the blend
            src = "ecad_gts" if int(p[1]) >= 900000 else "ecad"
            if ok and src == "ecad":
                wstat(r["city"], src, r["ecad"], y, m, int(p[3]))
            if not wanted(r["city"], m, d):
                continue
            yield row(r["city"], src, "%s:%s" % (r["ecad"], p[1]), "%04d-%02d-%02d" % (y, m, d),
                      int(p[3]) if ok else "", "value" if ok else "missing")


def ghcn(st, winters):
    obs_el = {"TMAX", "TMIN", "TAVG", "PRCP"}
    for r in st:
        if not r["ghcn"]:
            continue
        sid = r["ghcn"]
        path = RAW / "ghcn" / ("%s.dly" % sid)
        snwd, flagged, obs = {}, set(), set()
        count = {}
        for line in path.read_text(encoding="latin-1").splitlines():
            y, m, el = int(line[11:15]), int(line[15:17]), line[17:21]
            if el != "SNWD" and el not in obs_el:
                continue
            for d in range(1, 32):
                o = 21 + (d - 1) * 8
                v, qflag, sflag = int(line[o:o + 5]), line[o + 6], line[o + 7]
                if v == -9999:
                    continue
                if el == "SNWD":
                    if sflag != "S":  # E = ECA&D copy; others not used
                        continue
                    if not qflag.strip() and m in (11, 12, 1, 2, 3):
                        w = y if m >= 11 else y - 1  # winter named by its November
                        count[w] = count.get(w, 0) + 1
                if not wanted(r["city"], m, d):
                    continue
                key = (y, m, d)
                if el == "SNWD":
                    if qflag.strip():
                        flagged.add(key)
                    else:
                        snwd[key] = v / 10.0  # mm -> cm
                elif not qflag.strip():
                    obs.add(key)
        for w in sorted(count):
            winters.append((r["city"], sid, w, count[w]))
        for key in sorted(set(snwd) | flagged | obs):
            y, m, d = key
            date = "%04d-%02d-%02d" % key
            if key in snwd:
                yield row(r["city"], "ghcn", sid, date, snwd[key], "value", int(key in obs))
            else:
                yield row(r["city"], "ghcn", sid, date, "", "flagged" if key in flagged else "missing",
                          int(key in obs))


def hsdsd(st):
    zf = zipfile.ZipFile(RAW / "hsdsd" / "soviet_snow_depth.zip")
    for r in st:
        if not r["hsdsd"]:
            continue
        text = zf.read("soviet_snow_depth/daily_data/dat%s.dat" % r["hsdsd"]).decode("latin-1")
        for line in text.splitlines():
            p = line.split(",")
            if len(p) < 9:
                continue
            y, m, d = int(p[0]), int(p[1]), int(p[2])
            sd = int(p[7])
            code = p[8].rjust(2)
            sdc = 0 if code[0] == " " else int(code[0])
            sdq = int(code[1])
            ok = sdq == 0 and sdc not in (5, 9) and sd != 999
            if ok and sdc in (1, 2, 3, 4):
                sd = 0
            if ok:
                wstat(r["city"], "hsdsd", r["hsdsd"], y, m, sd)
            if not wanted(r["city"], m, d):
                continue
            yield row(r["city"], "hsdsd", r["hsdsd"], "%04d-%02d-%02d" % (y, m, d),
                      sd if ok else "", "value" if ok else "missing")


def imgw(st):
    for r in st:
        if not r["imgw"]:
            continue
        seen = {}
        for z in sorted((RAW / "imgw").glob("*_375_s.zip")):
            with zipfile.ZipFile(z) as zf:
                for name in zf.namelist():
                    if not name.startswith("s_d_375"):
                        continue
                    for p in csv.reader(io.TextIOWrapper(zf.open(name), encoding="cp1250")):
                        y, m, d = int(p[2]), int(p[3]), int(p[4])
                        val, status = p[16].strip(), p[17].strip()
                        if status == "9":
                            depth, ok = 0, True
                        elif status == "" and val != "":
                            depth, ok = int(float(val)), True
                        else:
                            depth, ok = "", False
                        seen["%04d-%02d-%02d" % (y, m, d)] = (depth, ok)
        for date in sorted(seen):
            depth, ok = seen[date]
            y, m, d = int(date[:4]), int(date[5:7]), int(date[8:])
            if ok:
                wstat(r["city"], "imgw", r["imgw"], y, m, depth)
            if not wanted(r["city"], m, d):
                continue
            yield row(r["city"], "imgw", r["imgw"], date, depth, "value" if ok else "missing")


def lhmt():
    for path in sorted((RAW / "lhmt").glob("vilniaus-ams-*-%s.json" % MMDD)):
        js = json.loads(path.read_text(encoding="utf-8"))
        date = path.stem[len("vilniaus-ams-"):]
        v = [o.get("snowDepth") for o in js["observations"] if o["observationTimeUtc"] == date + " 06:00:00"]
        ok = bool(v) and v[0] is not None
        yield row("Vilnius", "lhmt", "vilniaus-ams", date, v[0] if ok else "", "value" if ok else "missing")


def rihmi(st):
    """RIHMI data set description: H cm (9999 rejected); Q1 0 ok, 1-3 no snow or < 0.5 cm,
    9 not observed; Q2, Q3 = 1 suspicious. Rules: CRITERIA.md, "RIHMI added"."""
    city = {r["rihmi"]: r["city"] for r in st if r.get("rihmi")}
    paths = sorted((RAW / "rihmi").glob("snow-daily-*.zip"))
    if not paths:
        return
    with zipfile.ZipFile(paths[-1]) as zf:
        name = [n for n in zf.namelist() if n.startswith("wr")][0]
        for line in zf.read(name).decode("cp1251").splitlines():
            p = [x.strip() for x in line.split(";")]
            if len(p) != 9 or p[0] not in city:
                continue
            c = city[p[0]]
            y, m, d = int(p[1]), int(p[2]), int(p[3])
            h, q1, q2, q3 = p[4], p[6], p[7], p[8]
            ok = h not in ("", "9999") and q1 != "9" and q2 == "0" and q3 == "0"
            depth = (0 if q1 in ("1", "2", "3") else int(h)) if ok else ""
            if ok:
                wstat(c, "rihmi", p[0], y, m, depth)
            if not wanted(c, m, d):
                continue
            yield row(c, "rihmi", p[0], "%04d-%02d-%02d" % (y, m, d), depth, "value" if ok else "missing")


LETTER_CITY = {"26702": "Kaliningrad", "26850": "Minsk", "33345": "Kyiv", "34730": "Rostov-on-Don"}


def rihmi_letter():
    """RIHMI-WDC file sent by letter (CRITERIA.md, "RIHMI letter folded into the series"):
    same layout and rule as rihmi(); one row per 31 December, so no winter statistics.
    The 1 January values came in a second letter on 2026-12-17 (CRITERIA.md, section of
    that day), files-0101/, one row per 1 January."""
    folder, md = ("files-0101", ("1", "1")) if JAN1 else ("files", ("12", "31"))
    if not (RAW / "rihmi-letter" / folder).is_dir():
        print("warning: data/raw/rihmi-letter/%s missing (sent by RIHMI-WDC, not in git); the series is built "
              "without the letter, so Kaliningrad, Rostov-on-Don, Minsk and Kyiv differ from results/" % folder,
              file=sys.stderr)
        return
    for path in sorted((RAW / "rihmi-letter" / folder).glob("*.csv")):
        for line in path.read_text(encoding="cp1251").splitlines()[1:]:
            p = [x.strip() for x in line.split(";")]
            if len(p) != 9 or p[0] not in LETTER_CITY or (p[2], p[3]) != md:
                continue
            h, q1, q2, q3 = p[4], p[6], p[7], p[8]
            ok = h not in ("", "9999") and q1 != "9" and q2 == "0" and q3 == "0"
            depth = (0 if q1 in ("1", "2", "3") else int(h)) if ok else ""
            yield row(LETTER_CITY[p[0]], "rihmi_letter", p[0], "%04d-%02d-%02d" % (int(p[1]), int(md[0]), int(md[1])), depth,
                      "value" if ok else "missing")


def reanalysis():
    path = RAW / "openmeteo" / ("era5_land_jan1.jsonl" if JAN1 else "era5_land.jsonl")
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        js = json.loads(line)
        hour = 6 - UTC_OFFSET.get(js["city"], 3)
        t = js["time"].index("%sT%02d:00" % (js["date"], hour))
        v = js["snow_depth_m"][t]
        ok = v is not None
        yield row(js["city"], "era5_land", "%.3f,%.3f" % (js["grid_lat"], js["grid_lon"]), js["date"],
                  round(v * 100, 1) if ok else "", "value" if ok else "missing")


# IMS grids (NSIDC G02156 user guide; checked against imslat/imslon_24km.bin)
def ims_cell(res, lat, lon):
    """(row counted from the first data line of the ASCII file, column)."""
    p, l = math.radians(lat), math.radians(lon + 80)
    if res == "24km":  # sphere R = 6371200 m, true at 60N; cell edges from user guide Table 5
        rho = 6371200 * (1 + math.sin(math.radians(60))) * math.cos(p) / (1 + math.sin(p))
        x, y, cell, n = rho * math.sin(l), -rho * math.cos(l), 23684.997, 1024
        col, row_top = int((x + 12126597.0) // cell), int((12126840.0 - y) // cell)
    else:  # 4 km, WGS84 polar stereographic variant B, true at 60N, UL corner -12288000, 12288000
        a, b = 6378137.0, 6356752.314245
        e = math.sqrt(1 - (b / a) ** 2)

        def t(q):
            return math.tan(math.pi / 4 - q / 2) / ((1 - e * math.sin(q)) / (1 + e * math.sin(q))) ** (e / 2)

        pc = math.radians(60)
        mc = math.cos(pc) / math.sqrt(1 - (e * math.sin(pc)) ** 2)
        rho = a * mc * t(p) / t(pc)
        x, y, n = rho * math.sin(l), -rho * math.cos(l), 6144
        col, row_top = int((x + 12288000) // 4000), int((12288000 - y) // 4000)
    return n - 1 - row_top, col  # ASCII data start at the lower left corner


def ims_grid(path, n):
    lines = gzip.open(path).read().decode("ascii").splitlines()
    packed = [l for l in lines if len(l) == n and l.strip().isdigit()]
    if len(packed) == n:
        return packed
    # unpacked form: values separated by spaces, 164 = sea ice, 165 = snow
    i = max(k for k, l in enumerate(lines) if "Dim Units" in l) + 1
    vals = " ".join(lines[i:]).split()
    vals = ["4" if v == "165" else "3" if v == "164" else v for v in vals]
    assert len(vals) == n * n, (path, len(vals))
    return ["".join(vals[k * n:(k + 1) * n]) for k in range(n)]


def ims(cities):
    out = []
    for res, n in (("24km", 1024), ("4km", 6144)):
        for path in sorted((RAW / "ims" / res).glob("ims*.asc.gz")):
            y, doy = int(path.name[3:7]), int(path.name[7:10])
            if (JAN1 and doy not in (1, 2)) or (not JAN1 and doy == 2):
                continue  # 1 January run: files named 1 and 2 January; 31 December run: not 2 January
            grid = ims_grid(path, n)
            if not any("2" in line for line in grid):
                continue  # old unpacked form (1997): snow-free land and sea both 0 (CRITERIA)
            for c in cities:
                r, col = ims_cell(res, c["lat"], c["lon"])
                v = grid[r][col]
                if JAN1:  # file named 1 January = ims, named 2 January = ims_jan2 (sensitivity)
                    src, date = ("ims" if doy == 1 else "ims_jan2"), "%04d-01-01" % y
                elif doy == 1:
                    src, date = "ims_jan1", "%04d-12-31" % (y - 1)
                else:
                    src, date = "ims", "%04d-12-31" % y
                if v in "24":
                    out.append((c["city"], src, "%s:%s" % (res, path.name), date, "", int(v == "4"), "value", ""))
                else:  # sea, sea ice or outside: no land value for this cell
                    out.append((c["city"], src, "%s:%s" % (res, path.name), date, "", "", "missing", ""))
    return out


def main():
    st = stations()
    cities = [dict(r, lat=float(r["lat"]), lon=float(r["lon"]))
              for r in csv.DictReader(l for l in (ROOT / "data" / "cities.csv").open(encoding="utf-8")
                                      if not l.startswith("#"))]
    winters = []
    rows = []
    for gen in (ecad(st), ghcn(st, winters), hsdsd(st), imgw(st), lhmt(), rihmi(st), rihmi_letter(), reanalysis()):
        rows.extend(gen)
    rows.extend(ims(cities))
    rows.sort(key=lambda r: (r[0], r[1], r[3]))
    DATA.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["city", "source", "station", "date", "depth_cm", "cover", "status", "obs_day"])
        w.writerows(rows)
    with WINTERS.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["city", "station", "winter_from_nov", "snwd_values_nov_mar"])
        w.writerows(winters)
    with NAT_WINTERS.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["city", "source", "station", "winter_from_nov", "valid_days_nov_mar", "days_ge_1cm"])
        w.writerows([*k, *v] for k, v in sorted(WSTAT.items()))
    print(OUT, len(rows), WINTERS, len(winters))


if __name__ == "__main__":
    main()
