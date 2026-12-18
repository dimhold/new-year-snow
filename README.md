---
slug: new-year-snow
question: Was there snow on the ground on 31 December in each year since the mid 20th century in 21 cities of Eastern and Central Europe and Kazakhstan (plus Vienna as a check), and how has the share of white New Year's Eves changed by decade?
size: small
depth: pop
status: closed
lang: en
access: public
public_repo: https://github.com/dimhold/new-year-snow
doi: https://doi.org/10.5281/zenodo.25380552
started: 2026-12-13
closed: 2026-12-17
published: 2026-12-15
---

# Is snow on New Year's Eve getting rarer, or does it only seem so?

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25380552.svg)](https://doi.org/10.5281/zenodo.25380552)

## Answer

Probably somewhat rarer in the western and Baltic cities, hardly changed
in the east, and no single city's change is clear of chance. "White"
means at least 1 cm of snow on the ground on the morning of 31 December
at the city's main weather station.

- In the east Kazan and Yekaterinburg were white in every year with a
  record; so was Nizhny Novgorod. Moscow was green only in 1951 and 2017 [C03][C04].
- In the west and south a green New Year's Eve was always common. In
  Vienna only 32% of the known years were white, in Brest 52%; Rostov on
  Don and Warsaw lie between [C29].
- Of the 10 cities with enough years in both 1961-1990 and 1991-2020, 7
  had fewer white New Year's Eves and none had more [C05]. The largest
  drop, Kaliningrad from 18 of 29 to 11 of 30, rests on values the
  Russian archive RIHMI sent on request [C06][C53].
- Warsaw and Brest had 7 green New Year's Eves in a row, 2018 to 2024,
  their longest run since 1950; by chance alone a run that long is not
  rare [C08][C28].

![Snow on the ground on 31 December, city by city, 1950-2025](paper/figures/fig1-city-years.png)

On the morning of 1 January (added 17 December 2026) the east looks the
same and the change in the west looks weaker. The 2 mornings agree in
1100 of 1162 city years; at 1 cm the snow was gone by morning 20 times,
in a thaw 18 times of 19 with weather data (39% of the years when it stayed
had a thaw too), and came 42 times [C54][C66]. Of the 10 cities that can
be compared, 5 had a lower share of white 1 Januaries and none a higher
one; Tallinn shows no drop [C56]. Kaliningrad had 14 green 1 Januaries in
a row, 2011 to 2024, all from values the Obninsk centre sent on request,
and Brest and Warsaw 10, 2015 to 2024; with 18 cities on 2 mornings, runs
this long are not rare by chance [C57]. Belhydromet's list of snowless
New Years in Minsk agrees with the station in 39 of the 41 years that can
be read, mostly snowy ones; its recent years cannot be checked [C58].

The article is `paper/new-year-snow.md`; the findings with every caveat
are in `FINDINGS.md`. Each number carries a claim id `[C..]`, listed in
`CLAIMS.md` with the script and result file it comes from.

## Why
Almost everyone in the region remembers snowy New Year's Eves from
childhood and feels they have become rare. A popular piece for the
author's blog and Telegram checks that memory with station data, city by
city, with one date and one threshold for all of them.

Cities (chosen by the owner): Minsk, Brest, Grodno, Gomel, Mogilev,
Vitebsk; Moscow, Saint Petersburg, Voronezh, Rostov-on-Don, Nizhny
Novgorod, Kaliningrad, Kazan, Yekaterinburg; Kyiv, Vilnius, Riga, Tallinn,
Warsaw; Almaty, Astana; Vienna (as a check against a published count).

## Prior work
Searched on 2026-12-13 (queries in `SEARCH-LOG.md`). We found no published
year by year table of snow on the ground on 31 December for most of our 22
cities (the one exception found later is a Kaliningrad weather channel's
list of white New Year's Eves for 2004-2023, newkaliningrad.ru 2024, which
matches the station in 16 of 20 years, C34), no breakdown by decade for
New Year's Eve anywhere in the region, and no comparison of cities in
several countries with one method.

What exists:
- the format "white holidays by decade" for Christmas: GeoSphere Austria for
  Vienna and other Austrian cities, threshold 1 cm at 7:00 on 24 December
  ([2025](https://geosphere.at/en/news-and-events/news/white%20or%20green%20christmas%202025));
  DWD for German cities (two 30 year periods, via
  [ZDF](https://www.zdfheute.de/panorama/weisse-weihnachten-selten-nieselregen-statt-schnee-100.html),
  where a white Christmas means snow cover on all 3 days 24-26 December);
- Belarus: rounded odds attributed to experts in an article that opens with
  Belhydromet's autumn summary: a snowless New Year once in 4 to 5 years in
  the centre, once in 8 in the north, every second year in the south
  ([neg.by, 2025](https://neg.by/novosti/otkrytj/pogodnye-rekordy-oseni-2025-i-kakova-veroyatnost-snega-na-novyy-god/));
- Moscow: single years quoted by weather services: a single snowless New
  Year in 90 years, 2017, per the Central UGMS
  ([mentoday.ru, 2026](https://www.mentoday.ru/life/news/01-12-2026/anomalnyh-morozov-mojno-ne-jdat-raskryt-prognoz-pogody-v-moskve-na-novogodnyuyu-noch/));
  zero snow cover on 1 January 2018 and 2 to 3 cm on 1 January 2008, 2014
  and 2016 ([lenta.ru, 2025](https://lenta.ru/articles/2025/12/29/pogoda-na-novyy-god-v-moskve/));
  4 cm in 2013 and 32 and 31 cm in 2010 and 2011, day not stated
  ([Moskva 24, 2013](https://www.m24.ru/articles/33813));
- Vilnius, Riga, Tallinn, Warsaw, Kyiv: one rounded figure each, mostly for
  Christmas or for the country as a whole (links in `SOURCES.md` once
  checked);
- [Habr, 2021](https://habr.com/ru/news/t/598765): an "ideal" New Year night
  (temperature, wind, light snowfall) in 15 Russian cities over 10 years, not
  snow on the ground;
- research on snow cover in the region counts season length and depth, not a
  calendar date: Bednorz and Wibig on 71 former Soviet stations 1951-1995
  ([Annals of Glaciology](https://www.cambridge.org/core/journals/annals-of-glaciology/article/snow-depth-in-eastern-europe-in-relation-to-circulation-patterns/AAAC03EDEFB520E89298B686C16760D2)),
  43 Polish stations 1952-2013
  ([Acta Geophysica](https://link.springer.com/10.1007/s11600-017-0007-z));
  snow cover in Belarus (Meshyk, Morozova, Borushko 2021, Vestnik BrSTU);
- snow cover characteristics at 958 Russian stations up to 2010, season
  values, not a date: Bulygina et al. 2011, Environ. Res. Lett. 6, 045204;
- ERA5-Land snow depth against GHCN-D over Eurasia (overestimation):
  Cheng et al. 2024, Atmosphere 15, 530, doi:10.3390/atmos15050530.

What we add: one date, one threshold and one table "year × city" for 21
cities in 8 countries plus Vienna, the share of white New Year's Eves by decade, and a
cross check of the open daily snow depth sources against each other, with
the sources grouped by origin (national archives, GTS synop reports,
reanalysis, satellite snow maps), since several of them are copies of one
archive. Not
new and not claimed as new: the decade format, the fact that snow cover in
the region is shrinking, the Belhydromet odds.

## Method
All rules are in `CRITERIA.md`, written before the first share; later
sections are dated. Steps taken after seeing results are marked post hoc
(the rule for snowless winters, the original archive before its ECA&D
copy, the RIHMI values sent by letter, the Rostov on Don check), and the
tables are also computed without them (`stations_without_zero_winter_rule`,
`stations_without_letter` in `results/normals.csv` and `decades.csv`).

- **White New Year's Eve:** at least 1 cm of snow on the ground on the
  morning of 31 December at the city's station (within 25 km of the
  centre).
- **Station series:** national archives (ECA&D national pieces, HSDSD,
  RIHMI-WDC, IMGW, LHMT) merged by priority, the original archive before
  its ECA&D copy (post hoc, after the science review); GHCN-Daily only where its
  reading of a missing value as "no snow" passes a validation at each station
  against a national archive (Brest and Warsaw only). GTS pieces of the
  ECA&D blend are not merged.
- **Separate series:** ERA5-Land (model, at 06:00 local standard time) and
  IMS (satellite snow map, file named 31 December), compared with stations
  on the overlap, never merged.
- **Statistics:** share per decade with a Wilson 95% interval where at
  least 7 of 10 years are known (4 of 6 in 2020-2025); 1961-1990 against
  1991-2020 with a Newcombe 95% interval and Fisher's exact test, Holm
  corrected over cities, where both periods have at least 24 of 30 years.
- **Checks:** Vienna 24 December against GeoSphere by decade; Moscow
  1 January against published depths; every pair of station sources per
  city, grouped by origin (same archive or independent).

## Reproducibility
Python 3.10, standard library only, except the H10 check (below). From the
topic folder, in this order:

```
python -I src/fetch.py               # open sources into data/raw/, data/manifest.tsv
python -I src/fetch_rihmi.py         # RIHMI-WDC via AISORI-M; needs a free account,
                                     # login file outside git (see the script)
python -I src/series.py              # data/snow-dates.csv, ghcn-winters.csv, national-winters.csv
python -I src/merge.py               # results/ghcn-validation.csv, merged.csv, zero-winters.csv
python -I src/analyze.py             # every table of the text in results/
python -I src/check_rostov.py        # results/rostov-zero-runs.csv, rostov-winters.csv
python -I src/fetch_ogimet.py        # raw SYNOP, 31 Dec 2000-2025 (about 1 hour: OGIMET allows ~1 request a minute)
python -I src/ogimet_snow.py         # results/ogimet-1231.csv
python -I src/ogimet_calibrate.py    # results/ogimet-calibration.csv, ogimet-vs-ghcn.csv
python -I src/belarus_synop.py       # results/belarus-synop.csv
python -I src/synop_cities.py        # results/synop-cities.csv, synop-overlap.csv
python -I src/rihmi_letter.py        # results/rihmi-letter.csv, rihmi-letter-summary.csv
                                     # (the file sent on request, not redistributed)
python -I src/people_check.py        # results/people-check.csv
python -I src/isd_fetch.py data/raw/isd  # NOAA ISD/GSOD rows of 31 December (about 1400
                                     # station-year files, a long download)
python -I src/isd_check.py           # results/isd-1231.csv, isd-calibration.csv
python -I src/indirect_check.py      # results/indirect-check.csv, indirect-agreement.csv
python -I src/flickr_check.py        # results/flickr-nights.csv, flickr-agreement.csv
                                     # (needs the Flickr sheets and blind labels, data/raw/flickr/)
python -I src/hsaf_check.py          # results/hsaf-nights.csv, hsaf-agreement.csv
                                     # needs h5py 3.16.0, numpy 2.2.6 and the H10 files
python -I src/text_numbers.py        # every number quoted in the text and FINDINGS:
                                     # results/text-numbers.csv
python -I src/figures.py             # paper/figures/*.png (matplotlib 3.10.9)
```

The morning of 1 January uses the same scripts with `NYS_DAY=0101`
(`src/day.py`); results go to `results/jan1/` and derived tables to
`data/jan1/`, and the 31 December results are rebuilt unchanged. The
1 January values sent by RIHMI-WDC (`data/raw/rihmi-letter/files-0101/`)
are not in git; without them the scripts print a warning, and the
numbers of its 4 stations, the Belhydromet
reading and the nights when the snow left differ from `results/jan1/`.
The values themselves are in `results/jan1/rihmi-letter.csv`.

```
NYS_DAY=0101 python -I src/fetch.py          # ERA5-Land, IMS, LHMT of 1 January
NYS_DAY=0101 python -I src/fetch_ogimet.py   # raw SYNOP of 1 January 2001-2026
NYS_DAY=0101 python -I src/isd_fetch.py data/raw/isd
NYS_DAY=0101 python -I src/series.py         # then merge.py, analyze.py,
                                             # ogimet_snow.py, ogimet_calibrate.py,
                                             # belarus_synop.py, synop_cities.py,
                                             # indirect_check.py, people_check.py,
                                             # isd_check.py, the same way
python -I src/jan1_compare.py        # results/jan1/dec31-vs-jan1.csv, conclusions.csv,
                                     # depth-thresholds.csv
NYS_DAY=0101 python -I src/rihmi_letter.py   # results/jan1/rihmi-letter*.csv
python -I src/belhydromet.py         # results/jan1/belhydromet-minsk.csv, belhydromet-quotes.csv
python -I src/new_year_night.py      # results/jan1/snow-gone-overnight.csv,
                                     # snow-arrived-overnight.csv
python -I src/text_numbers_jan1.py   # results/jan1/text-numbers.csv
```

`src/hsaf_pictures.py` (also Pillow 12.3.0) only draws the H10 crops for a
look by eye; it changes no result. Since `src/rihmi_letter.py` reads
`results/merged.csv` and the SYNOP tables, folding in the letter means
`series.py`, `merge.py` and `analyze.py` run again after it, then the rest.

The whole chain from `series.py` on, without the fetchers, takes a few
minutes on a laptop (Python 3.10.11) and gives identical outputs, byte for
byte, from the same raw files: checked by the second science reviewer on
14 December 2026 (`reviews/03-science.md`). Each number in `paper/` and
`FINDINGS.md` maps to a row of `results/text-numbers.csv` or a result file
through its claim id (`CLAIMS.md`).

ECA&D, GHCN-Daily, RIHMI-WDC, Open-Meteo, OGIMET and NOAA ISD are not versioned: a new
download may differ. The sha256 of every file used is in
`data/manifest.tsv`, so a rerun shows whether the input changed.

The intervals (Wilson for decade shares, Newcombe for the difference
between normals) describe only the sampling from year to year. They do not include
measurement error, station moves or the correlation between neighbouring
cities, which share the same winters.

Raw files are not in git; their URLs, sizes and sha256 are in
`data/manifest.tsv` (the files added after closing carry their file time). Source terms and required notices: `data/README.md`.

Licence: the code and texts are under MIT (`LICENSE`); the data keep the
terms of each source (`data/README.md`).

## Log
- 2026-12-13: question, criteria (`CRITERIA.md`) and sources fixed before
  any count; material review in 3 rounds; counts and a draft article.
- 2026-12-13: science review in 3 rounds, style review, a test with a
  fresh reader; findings written and the topic closed.
- 2026-12-13: checks after closing: the Rostov on Don zero winters (C33);
  raw SYNOP reports for Belarus and the other cities with gaps (C41-C45).
- 2026-12-14: more checks after closing: NOAA ISD, weather forums,
  photos of the night, the Meteosat snow mask (C46-C50); the RIHMI-WDC
  31 December values sent on request (C51), folded into the series after
  they were seen, with a run without them (C53).
- 2026-12-14: second science review in 3 rounds (`reviews/03-science.md`),
  style review and reader test again.
- 2026-12-15: RIHMI-WDC allowed its values to be published; repository
  made public; figures and conclusions added to the article.
- 2026-12-16: reopened on request for the morning of 1 January; rules
  for it, and for a check against Belhydromet's list for Minsk, fixed
  before any count (`CRITERIA.md`).
- 2026-12-17: the other channels on 1 January and the nights when the
  snow was gone by morning, rules first, then the count (C54-C69).
- 2026-12-17: the RIHMI-WDC values for 1 January, sent on request, folded
  in by a rule written before the file was opened (C68).
- 2026-12-17: science review of the 1 January addition in 3 rounds
  (`reviews/04-science-jan1.md`), style review and a test with a fresh
  reader; the addition published.
- 2026-12-18: release v1.0.0 archived on Zenodo, DOI
  [10.5281/zenodo.25380552](https://doi.org/10.5281/zenodo.25380552)
  (all versions); the code is also saved in
  [Software Heritage](https://archive.softwareheritage.org/browse/origin/?origin_url=https://github.com/dimhold/new-year-snow).
