"""Download every open daily snow depth source for the 22 cities (21 + Vienna).

Writes raw files under data/raw/ (not in git) and a manifest with URL, size,
sha256 and download time to data/manifest.tsv (in git). Rerunning skips
files that are already there, so an interrupted run continues.

Sources (see CRITERIA.md, "Sources"):
  geonames   city coordinates (cities15000, CC BY 4.0)
  ecad       ECA&D blend snow depth (SD), files taken from ECA_blend_sd.zip
             with HTTP range requests, so the 1 GB archive is not downloaded
  ghcn       GHCN-Daily station files (.dly)
  hsdsd      NSIDC G01092 Historical Soviet Daily Snow Depth (zip)
  imgw       IMGW public synop daily data, Warsaw-Okecie (station 375)
  lhmt       Lithuanian Hydrometeorological Service API, Vilniaus AMS, hourly
             observations on 31 December 2016-2025 (CC BY-SA 4.0)
  ims        NSIDC G02156 IMS daily snow cover, files named 31 December and
             1 January: 24 km 1997-2003, 4 km 2004-2025 (plus 24 km
             lat/lon grid)
  openmeteo  ERA5-Land snow depth through the Open-Meteo archive API,
             hourly values for 31 December (and 24 December for Vienna)

With NYS_DAY=0101 (CRITERIA.md, "1 January"): lhmt fetches 1 January
2017-2026, ims adds the files named 2 January, openmeteo writes 1 January
(night y = 1 January y+1) to era5_land_jan1.jsonl.

Usage: python -I src/fetch.py [source ...]   (default: all)
"""
import csv
import datetime as dt
import hashlib
import io
import json
import math
import re
import sys
import time
import urllib.request
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from day import JAN1  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
MANIFEST = ROOT / "data" / "manifest.tsv"
UA = {"User-Agent": "snow-research-script/1.0 (non-commercial)"}
MAX_KM = 25.0

# city, country, GeoNames id (cities15000)
CITIES = [
    ("Minsk", "BY", 625144), ("Brest", "BY", 629634), ("Grodno", "BY", 627904),
    ("Gomel", "BY", 627907), ("Mogilev", "BY", 625665), ("Vitebsk", "BY", 620127),
    ("Moscow", "RU", 524901), ("Saint Petersburg", "RU", 498817),
    ("Voronezh", "RU", 472045), ("Rostov-on-Don", "RU", 501175),
    ("Nizhny Novgorod", "RU", 520555), ("Kaliningrad", "RU", 554234),
    ("Kazan", "RU", 551487), ("Yekaterinburg", "RU", 1486209),
    ("Kyiv", "UA", 703448), ("Vilnius", "LT", 593116), ("Riga", "LV", 456172),
    ("Tallinn", "EE", 588409), ("Warsaw", "PL", 756135),
    ("Almaty", "KZ", 1526384), ("Astana", "KZ", 1526273), ("Vienna", "AT", 2761369),
]
# 21 cities chosen by the owner plus Vienna (check against GeoSphere Austria) = 22


def log_manifest(url, path, note=""):
    data = path.read_bytes()
    row = [dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), url,
           str(path.relative_to(ROOT)).replace("\\", "/"), str(len(data)),
           hashlib.sha256(data).hexdigest(), note]
    new = not MANIFEST.exists()
    with MANIFEST.open("a", encoding="utf-8", newline="") as f:
        if new:
            f.write("downloaded_utc\turl\tpath\tbytes\tsha256\tnote\n")
        f.write("\t".join(row) + "\n")


def get(url, path, note="", tries=5):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.stat().st_size > 0:
        return path
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=300) as r:
                data = r.read()
            path.write_bytes(data)
            log_manifest(url, path, note)
            return path
        except Exception as e:  # network errors: retry with backoff
            print("retry", i + 1, url, e, flush=True)
            time.sleep(5 * (i + 1))
    raise SystemExit("failed: " + url)


