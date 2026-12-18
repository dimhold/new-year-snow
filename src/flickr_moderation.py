"""Build a local HTML page for the owner to check the blind Flickr labels by eye
(owner's request of 2026-12-14). The page shows, per city night, every photo
with its date and time taken, a link to the photo and the rater's label; a click
changes the label. The station value is not shown. "Copy changes" puts the
changed labels (photo id, new label) on the clipboard to paste back.

Thumbnails load from Flickr in the viewer's browser; nothing is re-hosted.
Input: data/raw/flickr/out/{sheet-keys,tiles}.tsv, labels-*.csv, dates.txt.
Output: data/raw/flickr/moderate.html (not in git).

Usage: python -I src/flickr_moderation.py
"""
import csv
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw" / "flickr"
RU = {"Almaty": "Алматы", "Gomel": "Гомель", "Grodno": "Гродно", "Kaliningrad": "Калининград", "Kyiv": "Киев",
      "Minsk": "Минск", "Mogilev": "Могилёв", "Moscow": "Москва", "Riga": "Рига", "Rostov-on-Don": "Ростов-на-Дону",
      "Saint Petersburg": "Санкт-Петербург", "Tallinn": "Таллин", "Vienna": "Вена", "Vilnius": "Вильнюс",
      "Vitebsk": "Витебск", "Warsaw": "Варшава"}


def main():
    keys = dict(l.rstrip("\n").split("\t") for l in (RAW / "out" / "sheet-keys.tsv").open(encoding="utf-8") if l.strip())
    labels = {}
    for f in sorted(RAW.glob("labels-*.csv")):
        for r in csv.DictReader(f.open(encoding="utf-8")):
            labels[(r["sheet"].strip(), str(int(r["tile"])))] = r["label"].strip()
    dates = dict(x.split(":") for x in (RAW / "dates.txt").read_text().strip().split(","))
    nights = {}
    for l in (RAW / "out" / "tiles.tsv").open(encoding="utf-8"):
        s, t, p = l.rstrip("\n").split("\t")
        city, year = keys[s].split("|")
        pid = p.split("/")[1].split("_")[0]
        d = dates.get(pid, "")
        when = (f"{d[2:4]}.{d[0:2]} {d[4:6]}:{d[6:8]}") if d else "?"
        nights.setdefault((city, int(year)), []).append(dict(id=pid, src=p, when=when, lab=labels.get((s, t), "unclear")))
    data = [dict(t=f"{RU.get(c, c)}, ночь {y}/{y + 1}", p=sorted(v, key=lambda x: (x["when"][3:5] != "12", x["when"][:2], x["when"][6:])))
            for (c, y), v in sorted(nights.items())]
    page = TEMPLATE.replace("__DATA__", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
    (RAW / "moderate.html").write_text(page, encoding="utf-8")
    print(len(data), "nights", sum(len(n["p"]) for n in data), "photos")


TEMPLATE = """<!DOCTYPE html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Модерация фото Flickr</title>
<style>
:root{color-scheme:light dark;--bg:light-dark(#fff,#111);--ink:light-dark(#111,#eee);--mut:light-dark(#666,#aaa)}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.4 system-ui,sans-serif}
header{position:sticky;top:0;z-index:2;background:var(--bg);padding:10px 16px;border-bottom:1px solid #8884;display:flex;gap:12px;flex-wrap:wrap;align-items:center}
header button{font:inherit;padding:8px 14px;border-radius:8px;border:1px solid #888;background:#ffd54a;color:#111;cursor:pointer}
main{padding:0 16px 40px}h2{margin:28px 0 8px;font-size:19px}h2 small{color:var(--mut);font-weight:400}
.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:10px}
.c{border:3px solid transparent;border-radius:8px;padding:4px;background:#8881}
.c img{width:100%;height:170px;object-fit:contain;background:#0002;display:block;border-radius:4px}
.m{display:flex;justify-content:space-between;align-items:center;margin-top:4px;font-size:13px;gap:6px}
.b{border:0;border-radius:6px;padding:6px 10px;font:600 13px system-ui;cursor:pointer;color:#111}
.white{background:#cfe8ff}.green{background:#9be39b}.patchy{background:#ffd27a}.unclear{background:#ddd}
.c.ch{border-color:#e0218a}.c.ch .b{outline:2px solid #e0218a}
.legend span{padding:2px 8px;border-radius:6px;color:#111;margin-right:4px}
</style></head><body>
<header><b>Модерация фото Flickr</b>
<span class="legend"><span class="white">white — снег лежит</span><span class="green">green — голая земля</span><span class="patchy">patchy — остатки</span><span class="unclear">unclear — не видно земли</span></span>
<span>Клик по метке меняет её. Изменено: <b id="n">0</b></span>
<button id="cp">Скопировать изменения</button><span id="st"></span></header>
<main id="m"></main>
<script>
{
const D=__DATA__;
const L=['white','green','patchy','unclear'];
let ch={};try{ch=JSON.parse(localStorage.getItem('nys-mod')||'{}')}catch(e){}
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const cnt=ps=>{const k={white:0,green:0,patchy:0,unclear:0};ps.forEach(p=>k[ch[p.id]||p.lab]++);return `снег ${k.white} · голо ${k.green} · остатки ${k.patchy} · не видно ${k.unclear}`};
function render(){document.getElementById('m').innerHTML=D.map((n,i)=>`<h2>${esc(n.t)} <small id="s${i}">${cnt(n.p)}</small></h2><div class="g">`+n.p.map(p=>{const l=ch[p.id]||p.lab;return `<div class="c${ch[p.id]?' ch':''}" data-n="${i}"><a href="https://www.flickr.com/photo.gne?id=${esc(p.id)}" target="_blank" rel="noopener"><img loading="lazy" src="https://live.staticflickr.com/${esc(p.src)}_n.jpg" alt=""></a><div class="m"><span>${esc(p.when)}</span><button class="b ${l}" data-id="${esc(p.id)}" data-o="${esc(p.lab)}">${l}</button></div></div>`}).join('')+'</div>').join('');document.getElementById('n').textContent=Object.keys(ch).length}
render();
document.getElementById('m').addEventListener('click',e=>{const b=e.target.closest('button.b');if(!b)return;const cur=ch[b.dataset.id]||b.dataset.o;const nx=L[(L.indexOf(cur)+1)%4];if(nx===b.dataset.o)delete ch[b.dataset.id];else ch[b.dataset.id]=nx;try{localStorage.setItem('nys-mod',JSON.stringify(ch))}catch(e){}
b.className='b '+nx;b.textContent=nx;b.closest('.c').classList.toggle('ch',!!ch[b.dataset.id]);const i=b.closest('.c').dataset.n;document.getElementById('s'+i).textContent=cnt(D[i].p);document.getElementById('n').textContent=Object.keys(ch).length});
document.getElementById('cp').addEventListener('click',async()=>{const t='flickr-mod\\n'+Object.entries(ch).map(([k,v])=>k+','+v).join('\\n');try{await navigator.clipboard.writeText(t);document.getElementById('st').textContent='скопировано, вставьте в чат'}catch(e){document.getElementById('st').textContent='не скопировалось'}});
}
</script></body></html>
"""

if __name__ == "__main__":
    main()
