"""Download raw SYNOP reports of 31 December, 03 to 09 UTC, 2000-2025, from
the OGIMET archive (getsynop), by WMO block: 26 and 33 (Belarus, the Baltic
states, north-west Russia, Ukraine), 34 (Rostov on Don, Voronezh), 35
(Astana), 36 (Almaty). OGIMET takes one station pattern per request.

OGIMET refuses requests that come too fast (HTTP 501), so the script waits
about a minute between requests and backs off on refusal. Each block-year
is saved to data/raw/ogimet/<block>_<year>.txt and skipped on a rerun; at
the end all are joined into data/raw/ogimet/synop-1231.txt, the input of
src/ogimet_snow.py.

With NYS_DAY=0101 the reports of 1 January (night y = 1 January y+1) are
fetched into <block>_<year>_jan1.txt and joined into synop-0101.txt.

Usage: python -I src/fetch_ogimet.py [block ...]   (default: all blocks)
"""
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from day import JAN1  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw" / "ogimet"
URL = "https://www.ogimet.com/cgi-bin/getsynop?block={b}&begin={y}12310300&end={y}12310900"
if JAN1:  # night y: reports of 1 January y+1 (CRITERIA.md, "1 January")
    URL = "https://www.ogimet.com/cgi-bin/getsynop?block={b}&begin={y1}01010300&end={y1}01010900"
SUFFIX = "_jan1" if JAN1 else ""
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140 Safari/537.36"
BLOCKS = ("26", "33", "34", "35", "36")
YEARS = range(2000, 2026)


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except OSError as e:
        return 0, str(e)


def main():
    RAW.mkdir(parents=True, exist_ok=True)
    blocks = sys.argv[1:] or BLOCKS
    gap = 60
    for y in YEARS:
        for b in blocks:
            f = RAW / ("%s_%d%s.txt" % (b, y, SUFFIX))
            if f.exists() and f.stat().st_size > 100:
                continue
            while True:
                status, text = get(URL.format(b=b, y=y, y1=y + 1))
                if status == 200 and len(text) > 100:
                    f.write_text(text, encoding="utf-8")
                    print(b, y, "ok", len(text), flush=True)
                    gap = max(60, gap - 10)
                    time.sleep(gap)
                    break
                print(b, y, "refused", status, flush=True)
                gap = min(300, gap + 60)
                time.sleep(gap)
    with (RAW / ("synop-0101.txt" if JAN1 else "synop-1231.txt")).open("w", encoding="utf-8") as out:
        for y in YEARS:
            for b in BLOCKS:
                f = RAW / ("%s_%d%s.txt" % (b, y, SUFFIX))
                if f.exists():
                    out.write(f.read_text(encoding="utf-8").strip() + "\n")


if __name__ == "__main__":
    main()