def km(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * 6371.0 * math.asin(math.sqrt(h))


def cities():
    out = ROOT / "data" / "cities.csv"
    z = get("https://download.geonames.org/export/dump/cities15000.zip",
            RAW / "geonames" / "cities15000.zip", "GeoNames, CC BY 4.0")
    rows = {}
    with zipfile.ZipFile(z) as zf:
        for line in io.TextIOWrapper(zf.open("cities15000.txt"), encoding="utf-8"):
            p = line.rstrip("\n").split("\t")
            rows[int(p[0])] = (float(p[4]), float(p[5]), p[1])
    res = []
    for name, cc, gid in CITIES:
        lat, lon, gname = rows[gid]
        res.append({"city": name, "country": cc, "geonameid": gid, "geonames_name": gname,
                    "lat": lat, "lon": lon})
    with out.open("w", encoding="utf-8", newline="") as f:
        f.write("# City centres from GeoNames cities15000 (CC BY 4.0), see data/manifest.tsv\n")
        w = csv.DictWriter(f, fieldnames=list(res[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(res)
    return res


def dms(s):
    sign = -1 if s.strip().startswith("-") else 1
    d, m, sec = [float(x) for x in s.strip().lstrip("+-").split(":")]
    return sign * (d + m / 60 + sec / 3600)


class RangeFile(io.RawIOBase):
    """Read-only file over HTTP range requests (for one member of a big zip)."""

    def __init__(self, url):
        self.url, self.pos = url, 0
        req = urllib.request.Request(url, method="HEAD", headers=UA)
        with urllib.request.urlopen(req, timeout=120) as r:
            self.size = int(r.headers["Content-Length"])
            self.etag = r.headers.get("ETag", "").strip('"')
            self.modified = r.headers.get("Last-Modified", "")

    def seekable(self):
        return True

    def readable(self):
        return True

    def tell(self):
        return self.pos

    def seek(self, off, whence=0):
        self.pos = off if whence == 0 else (self.pos + off if whence == 1 else self.size + off)
        return self.pos

    def readinto(self, b):
        if self.pos >= self.size or not len(b):
            return 0
        end = min(self.size, self.pos + len(b)) - 1
        req = urllib.request.Request(self.url, headers={**UA, "Range": "bytes=%d-%d" % (self.pos, end)})
        with urllib.request.urlopen(req, timeout=300) as r:
            data = r.read()
        b[:len(data)] = data
        self.pos += len(data)
        return len(data)


def ecad(cs):
    base = "https://knmi-ecad-assets-prd.s3.amazonaws.com/download/"
    st = get(base + "ECA_blend_station_sd.txt", RAW / "ecad" / "ECA_blend_station_sd.txt", "ECA&D")
    get(base + "ECA_blend_source_sd.txt", RAW / "ecad" / "ECA_blend_source_sd.txt", "ECA&D")
    stations = []
    for line in st.read_text(encoding="latin-1").splitlines():
        p = line.split(",")
        if len(p) == 6 and p[0].strip().isdigit():
            stations.append((int(p[0]), p[1].strip(), p[2].strip(), dms(p[3]), dms(p[4])))
    pick = []
    for c in cs:
        for sid, name, cc, lat, lon in stations:
            d = km((c["lat"], c["lon"]), (lat, lon))
            if d <= MAX_KM:
                pick.append((c["city"], sid, name, round(d, 1)))
    rf = RangeFile(base + "ECA_blend_sd.zip")
    zf = zipfile.ZipFile(io.BufferedReader(rf, buffer_size=1 << 20))
    names = set(zf.namelist())
    for city, sid, name, d in pick:
        member = "SD_STAID%06d.txt" % sid
        path = RAW / "ecad" / member
        if member in names and not path.exists():
            path.write_bytes(zf.read(member))
            log_manifest(base + "ECA_blend_sd.zip#" + member, path,
                         "ECA&D blend SD, zip ETag %s, Last-Modified %s" % (rf.etag, rf.modified))
    write_pick("ecad", pick)


def write_pick(source, pick):
    out = ROOT / "data" / ("stations-%s.csv" % source)
    with out.open("w", encoding="utf-8", newline="") as f:
        f.write("city,station_id,station_name,km_from_centre\n")
        for row in pick:
            f.write(",".join('"%s"' % x if isinstance(x, str) and "," in x else str(x) for x in row) + "\n")


def ghcn(cs):
    base = "https://www.ncei.noaa.gov/pub/data/ghcn/daily/"
    st = get(base + "ghcnd-stations.txt", RAW / "ghcn" / "ghcnd-stations.txt", "GHCN-Daily")
    get(base + "ghcnd-version.txt", RAW / "ghcn" / "ghcnd-version.txt", "GHCN-Daily version at download")
    inv = get(base + "ghcnd-inventory.txt", RAW / "ghcn" / "ghcnd-inventory.txt", "GHCN-Daily")
    has_snwd = {l[0:11] for l in inv.read_text(encoding="latin-1").splitlines() if l[31:35] == "SNWD"}
    pick = []
    for line in st.read_text(encoding="utf-8").splitlines():
        sid = line[0:11]
        if sid not in has_snwd:
            continue
        lat, lon = float(line[12:20]), float(line[21:30])
        for c in cs:
            d = km((c["lat"], c["lon"]), (lat, lon))
            if d <= MAX_KM:
                pick.append((c["city"], sid, line[41:71].strip(), round(d, 1)))
    for city, sid, name, d in pick:
        get(base + "all/%s.dly" % sid, RAW / "ghcn" / ("%s.dly" % sid), "GHCN-Daily")
    write_pick("ghcn", pick)


def hsdsd(cs):
    z = get("https://noaadata.apps.nsidc.org/NOAA/G01092/soviet_snow_depth.zip",
            RAW / "hsdsd" / "soviet_snow_depth.zip", "NSIDC G01092 v2, doi:10.7265/N5JW8BS3")
    with zipfile.ZipFile(z) as zf:
        toc = zf.read("soviet_snow_depth/ctoc.wmo").decode("latin-1").splitlines()
    pick = []
    for line in toc:
        p = line.split()
        if len(p) < 4 or not p[0].isdigit():
            continue
        lat = float(p[1][:-1]) * (1 if p[1].endswith("N") else -1)
        lon = float(p[2][:-1]) * (1 if p[2].endswith("E") else -1)
        name = " ".join(p[4:])
        for c in cs:
            d = km((c["lat"], c["lon"]), (lat, lon))
            if d <= MAX_KM:
                pick.append((c["city"], p[0], name, round(d, 1)))
    write_pick("hsdsd", pick)


def imgw():
    base = "https://danepubliczne.imgw.pl/data/dane_pomiarowo_obserwacyjne/dane_meteorologiczne/dobowe/synop/"
    periods = ["%d_%d" % (y, y + 4) for y in range(1966, 2000, 5)] + [str(y) for y in range(2001, 2026)]
    for p in periods:
        name = "%s_375_s.zip" % p
        get(base + p + "/" + name, RAW / "imgw" / name, "IMGW-PIB public data")
    write_pick("imgw", [("Warsaw", "352200375", "WARSZAWA-OKECIE", "")])


def lhmt():
    base = "https://api.meteo.lt/v1/stations/vilniaus-ams/observations/"
    for y in range(2016, 2026):
        d = "%d-01-01" % (y + 1) if JAN1 else "%d-12-31" % y
        get(base + d, RAW / "lhmt" / ("vilniaus-ams-%s.json" % d),
            "LHMT api.meteo.lt, CC BY-SA 4.0, source: Lithuanian Hydrometeorological Service")
        time.sleep(1)
    get("https://api.meteo.lt/v1/stations/vilniaus-ams", RAW / "lhmt" / "vilniaus-ams.json", "LHMT station")


def ims():
    base = "https://noaadata.apps.nsidc.org/NOAA/G02156/"
    note = "NSIDC G02156 v1, U.S. National Ice Center 2008, doi:10.7265/N52R3PMC"
    for f in ("imslat_24km.bin.gz", "imslon_24km.bin.gz", "G02156_missing_files.txt"):
        get(base + "metadata/" + f, RAW / "ims" / f, note)
    listing = {}

    def names(res, year):
        if (res, year) not in listing:
            with urllib.request.urlopen(urllib.request.Request("%s%s/%d/" % (base, res, year), headers=UA),
                                        timeout=120) as r:
                html = r.read().decode("latin-1")
            listing[(res, year)] = sorted(set(re.findall(r'(ims\d{7}[^"<>]*?\.asc\.gz)', html)))
        return listing[(res, year)]

    for y in range(1997, 2026):
        res = "24km" if y < 2004 else "4km"
        days = [(y, (dt.date(y, 12, 31) - dt.date(y, 1, 1)).days + 1), (y + 1, 1)] + ([(y + 1, 2)] if JAN1 else [])
        for yy, doy in days:
            pref = "ims%d%03d" % (yy, doy)
            hit = [n for n in names(res, yy) if n.startswith(pref)]
            if not hit:
                print("IMS missing", res, pref, flush=True)
                continue
            get("%s%s/%d/%s" % (base, res, yy, hit[0]), RAW / "ims" / res / hit[0], note)


def openmeteo(cs):
    out = RAW / "openmeteo"
    out.mkdir(parents=True, exist_ok=True)
    # ERA5 (0.25 deg) is not served with snow_depth by Open-Meteo (returns null); ERA5-Land is.
    for model, first in (("era5_land", 1950),):
        path = out / ("%s%s.jsonl" % (model, "_jan1" if JAN1 else ""))
        done = set()
        if path.exists():
            for line in path.read_text(encoding="utf-8").splitlines():
                r = json.loads(line)
                done.add((r["city"], r["date"]))
        with path.open("a", encoding="utf-8", newline="") as f:
            for c in cs:
                for y in range(first, 2026):
                    dates = (["%d-01-01" % (y + 1)] if JAN1 else
                             ["%d-12-31" % y] + (["%d-12-24" % y] if c["city"] == "Vienna" else []))
                    for d in dates:
                        if (c["city"], d) in done:
                            continue
                        url = ("https://archive-api.open-meteo.com/v1/archive?latitude=%.5f&longitude=%.5f"
                               "&start_date=%s&end_date=%s&hourly=snow_depth&timezone=GMT&models=%s"
                               % (c["lat"], c["lon"], d, d, model))
                        for i in range(6):
                            try:
                                with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
                                    js = json.loads(r.read())
                                break
                            except Exception as e:
                                print("retry", i + 1, c["city"], d, model, e, flush=True)
                                time.sleep(20 * (i + 1))
                        else:
                            raise SystemExit("failed: " + url)
                        f.write(json.dumps({"city": c["city"], "date": d, "model": model, "url": url,
                                            "grid_lat": js.get("latitude"), "grid_lon": js.get("longitude"),
                                            "elevation": js.get("elevation"),
                                            "time": js["hourly"]["time"],
                                            "snow_depth_m": js["hourly"]["snow_depth"]}) + "\n")
                        f.flush()
                        time.sleep(0.3)
        log_manifest("https://archive-api.open-meteo.com/v1/archive (models=%s)" % model, path,
                     "Open-Meteo archive API, data CC BY 4.0; ERA5 / ERA5-Land, Copernicus")


def main():
    want = sys.argv[1:] or ["geonames", "ecad", "ghcn", "hsdsd", "imgw", "lhmt", "ims", "openmeteo"]
    cs = cities()
    if "ecad" in want:
        ecad(cs)
    if "ghcn" in want:
        ghcn(cs)
    if "hsdsd" in want:
        hsdsd(cs)
    if "imgw" in want:
        imgw()
    if "lhmt" in want:
        lhmt()
    if "ims" in want:
        ims()
    if "openmeteo" in want:
        openmeteo(cs)
    print("done", want, flush=True)


if __name__ == "__main__":
    main()
