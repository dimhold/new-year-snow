"""Picture page of the H SAF H10 snow mask on 31 December, for looking by eye.

Input: data/raw/hsaf/files/h10_YYYY1231_day_merged.H5, data/cities.csv,
results/hsaf-nights.csv.
Output (not in git, the files are the H SAF order): data/raw/hsaf/view/
index.html, map-YYYY.png (whole area, city points marked) and
city-CITY-YYYY.png (about 2.5 x 2.5 degrees around the city point).

Colours: snow white, snow-free land green, cloud grey, water blue,
dark (low sun) navy, not processed pink, outside the disk black.
Needs h5py, numpy, Pillow.
Usage: python -I src/hsaf_pictures.py
"""
import csv
import html
from pathlib import Path

import h5py
import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw" / "hsaf" / "files"
OUT = ROOT / "data" / "raw" / "hsaf" / "view"
COL = {0: (255, 255, 255), 42: (150, 150, 150), 85: (70, 150, 60), 170: (40, 90, 200),
       212: (20, 20, 70), 233: (230, 120, 180), 255: (0, 0, 0)}
NAME = {0: "снег", 42: "облака", 85: "без снега", 170: "вода", 212: "темнота", 233: "не обработано",
        255: "вне диска"}
RU = {"Minsk": "Минск", "Brest": "Брест", "Grodno": "Гродно", "Gomel": "Гомель", "Mogilev": "Могилёв",
      "Vitebsk": "Витебск", "Moscow": "Москва", "Saint Petersburg": "Санкт-Петербург", "Voronezh": "Воронеж",
      "Rostov-on-Don": "Ростов-на-Дону", "Nizhny Novgorod": "Нижний Новгород", "Kaliningrad": "Калининград",
      "Kazan": "Казань", "Yekaterinburg": "Екатеринбург", "Kyiv": "Киев", "Vilnius": "Вильнюс", "Riga": "Рига",
      "Tallinn": "Таллин", "Warsaw": "Варшава", "Almaty": "Алматы", "Astana": "Астана", "Vienna": "Вена"}
HALF = 25  # pixels each side of the city pixel (0.05 degree grid)
ZOOM = 4


def rgb(sc):
    img = np.zeros(sc.shape + (3,), dtype=np.uint8)
    for k, c in COL.items():
        img[sc == k] = c
    return img


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    cities = [r for r in csv.DictReader(l for l in (ROOT / "data" / "cities.csv").open(encoding="utf-8")
                                        if not l.startswith("#"))
              if r["city"] not in ("Almaty", "Astana")]
    nights = {(r["city"], r["year"]): r for r in csv.DictReader((ROOT / "results" / "hsaf-nights.csv").open(encoding="utf-8"))}
    years = sorted(int(p.name[4:8]) for p in RAW.glob("h10_*1231_day_merged.H5"))
    maps, grid = [], {}
    for y in years:
        with h5py.File(RAW / f"h10_{y}1231_day_merged.H5", "r") as f:
            sc = f["SC"][:]
            lat = f["LAT"][:] / 100.0
            lon = f["LON"][:] / 100.0
        valid = lat != 90
        img = Image.fromarray(rgb(sc))
        d = ImageDraw.Draw(img)
        for c in cities:
            la, lo = float(c["lat"]), float(c["lon"])
            dist = np.where(valid, (lat - la) ** 2 + ((lon - lo) * np.cos(np.radians(la))) ** 2, np.inf)
            i, j = np.unravel_index(np.argmin(dist), dist.shape)
            d.ellipse([j - 5, i - 5, j + 5, i + 5], outline=(255, 0, 0), width=2)
            crop = sc[max(i - HALF, 0):i + HALF + 1, max(j - HALF, 0):j + HALF + 1]
            ci = Image.fromarray(rgb(crop)).resize((crop.shape[1] * ZOOM, crop.shape[0] * ZOOM), Image.NEAREST)
            cd = ImageDraw.Draw(ci)
            cy, cx = (i - max(i - HALF, 0)) * ZOOM, (j - max(j - HALF, 0)) * ZOOM
            cd.rectangle([cx - 1, cy - 1, cx + ZOOM, cy + ZOOM], outline=(255, 0, 0), width=2)
            name = f"city-{c['city'].replace(' ', '_')}-{y}.png"
            ci.save(OUT / name)
            grid[(c["city"], y)] = (name, int(sc[i, j]))
        # crop the map to the rows/columns that hold data, then halve
        rows = np.where(valid.any(axis=1))[0]
        cols = np.where(valid.any(axis=0))[0]
        img = img.crop((cols[0], rows[0], cols[-1] + 1, rows[-1] + 1))
        img = img.resize((img.width // 2, img.height // 2), Image.NEAREST)
        img.save(OUT / f"map-{y}.png")
        maps.append(y)

    legend = " ".join(f'<span class="sw" style="background:rgb{COL[k]}"></span>{v}' for k, v in NAME.items())
    h = ["<!DOCTYPE html><html lang=ru><head><meta charset=utf-8><title>Meteosat H10, 31 декабря</title><style>",
         "body{font:14px system-ui,sans-serif;margin:16px;background:#f4f4f4}h2{margin-top:28px}",
         ".sw{display:inline-block;width:14px;height:14px;border:1px solid #888;margin:0 4px 0 12px;vertical-align:-2px}",
         "table{border-collapse:collapse}td,th{padding:3px;text-align:center;vertical-align:top;font-size:12px}",
         "th.c{text-align:right;white-space:nowrap}td img{width:120px;height:120px;image-rendering:pixelated;display:block}",
         ".w{color:#06c;font-weight:600}.g{color:#393;font-weight:600}.n{color:#999}",
         ".maps img{max-width:100%;image-rendering:pixelated;border:1px solid #999}",
         "</style></head><body>",
         "<h1>Снежная маска Meteosat (H SAF H10) за 31 декабря</h1>",
         "<p>Дневной композит из снимков каждые 15 минут, сетка 0,05° (около 5 км). "
         "Красная рамка — пиксель городской точки. Под вырезкой — код этого пикселя. "
         "Вырезка около 2,5° × 2,5°. 2018 года в архиве нет. Алматы и Астана вне области продукта.</p>",
         f"<p>{legend}</p>", "<h2>Города по годам</h2><table><tr><th></th>"]
    h += [f"<th>{y}</th>" for y in years]
    h.append("</tr>")
    for c in cities:
        h.append(f'<tr><th class=c>{html.escape(RU.get(c["city"], c["city"]))}</th>')
        for y in years:
            name, code = grid[(c["city"], y)]
            r = nights.get((c["city"], str(y)), {})
            st = r.get("station_white", "")
            cls = "w" if code == 0 else "g" if code == 85 else "n"
            h.append(f'<td><a href="{name}"><img src="{name}" loading=lazy></a>'
                     f'<span class={cls}>{NAME.get(code, code)}</span></td>')
        h.append("</tr>")
    h.append("</table><h2>Вся область</h2><div class=maps>")
    for y in maps:
        h.append(f'<h3>31.12.{y}</h3><a href="map-{y}.png"><img src="map-{y}.png" loading=lazy></a>')
    h.append("</div></body></html>")
    (OUT / "index.html").write_text("\n".join(h), encoding="utf-8")
    print(OUT / "index.html", len(grid), "crops", len(maps), "maps")


if __name__ == "__main__":
    main()
