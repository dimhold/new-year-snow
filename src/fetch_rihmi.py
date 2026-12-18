"""Download daily snow cover (RIHMI-WDC, AISORI-M, data set "SNOW - Снежный покров",
section "Сутки") for our stations, 1950-2025, into data/raw/rihmi/.

AISORI-M needs a free user account. The login is read from a local file that
is never committed (default: aisori.local in the repository root, lines "login=..." and
"password=..."); pass another path as the first argument.

The site is a PrimeFaces (Jakarta Faces) application; this script replays the
same requests the browser sends: log in, choose the data set and stations,
take every element ("Все"), run the query, download the ZIP.

Usage: python -I src/fetch_rihmi.py [credentials-file]
"""
import http.cookiejar
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fetch  # noqa: E402  (manifest helper)

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw" / "rihmi"
BASE = "http://aisori-m.meteo.ru"
# WMO indexes of our cities present in the SNOW data set (Kaliningrad and
# Rostov-on-Don are not in it; Brest is the only non-Russian station)
STATIONS = ["26063", "27459", "27595", "27612", "28440", "34123", "33008"]
YEARS = (1950, 2025)


class Client:
    def __init__(self, cookies):
        self.cj = http.cookiejar.MozillaCookieJar(str(cookies))
        self.op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(self.cj))
        self.op.addheaders = [("User-Agent", "Mozilla/5.0 (research script)")]

    def get(self, path):
        r = self.op.open(BASE + path, timeout=120)
        return r.geturl(), r.read().decode("utf-8", "replace")

    def post(self, path, pairs, ajax=False):
        req = urllib.request.Request(BASE + path, data=urllib.parse.urlencode(pairs).encode())
        if ajax:
            req.add_header("Faces-Request", "partial/ajax")
            req.add_header("X-Requested-With", "XMLHttpRequest")
        r = self.op.open(req, timeout=600)
        return r, r.read()

    def ajax(self, path, pairs, source, execute, render=None):
        pairs = list(pairs) + [("jakarta.faces.partial.ajax", "true"), ("jakarta.faces.source", source),
                               ("jakarta.faces.partial.execute", execute), (source, source)]
        if render:
            pairs.append(("jakarta.faces.partial.render", render))
        _, body = self.post(path, pairs, ajax=True)
        return body.decode("utf-8", "replace")


def viewstate(t, old=None):
    m = re.search(r'ViewState:0"><!\[CDATA\[([^\]]+)\]\]>', t) or \
        re.search(r'name="jakarta.faces.ViewState"[^>]*value="([^"]+)"', t)
    return m.group(1) if m else old


def main():
    cred = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "aisori.local"
    c = dict(l.strip().split("=", 1) for l in cred.read_text(encoding="utf-8").splitlines() if "=" in l)
    RAW.mkdir(parents=True, exist_ok=True)
    cl = Client(RAW / "cookies.txt")

    # log in
    _, t = cl.get("/aisori-m/index0.xhtml")
    r, body = cl.post("/aisori-m/index0.xhtml", [
        ("j_idt12", "j_idt12"), ("j_idt12:usr", c["login"]), ("j_idt12:pwd", c["password"]),
        ("j_idt12:email", ""), ("j_idt12:j_idt26", ""), ("jakarta.faces.ViewState", viewstate(t))])
    t = body.decode("utf-8", "replace")
    assert r.geturl().endswith("index1.xhtml"), "login failed"
    r, body = cl.post("/aisori-m/index1.xhtml", [("form1", "form1"), ("form1:newbut1", ""),
                                                 ("jakarta.faces.ViewState", viewstate(t))])
    t = body.decode("utf-8", "replace")

    # data set and stations
    base = [("form1", "form1"), ("form1:razbd", "Сутки"), ("form1:istd", "SNOW - Снежный покров")]
    vs = viewstate(t)
    x = cl.ajax("/aisori-m/select.xhtml", base + [("jakarta.faces.ViewState", vs),
                                                 ("jakarta.faces.behavior.event", "valueChange"),
                                                 ("jakarta.faces.partial.event", "change")],
                "form1:istd", "form1:istd", "form1:hlist1 form1:hlist2")
    vs = viewstate(x, vs)
    sel = [o for o in re.findall(r'<option value="([^"]*)"', x) if o[:5] in STATIONS]
    assert len(sel) == len(STATIONS), sel
    x = cl.ajax("/aisori-m/select.xhtml", base + [("form1:hlist1_input", o) for o in sel] +
                [("jakarta.faces.ViewState", vs)], "form1:p1stsel1", "form1", "form1:hlist1 form1:hlist2")
    vs = viewstate(x, vs)
    chosen = re.findall(r'<option value="([^"]*)"', x[x.find('id="form1:hlist2"'):])
    r, body = cl.post("/aisori-m/select.xhtml", base + [("form1:hlist2_input", o) for o in chosen] +
                      [("form1:okbut1", ""), ("jakarta.faces.ViewState", vs)])
    t = body.decode("utf-8", "replace")

    # query: years, ";" delimiter, quality flags included, every element
    def fields(extra=()):
        return [("form2", "form2"), ("form2:seldelim", "1"), ("form2:selvarz_input", "Суточные данные"),
                ("form2:j_idt36:0:j_idt40", str(YEARS[0])), ("form2:j_idt36:0:j_idt42", str(YEARS[1])),
                ("form2:j_idt36:1:j_idt40", ""), ("form2:j_idt36:1:j_idt42", ""),
                ("form2:j_idt36:2:j_idt40", ""), ("form2:j_idt36:2:j_idt42", ""),
                ("form2:rbut", "false"), ("form2:qchb_input", "on")] + list(extra)
    vs = viewstate(t)
    x = cl.ajax("/aisori-m/conditions.xhtml", fields() + [("jakarta.faces.ViewState", vs)],
                "form2:cb1", "form2", "form2:flist2")
    vs = viewstate(x, vs)
    params = re.findall(r'<option value="([^"]*)"', x)
    x = cl.ajax("/aisori-m/conditions.xhtml", fields([("form2:flist2_input", p) for p in params]) +
                [("jakarta.faces.ViewState", vs)], "form2:j_idt50", "form2")
    vs = viewstate(x, vs)
    for _ in range(1800):
        time.sleep(1)
        x = cl.ajax("/aisori-m/conditions.xhtml", [("j_idt59", "j_idt59"), ("jakarta.faces.ViewState", vs)],
                    "j_idt59:poll", "j_idt59:poll", "j_idt59:but1close j_idt59:butres1")
        vs = viewstate(x, vs)
        m = re.search(r'id="j_idt59:butres1"[^>]*class="([^"]*)"', x)
        if m and "ui-state-disabled" not in m.group(1):
            break
    else:
        raise SystemExit("query did not finish")
    cl.ajax("/aisori-m/conditions.xhtml", [("j_idt59", "j_idt59"), ("jakarta.faces.ViewState", vs)],
            "j_idt59:butres1", "j_idt59")
    _, t = cl.get("/aisori-m/result.xhtml")
    r, data = cl.post("/aisori-m/result.xhtml", [("form3", "form3"), ("form3:j_idt35", ""),
                                                 ("jakarta.faces.ViewState", viewstate(t))])
    out = RAW / ("snow-daily-%d-%d.zip" % YEARS)
    out.write_bytes(data)
    fetch.log_manifest("%s/aisori-m (SNOW, Сутки, stations %s, years %d-%d, all elements, quality flags)"
                       % (BASE, " ".join(STATIONS), YEARS[0], YEARS[1]), out,
                       "RIHMI-WDC AISORI-M, user account; columns: %s" % "; ".join(params))
    print(out, len(data), params)


if __name__ == "__main__":
    main()
