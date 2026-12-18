# Material review: new-year-snow

Reviewer: material critic (fresh context), 2026-12-13. Scope: `SOURCES.md`,
`SEARCH-LOG.md`, README "Prior work", `CRITERIA.md` (with dated corrections),
`data/` (manifest, station lists, `snow-dates.csv`), `src/fetch.py`,
`src/series.py`, raw files in `data/raw/`.

Nothing in this review is a share of white years, a comparison of normals or a
ranking of cities. Only coverage (how many years have a known value) and
provenance were computed. Scratch scripts were run read-only (`python -I`)
outside the topic folder.

Checks that passed, for the record:
- All 99 rows of `data/manifest.tsv` match the files in `data/raw/` (size and
  sha256 recomputed, no mismatch, no missing file).
- `src/series.py` regenerates the 6,446 station rows of `data/snow-dates.csv`
  exactly (set difference 0 both ways); the 68 ERA5-Land rows come from a
  download still in progress.
- Column positions in `series.py` agree with the source documentation: IMGW
  `s_d_format.txt` (PKSN = field 17, WPKSN = field 18, status "8" no
  measurement, "9" no phenomenon); ECA&D file header (Q_SD 0 valid, 1 suspect,
  9 missing); GHCN-Daily `readme.txt` (SNWD in mm, QFLAG blank = passed);
  HSDSD `daily.htm` (SDC 1-4 mean no snow or under 0.5 cm, SDC 5 humidity,
  SDQ 0 reliable, 2 suspect, 3 rejected, 4 not observed). The HSDSD code field
  is parsed correctly for every value seen on 31 December (` 0`, `10`, `20`,
  `30`, `40`, `50`, `60`, `93`, `94`, `99`).
- Live links (HTTP 200/206 on 2026-12-13): ECA&D zip and lists, GHCN-Daily
  directory, NSIDC G01092 zip, IMGW synop directory, Open-Meteo archive API,
  GeoNames, meteo.ru, AISORI, GeoSphere (S01), neg.by, lenta.ru, Habr, ZDF,
  Springer DOI. Cambridge (Bednorz and Wibig) refuses scripted access but
  the paper is confirmed via its DOI record.
- S01 (GeoSphere) says what `SOURCES.md` records: Hohe Warte, decades
  3, 6, 3, 2, 2, 2, 2, 0; 2010 and 2012 named for the 2010s.

## Coverage on 31 December (for item B1 and M1)

Years with a known value in the merged station series (ECA&D, ECA&D-GTS,
HSDSD, IMGW, GHCN), counted two ways: explicit values only / explicit values
plus GHCN days where SNWD is missing but the station reported temperature or
precipitation (the CRITERIA rule, if it were applied unconditionally).
`*` = below the CRITERIA threshold (7 of 10 per decade, 4 of 6 for
2020-2025, 24 of 30 per normal). ERA5-Land is not included.

| city | 1950s | 1960s | 1970s | 1980s | 1990s | 2000s | 2010s | 2020-25 | 1961-90 | 1991-2020 |
|---|---|---|---|---|---|---|---|---|---|---|
| Almaty | 10/10 | 10/10 | 10/10 | 10/10 | 8/10 | 5*/7 | 6*/9 | 6/6 | 30/30 | 19*/26 |
| Astana | 9/10 | 10/10 | 10/10 | 10/10 | 10/10 | 8/10 | 4*/10 | 1*/5 | 30/30 | 21*/30 |
| Brest | 9/10 | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 6/6 | 30/30 | 30/30 |
| Gomel | 0*/5* | 0*/9 | 3*/10 | 5*/10 | 7/10 | 5*/10 | 7/10 | 2*/5 | 8*/29 | 19*/30 |
| Grodno | 0*/10 | 0*/10 | 4*/9 | 3*/10 | 7/10 | 4*/9 | 0*/0* | 0*/0* | 7*/29 | 11*/18* |
| Kaliningrad | 10/10 | 9/10 | 10/10 | 7/10 | 5*/10 | 10/10 | 3*/10 | 0*/5 | 25/30 | 18*/30 |
| Kazan | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 9/10 | 9/10 | 5/5 | 30/30 | 28/30 |
| Kyiv | 10/10 | 9/9 | 9/10 | 8/10 | 8/10 | 4*/9 | 7/10 | 1*/5 | 26/29 | 18*/29 |
| Minsk | 10/10 | 10/10 | 8/10 | 9/10 | 9/10 | 10/10 | 6*/10 | 3*/5 | 27/30 | 25/30 |
| Mogilev | 0*/10 | 0*/10 | 4*/10 | 4*/10 | 9/10 | 3*/9 | 0*/0* | 0*/0* | 9*/30 | 11*/18* |
| Moscow | 9/10 | 10/10 | 9/10 | 10/10 | 10/10 | 10/10 | 9/10 | 1*/1* | 29/30 | 29/30 |
| Nizhny Novgorod | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 9/10 | 8/10 | 4/5 | 30/30 | 27/30 |
| Riga | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 9/9 | 1*/1* | 6/6 | 30/30 | 20*/20* |
| Rostov-on-Don | 10/10 | 10/10 | 5*/10 | 8/8 | 8/8 | 9/10 | 0*/9 | 0*/0* | 22*/27 | 17*/27 |
| Saint Petersburg | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 6*/10 | 4/5 | 30/30 | 26/30 |
| Tallinn | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 6/6 | 30/30 | 30/30 |
| Vienna | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 2*/10 | 2*/6 | 30/30 | 21*/30 |
| Vilnius | 10/10 | 10/10 | 10/10 | 9/10 | 8/10 | 8/10 | 6*/10 | 2*/5 | 29/30 | 21*/30 |
| Vitebsk | 0*/10 | 0*/10 | 4*/10 | 5*/10 | 7/10 | 8/10 | 4*/10 | 3*/5 | 9*/30 | 20*/30 |
| Voronezh | 10/10 | 10/10 | 10/10 | 9/10 | 10/10 | 9/10 | 6*/10 | 5/5 | 29/30 | 25/30 |
| Warsaw | 9/9 | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 6/6 | 30/30 | 30/30 |
| Yekaterinburg | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 9/10 | 10/10 | 5/5 | 30/30 | 29/30 |

Last year with a valid ECA&D (non-GTS) value on 31 December: Russian
stations 2008, Minsk and Brest-own 2007, Almaty and Astana 2005, Kyiv 1992,
Vilnius 1993, Riga (old site) 2008. HSDSD ends in 1995. After that, only
Brest (via Terespol), Riga (via RIGA LU, from 2019), Tallinn, Warsaw and
Vienna have a national series in ECA&D.

## Items

### [B]1. The rule "missing GHCN SNWD = no snow" cannot be applied or validated as written
- Where: `CRITERIA.md`, "Merging station sources", paragraph "GHCN does not
  write zero"; `src/series.py` `ghcn()` (field `obs_day`).
- Observed:
  1. For all 21 non-Austrian GHCN stations, every SNWD value has source flag
     `S` (derived from GTS synoptic reports, i.e. GSOD); no SNWD exists before
     1973-1976 (Nizhny Novgorod 1994, Voronezh 1995, Rostov-on-Don only
     2003-2005, Warsaw 1982); no station has a single SNWD = 0 in December.
     Temperature and precipitation exist for those stations from the 1880s-1950s.
  2. From 1950 on, 1,017 city-years have SNWD missing on 31 December with
     `obs_day = 1`. In 636 of them (63%) the station reported no SNWD on any
     day of November and December of that year, i.e. the element was not
     being transmitted at all. The rule would read all of them as "no snow".
     Rostov-on-Don: 62 of 64 such city-years have no SNWD in the whole
     Nov-Dec; Nizhny Novgorod 44 of 52; Voronezh 49 of 57.
  3. The validation set ("city-years where ECA&D or HSDSD has a value") lies
     almost entirely before 2009, while the rule is needed after 2008 (see the
     coverage table). The share of days on which a GTS station sends the snow
     group changes over time (SNWD values per year at the same station:
     Moscow about 71 in 1973-1979 vs 123 in the 2000s, Saint Petersburg 72
     vs 111, Minsk 72 vs 101), so agreement measured
     on 1973-2008 does not carry over to 2009-2025.
  4. Pooling "per country" lets a station that almost never reports SNWD
     (Rostov-on-Don) pass on the strength of others. For Austria, the check is
     circular: GHCN Vienna 1916-2010 has source flag `E`, i.e. it is the
     ECA&D series itself. For Belarus, the only reference stations are Minsk
     and Brest, and from 1973 the ECA&D "Brest" values partly come from the
     Polish station Terespol.
  5. `series.py` drops a SNWD value with a QC flag and then marks the day
     `obs_day = 1`, so a flagged positive depth becomes a candidate "no snow"
     (Moscow 1974, Saint Petersburg 1981, Kazan 1993 on 31 December).
- Evidence: scratch scripts over `data/raw/ghcn/*.dly` and
  `data/snow-dates.csv` (source flags per decade, first/last SNWD year,
  Nov-Dec SNWD counts per station-year); GHCN `readme.txt`: "S = ... derived
  from hourly synoptic reports exchanged on the GTS ... may differ
  significantly from 'true' daily data ... use with caution"; "E = European
  Climate Assessment and Dataset".
- Why it matters: the rule decides whether 12 of 22 cities have a 1991-2020
  normal at all (see the table: explicit values alone fail 24/30 for Almaty,
  Astana, Gomel, Grodno, Kaliningrad, Kyiv, Mogilev, Riga, Rostov-on-Don,
  Vienna, Vilnius, Vitebsk) and whether Gomel, Grodno, Mogilev and Vitebsk
  have any 1950s-1960s data. Applied as written, it would declare whole
  decades snowless where no snow information was sent; validated as written,
  it would most likely fail for every country and silently remove the same
  decades. Either way the headline comparison would be driven by a coding
  artefact, in the direction of the hypothesis (more green years recently).
- Action (dated correction to CRITERIA before any number): restrict the
  inference to station-winters in which the station demonstrably transmits
  the snow group (for example: at least N SNWD values in that November to
  February, and the year not before the station's first SNWD year); never
  infer on a day whose SNWD carries a QC flag; validate per station, not per
  country, and on the latest years that have a reference value (2000-2008,
  plus Brest/Terespol, Tallinn, Warsaw, Riga LU up to 2025); report the
  confusion matrix, not only agreement, because agreement is dominated by
  snowy years; exclude Vienna's `E` years from the validation. If the
  restricted rule cannot be validated, accept "not enough data" for the
  affected city-periods (see M1).
- Author: Fixed: `CRITERIA.md`, dated section "after the material review": the inference is allowed only (1) on days with an unflagged temperature or precipitation report and an absent, not flagged, SNWD; (2) when the station sent at least 10 unflagged SNWD values in both neighbouring winters (the winter of the year itself is not used, so the condition does not depend on the outcome); (3) for stations that pass their own validation (at least 20 years, agreement >= 95%, at most 5% of national-white years read as 0; full confusion matrix reported), not pooled by country; (4) cities without a national value of their own (Grodno, Gomel, Mogilev, Vitebsk) only if every validated station of the country passes, and then marked "validated by country only"; (5) out of sample, IMS 1997-2025 is compared separately on inferred zeros and on explicit values, with a city flag above 20% IMS snow on inferred zeros. `src/series.py` now keeps flagged SNWD as `flagged` (never inferred), drops GHCN values with source flag E, and writes `data/ghcn-winters.csv` for condition (2). The validation itself runs at step 7 before any share.

### [M]1. Data after 2008 are thin; open sources that could fill the gap are not taken
- Where: `SOURCES.md` (data table), `CRITERIA.md` "Sources", coverage table above.
- Observed: from 2009 the former USSR cities have, apart from ERA5-Land,
  only GTS-derived snow depth (GHCN `S`, ECA&D GTS pieces), which never
  records zero. Even with an unconditional GHCN rule, Grodno and Mogilev have
  nothing after 2009 (GHCN files end in 2009), Riga has 1 known year in the
  2010s (old site ends 2008, RIGA LU starts 2019, GHCN Riga ends 2004), and
  Moscow has 1 known year in 2020-2025 (GHCN RSM00027612 ends in 2022).
  Without the rule, 12 cities have no 1991-2020 normal (B1).
- Evidence: coverage table; checked alternatives:
  - LHMT, `api.meteo.lt` (Lithuania): hourly station observations including
    `snowDepth` with explicit zeros for "Vilniaus AMS", available for the last
    10 years (2016-12-31 returned data, 2015-12-31 returned 404); licence
    CC BY-SA 4.0 with attribution "the Service is the source"; limits 180
    requests per minute, 20,000 per day (terms on https://api.meteo.lt/).
  - RIHMI-WDC (meteo.ru) daily snow cover for Russian stations: page live,
    data through AISORI after registration (already listed, decision pending).
    This is also the upstream of both the ECA&D "Razuvaev" sources and HSDSD.
  - NOAA/USNIC IMS daily Northern Hemisphere snow cover (NSIDC G02156,
    doi:10.7265/N52R3PMC), February 1997 to present, 24/4/1 km, open with a
    required citation: an observation-based yes/no snow cover for exactly the
    gap years, independent of GTS station reports.
  - LVĢMC (Latvia) and the Estonian Environment Agency: no open daily snow
    depth file was found in a short search (Tallinn is already covered by the
    Estonian national series in ECA&D); Belhydromet, Ukrainian HMC and
    Kazhydromet: no open daily archive found.
  - Open-Meteo also serves CERRA (5.5 km European reanalysis, 1985 to
    mid-2021) with snow depth; a second reanalysis would show model spread.
- Why it matters: the question is about the change in the most recent
  decades; for about half of the cities that change would rest on a single
  GTS-derived source with an inference rule, or on ERA5-Land alone.
- Action: take LHMT for Vilnius 2016-2025 and IMS for 1997-2025 (both open,
  no registration), decide on RIHMI; otherwise narrow the claim in the text
  (normals comparison reported only for cities that meet 24/30 from explicit
  values or from a validated rule; Grodno and Mogilev reported up to 2008
  only).
- Author: Fixed in part: LHMT Vilniaus AMS 2016-2025 and IMS G02156 (24 km 1997-2003, 4 km 2004-2025, files named 31 December and 1 January) are downloaded by `src/fetch.py` and read by `src/series.py`; rows in `SOURCES.md`. IMS is compared as cover yes/no and never merged into depth. RIHMI: registration is the owner's decision, asked. CERRA not taken (one reanalysis is enough for a pop topic; ERA5-Land's known bias is stated). The claim is narrowed in advance in `CRITERIA.md`: normals only for cities that reach 24/30 after the rules; Grodno and Mogilev only as far as their data go.

### [M]2. The "cross check of all open sources" compares largely identical data
- Where: README "What we add" ("a cross check of every open daily snow depth
  source against the others"); `CRITERIA.md` "Cross check of sources",
  "Repeat".
- Observed: on 31 December, ECA&D and HSDSD give identical depths in 947 of
  983 shared city-years (both come from the RIHMI archive: ECA&D sources
  "Vyacheslav Razuvaev", HSDSD "State Hydrometeorological Service in
  Obninsk"); ECA&D Warsaw and IMGW are identical in 60 of 60; GHCN Vienna
  1916-2010 is ECA&D (flag `E`); GHCN `S` and ECA&D GTS pieces are both GTS
  synop (identical or within 2 cm in all 9 shared city-years). ECA&D
  GTS pieces are demoted to last priority for impossible values, but GHCN
  `S`, built from the same messages, sits above them.
- Evidence: scratch comparison of `data/snow-dates.csv`; ECA&D
  `ECA_blend_source_sd.txt` participant names; HSDSD `README.txt`; GHCN
  `readme.txt` source flags.
- Why it matters: high agreement between copies of one archive is not
  independent confirmation; the 10% disagreement flag and "the repeat is the
  independent sources themselves" overstate robustness. The only genuinely
  independent comparisons are national archive vs GTS synop, station vs
  ERA5-Land, and (if taken) station vs IMS.
- Action: add a provenance table (upstream of each source and period) to
  `SOURCES.md`; group sources by origin in the cross check and call
  same-origin agreement a parsing check; treat GHCN `S` and ECA&D GTS the
  same way in the merge priority, or justify the difference.
- Author: Fixed: origin table in `SOURCES.md` ("Origin of each source"); `CRITERIA.md` dated section: same-origin pairs are reported as parsing checks, the 10% flag applies only to independent pairs (national vs GTS, station vs ERA5-Land, station vs IMS); README "What we add" reworded. GHCN `S` and `ecad_gts` are both in the GTS tier; GHCN is placed first inside the tier because it carries QC flags and the ECA&D GTS pieces showed impossible depths with flag 0 (justification written in CRITERIA).

### [M]3. Licences: non-commercial terms and a mixed-licence public repository
- Where: `SOURCES.md` licence column; `LICENSE` (MIT); `data/snow-dates.csv`
  (in git, will be public).
- Observed:
  - ECA&D: `SOURCES.md` quotes the station list header ("can be used
    freely"). The data files and the data policy say otherwise: "THESE DATA
    CAN BE USED FOR NON-COMMERCIAL RESEARCH AND EDUCATION" (header of every
    `SD_STAID*.txt`); policy 1b: "strictly for use in non-commercial research
    and education projects only. Scientific results based on these data must
    be submitted for publication in the open literature without delay";
    required acknowledgement text in 2c.
  - Open-Meteo: "You may only use the free API services for non-commercial
    purposes"; data CC BY 4.0; ERA5-Land also requires Copernicus attribution
    and the ERA5-Land citation (Muñoz Sabater).
  - IMGW regulamin (§2, §5): free data may be used for private, non-profit
    purposes, and for any purpose only if they are high-value datasets (EU
    2023/138); "publication ... on websites containing advertisements" is
    defined as business use. Both notices ("Źródłem pochodzenia danych jest
    ..." and "... zostały przetworzone") are required, as recorded.
  - LHMT (if taken, M1): CC BY-SA 4.0, share-alike.
  - GHCN-Daily: the current `readme.txt` and product page state no licence
    and no WMO Resolution 40 restriction; the `SOURCES.md` remark is
    therefore unsourced. Citation per readme: Menne et al. 2012 and dataset
    doi:10.7289/V5D21VHZ with version and access date.
- Evidence: links in the text above; ECA&D policy PDF (24 Aug 2011, updated
  16 Sep 2019) read in full.
- Why it matters: the requesting project is a blog and Telegram channel. If
  any of it is monetised, ECA&D, Open-Meteo and (unless HVD applies) IMGW
  terms may be breached; an MIT-licensed repository that redistributes
  ECA&D-derived daily values mislabels their terms.
- Action: record the exact terms per source in `SOURCES.md`; ask the owner
  whether the outlet is non-commercial; add a data licence note
  (e.g. `data/README` or a LICENSE section: code MIT, data under the terms
  of each source); confirm that IMGW synop daily data are listed as
  high-value data; record the GHCN version (the version file read on
  2026-12-13 says `3.35-upd-2026121118`; the one at download time was not
  saved).
- Author: Fixed in part: exact terms quoted per source in `SOURCES.md`; `data/README.md` says code is MIT and data carry each source's terms, with the required notices (IMGW both notices, LHMT CC BY-SA, Copernicus, ECA&D acknowledgement); GHCN version file now saved at download (`ghcnd-version.txt`), the remark on WMO Resolution 40 removed. Open: whether the outlets are non-commercial (question to the owner) and whether IMGW synop daily data are high-value data; both are recorded as publication blockers in the author's state file.

### [M]4. The Moscow check uses 1 January figures as 31 December, from a source marked "to recheck"
- Where: `CRITERIA.md` "Checks against published numbers", Moscow; `SOURCES.md` S02; README "Prior work".
- Observed: lenta.ru (29 Dec 2025) says zero snow cover "1 января" 2018,
  and small depths on 1 January 2008 (2 cm), 2014 (3 cm), 2016 (3 cm); it
  gives no 31 December values and no 2019/2020 figure, and does not say
  "once in 90 years" (it says "in the early 21st century"). CRITERIA turns
  these into "31 December 2017 without snow; 2007, 2013, 2015, 2019 with 1 to
  4 cm". The news.ru link in README and S02 returns HTTP 404. The other S02
  links (Izvestia, Moskva 24) are only in the unpublished search notes. S02 status is "to recheck" but the check is already fixed in
  CRITERIA.
- Evidence: WebFetch of both URLs on 2026-12-13.
- Why it matters: a check on the wrong date can produce spurious mismatches
  or spurious passes; the public repository will cite a dead link and a
  file readers cannot see.
- Action: recheck S02 and copy the working links into `SOURCES.md`; restate
  the Moscow check on the date the sources use (1 January, which the
  station files also contain) or drop the years that rest only on 1 January
  figures; replace or archive the news.ru link.
- Author: Fixed: the Moscow check is restated in `CRITERIA.md` on 1 January as lenta.ru gives it (2018 zero; 2008 2 cm, 2014 3 cm, 2016 3 cm); `src/series.py` now outputs 1 January for Moscow. The "once in 90 years, 2017" claim is now sourced to mentoday.ru (Central UGMS, S03; news.ru is 404) and compared as a quote, not a test. lenta.ru, mentoday.ru and Moskva 24 were opened by the author on 2026-12-13 and are S02-S04 in `SOURCES.md`; README links replaced.

### [M]5. Station notes contradict what the ECA&D blend actually contains (Riga, Brest)
- Where: `data/stations.csv` notes; `CRITERIA.md` dated note on Brest.
- Observed: `stations.csv` says "ECA&D 21960 RIGA LU not used", but the blend
  for RIGA (446) takes all 31 December values 2019-2025 from the RIGA LU
  source (SOUID 219179 in the source list, 119179 in the data file; 3 m
  elevation, about 4 km from the old site). This is not disclosed in
  CRITERIA. For Brest the note says "922 TERESPOL ... not used" while the
  blend 653 uses Terespol in 29 years (disclosed in CRITERIA, but the note
  is still there). Warsaw is fine: the blend includes WARSZAWA-FILTRY from
  2004, but all 31 December values come from Okęcie.
- Evidence: SOUID per city on 31 December from `data/snow-dates.csv`;
  `ECA_blend_source_sd.txt`.
- Why it matters: Riga's only recent ECA&D years are from a different,
  central urban site; a site change at the end of the series is exactly
  what can create or hide a trend.
- Action: correct the notes; disclose Riga LU in CRITERIA like Brest; record
  the SOUID used for every city-year (already in the `station` column) and
  consider the ECA&D non-blended file (`ECA_nonblend_sd.zip`, offered on the
  same page) to control which site is used.
- Author: Fixed: notes in `data/stations.csv` corrected for Brest and Riga; Riga LU disclosed in `CRITERIA.md` (dated section, "Site changes disclosed") and in `SOURCES.md` notes; the SOUID of every ECA&D city-year stays in the `station` column. The non-blended file is not used: the blend with recorded SOUIDs gives the same control, and the site changes are reported per city.

### [m]1. Vienna check is a single-source check, with a definition gap
- Where: `CRITERIA.md`, dated note "after the Vienna check".
- Observed: "equal to GeoSphere in every decade ... in both sources", but
  GHCN Vienna 1916-2010 is the ECA&D series (flag `E`), and ECA&D Vienna is
  GeoSphere's own series (participant from the Austrian service). GeoSphere's
  table caption defines snow cover as "at least 1 cm at 50 percent of the
  observation sites", at 7:00; the 2020s figure covers 2020-2024 only.
- Why it matters: the check validates the parsing, not the data; that is
  still useful but should be described as such.
- Action: reword; state the definition difference and the 2020-2024 span.
- Author: Fixed: `CRITERIA.md` dated section "Vienna check, reworded": parsing and station check, not independent data; GeoSphere definition and the 2020-2024 span stated.

### [m]2. ERA5-Land details
- Where: `CRITERIA.md` dated corrections; `src/fetch.py` `openmeteo()`; `src/series.py` `reanalysis()`.
- Observed: (a) values come quantised to 0.01 m, so the 1 cm threshold is
  effectively ≥0.5 cm (similar to HSDSD rounding, where ≥0.5 cm counts as
  1 cm, `dataeqip.htm`); (b) Open-Meteo's own documentation says "Snow depth
  in ERA5-Land tends to be overestimated", and Cheng et al. 2024
  (Atmosphere 15:530, doi:10.3390/atmos15050530) find ERA5-Land overestimates
  snow depth against GHCN-D over Eurasia; (c) 06:00 UTC is 11:00-12:00 local
  in Yekaterinburg, Astana and Almaty, not the morning observation; (d) only
  Minsk and Brest are downloaded so far (125 records), and the file is not
  yet in the manifest; grid cells for coastal cities (Tallinn, Riga, Saint
  Petersburg, Kaliningrad) are not yet checked.
- Action: state (a) and (b) as limitations; choose the hour per time zone
  or justify 06 UTC; check the returned grid point and elevation per city
  when the download ends; add the manifest row and Copernicus attribution.
- Author: Fixed: (a), (b) in `CRITERIA.md` as limitations (Cheng et al. 2024 added as S07); (c) hour is now 06:00 local standard time per city (05, 04, 03, 01, 00 UTC), `src/series.py`; (d) download finished for all 22 cities, manifest row present, grid points checked (1.0-5.4 km from the centres, all land; listed in `SOURCES.md` notes); Copernicus attribution in `data/README.md`.

### [m]3. HSDSD notes
- Where: `SOURCES.md`; `data/stations-hsdsd.csv`.
- Observed: coordinates are given to 0.1°, so "km from centre" is
  approximate (Vilnius HSDSD 1.8 km vs 13.1 km in ECA&D/GHCN for the same
  WMO index); Minsk is listed as "doc = 27850" and Moscow as a corrected
  index "*MOSKVA (doc = 27515)" (`statdoc.htm`: asterisk = index corrected by
  NSIDC); SDC 5 (humidity written into the field) removes 66 of 736
  HSDSD station-years on 31 December since 1950; SDC 1 ("continuous snow
  melting, summer") occurs on 31 December and is read as 0 cm. Recommended
  citation is Armstrong, R. (2001), G01092 v2, doi:10.7265/N5JW8BS3.
- Action: note these in `SOURCES.md`; use the recommended citation.
- Author: Fixed: `SOURCES.md` notes (coordinate precision, doc indexes, asterisk, three stakes and <0.5 cm, SDC 5 = 66 station-years, SDC 1 read as 0) and the Armstrong 2001 citation.

### [m]4. Small accuracy issues in README and SOURCES
- README: Szwed et al. 2017 (Acta Geophysica 65) use 43 stations
  **1952**-2013, not 1951-2013. The Belarus odds on neg.by (13 Dec 2025)
  are attributed to "эксперты", not explicitly to Belhydromet (the article
  only opens with Belhydromet's autumn summary). The ZDF piece (17 Dec 2024)
  defines a white Christmas as snow cover on all three days 24-26 December;
  say so, since our definition differs.
- `data/manifest.tsv` timestamps are UTC (2026-12-12T22:33Z) while
  `SOURCES.md` says "downloaded 2026-12-13" (local); pick one.
- ECA&D SOUIDs in the data files differ from the source list by 100000 for
  non-GTS sources (data 140613 = list 240613 Terespol, 2164 = 102164); the
  SD element sub-codes (SD1, SD2, SD3, SD9) are not explained. Document the
  mapping and what the sub-codes mean before using them.
- Sources may differ in what "snow on the ground" means (GeoSphere's caption
  refers to ≥1 cm at 50% of the observation sites; Soviet practice averages
  three stakes and records <0.5 cm as 0, HSDSD `dataeqip.htm`); worth one
  sentence in the method.
- Author: Fixed: README (Szwed 1952-2013, neg.by odds attributed to experts, ZDF definition); `SOURCES.md` says dates are UTC; SOUID mapping documented, sub-codes declared unused; definitions paragraph added to `SOURCES.md` notes (and goes into the method).

### [m]5. Prior work and search log gaps
- Where: README "Prior work"; `SEARCH-LOG.md`.
- Observed: Google Scholar, eLibrary and CyberLeninka were not searched.
  Not cited but relevant: Bulygina et al. 2011 (ERL 6:045204, RIHMI
  station snow data for Russia, the upstream of two of our sources);
  Cheng et al. 2024 (ERA5-Land vs GHCN-D snow depth, relevant to the
  "cross check" claim); Meshyk, Morozova, Borushko 2021 (Vestnik BrSTU,
  snow cover in Belarus). Citing papers of Bednorz and Wibig 2008 (14 in
  Semantic Scholar) contain no date-specific analysis; the novelty claim
  (no year-by-year 31 December table, no multi-country comparison with one
  method) survives the repeated searches ("white New Year's Eve ... Moscow
  Minsk", "probability of snow cover on Christmas Eve Poland", Belarus
  Russian-language query).
- Action: add these rows to `SEARCH-LOG.md` and the three papers to Prior
  work; one Scholar query for completeness.
- Author: Fixed: `SEARCH-LOG.md` rows for the critic's searches and two more by the author; Bulygina et al. 2011, Cheng et al. 2024 and Meshyk et al. 2021 added to README "Prior work". Scholar itself was not queried (pop depth); Semantic Scholar and Crossref were.

### Note on RefChecker
`paper/refs.bib` holds only the header comment; the RefChecker run
(`reviews/refcheck.txt`) is ahead, at step 7 when the bibliography exists.
Not an item.

## Blockers
- B1: redefine and validate the GHCN "missing = no snow" rule (station-winter
  restriction, per-station validation on recent years, no inference on
  QC-flagged days, Vienna `E` years excluded) as a dated CRITERIA correction
  before any share is computed.

Author, 2026-12-13: B1 closed by the dated rule in `CRITERIA.md`; its validation is the first computation of step 7, before any share.

## Round 2 (2026-12-13)

Closure check only. Checked against the version of that day: the last
dated section of `CRITERIA.md`, `SOURCES.md`, `README.md`, `SEARCH-LOG.md`,
`data/README.md`, `data/stations.csv`, `data/manifest.tsv`, `src/fetch.py`,
`src/series.py`, `data/snow-dates.csv`, `data/ghcn-winters.csv`, raw files.
`src/series.py` regenerates `snow-dates.csv` (9,748 rows) and
`ghcn-winters.csv` exactly (set difference 0 both ways). No share, normal
comparison or ranking was computed.

### B1: not closed (one change left)
What is fixed and verified:
- flagged SNWD is kept as `flagged` and is not a candidate zero (4 rows:
  Moscow 1974-12-31 and 1975-01-01, Saint Petersburg 1981, Kazan 1993);
- GHCN values with source flag E are dropped (Vienna GHCN keeps 2 values,
  2012 and 2014, both flag S);
- validation is per station with a full confusion matrix and a limit on
  national-white years read as 0; the four Belarusian cities without a
  reference are marked "validated by country only"; IMS gives an
  out-of-sample check for 1997-2025. The rule is now applicable and
  checkable. Expected consequence, from `ghcn-winters.csv`: condition 2
  holds in 1973-2008 for only 1 year at Rostov-on-Don, 7 at Voronezh, 0 at
  Vienna, 14 at Nizhny Novgorod, 16 at Almaty and 18 at Kazan, so these
  stations will most likely fail the 20-year validation minimum and get no
  inferred zeros. That is the honest outcome, not a defect.

What remains: condition 2 measures snowiness, not transmission, and it
gates only one of the two outcomes.
- Observed: GHCN flag-S SNWD never contains zero (68,884 S values in our 22
  files, 0 zeros), so "at least 10 unflagged SNWD values in November-March"
  counts reported snow-covered days. A station that transmits normally
  fails condition 2 in a mild winter. In 2009-2024 the stations sent 1-9
  values (i.e. were transmitting, but reported fewer than 10 snow days) in
  these winters: Kaliningrad 2019/20, Kazan 2009/10, Moscow 2021/22,
  Rostov-on-Don 2011/12, Vienna 2013/14, 2019/20, 2021/22, Vilnius 2019/20,
  Warsaw 2019/20. Each such winter removes the inference for the 31 December
  before it and the one after it.
- The condition is applied only to inferred zeros: an explicit GHCN value
  (always ≥ 1 cm, since S has no zeros) counts as a white year whatever the
  neighbouring winters were. So in mild spells green years drop out while
  white years stay. It does not use the winter of Y itself, but it is still
  linked to the outcome through the persistence of mild and snowy spells,
  and it biases the known sample towards white exactly in the GHCN-only
  period (2009-2025 for most former USSR cities). This is the kind of
  coding artefact B1 was about, now in the opposite direction.
- Also, condition 3 builds the validation set from "years where 1 and 2
  hold", while explicit values enter the merged series without condition
  2: validation and application use different samples.
- Action (dated correction, before step 7): apply condition 2 to the GHCN
  year as a whole. If it fails, the GHCN value for that 31 December is not
  used, whether it is a depth or a missing value. Validate on that same
  sample. Either define "sending" in a way that does not depend on snow
  (for example, GHCN SNWD days in the neighbouring winters as a share of
  snow days in IMS or ERA5-Land at the city, with a threshold) or keep the
  count and report the results' sensitivity to its threshold (for example
  1, 10 and 30 values). The implementation of conditions 2-5 is not in the
  code yet (step 7); the scientific review should check it against this
  text.

### M1: closed
LHMT (10 files, 2016-2025, value at 06:00 UTC) and IMS (24 km 1997-2003,
4 km 2004-2025, 58 files, all present in the manifest) are fetched and read.
RIHMI is an open decision for the owner. The claim is narrowed in advance in
CRITERIA ("Claims narrowed in advance"). IMS reading: see m6-m8 below.

### M2: closed
`SOURCES.md` has the origin table. CRITERIA limits the 10% flag to
independent pairs. README "What we add" is reworded. The merge priority
puts GHCN S above `ecad_gts` inside the GTS tier, with a stated reason.

### M3: closed for this step
Terms are quoted per source in `SOURCES.md`; `data/README.md` separates code
(MIT) from data and carries the required notices (ECA&D, IMGW both notices,
LHMT CC BY-SA, Copernicus, IMS and HSDSD citations); the GHCN version file
is saved and the WMO Resolution 40 remark is gone. Two conditions stay open
until publication: whether the outlet is non-commercial, and whether IMGW
synop daily data count as high-value data. Minor: `ghcnd-version.txt` was
fetched at 23:02 UTC, about 30 minutes after the station files (22:33). GHCN
updates daily, so say "version at the time of download (fetched 30 minutes
later)".

### M4: closed
The Moscow check is restated on 1 January. `series.py` outputs 1 January
for Moscow (hsdsd 115, ecad 79, ghcn 74 rows). I opened the cited pages:
- lenta.ru (S02): the quotes match.
- mentoday.ru (S03, 1 Dec 2026): "за последние 90 лет метеонаблюдений Новый
  год без снега в Москве отмечали только раз – в 2017 году" is the author's
  paraphrase attributed to N. Tereshonok (Central UGMS). Treating it as a
  quote rather than a test is right.
- Moskva 24 (S04): 4, 32, 31 and 2 cm, as listed. The day is not stated and
  the figures are attributed to "синоптики", so it is correctly not used as
  a test.

### M5: closed
The `stations.csv` notes now say that the blend itself takes Terespol
(Brest) and RIGA LU (Riga). Riga LU is disclosed in CRITERIA ("Site changes
disclosed") and in the `SOURCES.md` notes. Not using the non-blended file is
justified, since the SOUID of every city-year is kept.

### m1: closed
The Vienna check is reworded in CRITERIA as a check of parsing and station
choice, with the GeoSphere definition and the 2020-2024 span.

### m2: closed
- ERA5-Land hour: 06:00 local standard time per city is implemented
  (`UTC_OFFSET`, default +3).
- Download: all 22 cities (1,748 rows: 76 per city, 152 for Vienna).
- Grid points: 1.0-5.4 km from the centres (recomputed).
- Manifest row present; quantisation and overestimation stated.

### m3: closed
The HSDSD notes and the Armstrong (2001) citation are in `SOURCES.md`.

### m4: closed
- README: Szwed 1952-2013; the neg.by odds are attributed to experts; the
  ZDF definition is given.
- Manifest and download dates are in UTC.
- The SOUID mapping is documented and the sub-codes are declared unused.
- The paragraph on definitions is added.

### m5: closed, with one leftover
The `SEARCH-LOG.md` rows and the three papers are added. Leftover: `SOURCES.md`
S08 (Bulygina et al. 2011) is marked "abstract to be opened before citing",
but README "Prior work" already cites it. Open it or drop the citation
(the header of `SOURCES.md` says unchecked sources are not used).

### [m]6. New: IMS 1997 can record only snow
- Where: `src/series.py` `ims_grid()` / `ims()`; `SOURCES.md` IMS note.
- Observed: the two 1997 files (`ims1997365`, `ims1998001`, 24 km v1.1) are
  in unpacked form and contain only the values 0, 164 and 165 (941,157 /
  20,297 / 87,122 cells). Sea and snow-free land are both 0 there, whereas
  the packed files from 1998-12-31 on use 0-4. `series.py` reads 0 as
  "missing", so in 1997 a city can be recorded as snow or as missing, never
  as snow-free land (20 values and 2 missing per file). The note in
  `SOURCES.md` explains the 1997 gap at Rostov-on-Don as "no land value",
  but the cause is the format.
- Why it matters: missingness that depends on the outcome, in the
  out-of-sample check of B1 condition 5 and in the station-vs-IMS
  comparison. One year only.
- Action: drop IMS 1997 (both files), or read 0 as snow-free land wherever a
  packed file (for example `ims1998365`) marks the cell as land.

### [m]7. New: 24 km cell offset, Kaliningrad
- Where: `src/series.py` `ims_cell()`, 24 km branch.
- Observed: the code puts the pole exactly between cells 511 and 512. User
  guide Table 5 gives the upper-left corner as (-12126597.0, 12126840.0) m,
  about 121 m off ±512 cells. Against `imslat/imslon_24km.bin` (lat/lon
  of the lower-left corner of each cell, as the guide says; the binary file
  starts at the upper-left), 21 of 22 cities lie inside the cell the code
  picks. Kaliningrad lies in column 668, not 669: it is 40 m from the cell
  boundary in x, and the guide's corner decides.
- Action: use the Table 5 corner (`col = floor((x + 12126597) / c)`,
  `row_top = floor((12126840 - y) / c)`). This affects Kaliningrad in
  1997-2003 only.

The 4 km reading is correct. The official 4 km lat/lon points lie at the
centres of the cells the code defines (at 0.45-0.51 of a cell in x and
0.51-0.54 in y at our latitudes, so for 4 km they behave as centres, not as
the lower-left corners the guide describes). For 25 of 27 test points the
nearest official point is the cell the code picks. The other two (Kazan, a
point in Lake Ladoga) are within about 0.2 km of a cell boundary.
Orientation also checks out: in 4 km files of 2010 and 2020 and in the
packed 24 km file of 2003, points in the Baltic, Black and North Seas, the
Gulf of Bothnia and the Caspian read as sea (1), and a Sahara point reads as
land (2). `SOURCES.md` should say which convention was used for which grid.

### [m]8. New: which IMS file describes 31 December
- Where: `CRITERIA.md` (IMS paragraph); `src/series.py` (`ims`, `ims_jan1`).
- Observed: the headers of both a v1.2 file and a v1.3 file show that the
  file named D is the analysis of day D-1, valid at 00 UTC on D.
  `ims2004366` (v1.2) says "Julian day of IMS data log: 2004365, Processing
  day Thu Dec 30 22:12"; `ims2025365` (v1.3) says data log 2025364. So the
  file named 31 December rests on imagery up to 30 December. The file named
  1 January is the analysis made on 31 December. The "v1.3 only" remark in
  the guide does not create a difference between our versions.
- Action: say this in CRITERIA and name the primary file before step 7.
  Either choice is defensible: 00 UTC on 31 December is a few hours before
  the morning observation, and the 1 January file reflects 31 December
  imagery. Then report the other file as a sensitivity check, as planned.

### Remaining blockers after round 2
- B1 (narrowed): apply condition 2 to whole GHCN years, so that it is the
  same for explicit values and inferred zeros and for validation and
  application. Either make "sending" independent of snow or report the
  sensitivity to the threshold. Do this as a dated CRITERIA correction
  before any share is computed.

No other blockers. m5 (leftover), m6, m7 and m8 should be fixed before step
7 but do not block it.

### Author, reply to round 2 (2026-12-13)
- B1: Fixed: `CRITERIA.md`, dated section "after round 2": condition 2 is
  applied to the whole GHCN value of 31 December (a failing year gives
  neither a depth nor an inferred zero), validation uses the same sample;
  primary threshold 1 SNWD value in each neighbouring winter, sensitivity
  at 10 and 30, with every share and normal comparison reported for all
  three and a direction change reported as not robust. The remaining guard
  against partial transmission is the per-station validation (false-zero
  limit) and IMS on inferred zeros. Implementation of conditions 2-5 is
  step 7 code and will be checked by the science critic against this text.
- M3 (minor): Fixed: `SOURCES.md` says the version file was fetched about
  30 minutes after the station files.
- m5 leftover: Fixed: S08 opened (IOPscience abstract: 958 Russian stations
  up to 2010); README wording reduced to what the abstract says (the
  "upstream of two of our sources" phrase removed).
- m6: Fixed: files with no snow-free land value are skipped
  (`src/series.py`), so both 1997 files drop out; `SOURCES.md` note
  corrected (the cause is the format).
- m7: Fixed: 24 km cell edges from Table 5 in `ims_cell()`; checked against
  `imslat/imslon_24km.bin`: all 22 cities inside the chosen cell
  (Kaliningrad at 0.997 of a cell from the lower-left corner in x).
- m8: Fixed: `CRITERIA.md` names the file named 31 December as primary
  (valid 00 UTC 31 December, analysis of 30 December imagery) and the
  1 January file as sensitivity; `SOURCES.md` note added.

## Round 3 (2026-12-13)

Closure check only, against the version of that day (`CRITERIA.md` section "after
round 2 of the material review", `src/series.py`, `SOURCES.md`,
`README.md`, `data/snow-dates.csv`). `src/series.py` regenerates
`snow-dates.csv` (9,704 rows) and `ghcn-winters.csv` exactly. No share,
normal comparison or ranking was computed.

### B1: closed
Condition 2 now applies to the whole GHCN value of 31 December, so a failing
year gives neither a depth nor an inferred zero. Validation uses the same
sample. The primary threshold is 1 value per neighbouring winter, with 10
and 30 reported as sensitivity checks, and a change of direction between
thresholds is reported as not robust. This removes the asymmetry between
white and green years that round 2 found. The selection now depends on the
neighbouring winters only, never on the year's own outcome, and at
threshold 1 it removes a year only if a whole neighbouring winter had no
SNWD at all.

One residual hole, recorded as M6 below (not a blocker): a transmission
gap in the winter of Y itself is not detected.

### [M]6. New: a whole winter without SNWD still gives an inferred zero for its 31 December
- Where: `CRITERIA.md`, GHCN rule, conditions 1-2 (after round 2).
- Observed: condition 2 deliberately ignores the winter of Y. At threshold
  1, a station that sent SNWD in the winters before and after Y but sent no
  SNWD on any day of November(Y) to March(Y+1) still has its 31 December Y
  read as 0 cm, as long as it reported temperature or precipitation that day.
  In `ghcn-winters.csv` such isolated empty winters exist where 31 December
  is an inference candidate: Moscow 1985, 1989, 1991; Kazan 1985, 2008,
  2010; Yekaterinburg, Mogilev, Vitebsk 1973; Minsk 1984; Gomel, Grodno,
  Vilnius 1974; Astana 1990; Almaty 1991; Voronezh 1996; Riga 1997. In
  Moscow, Kazan, Yekaterinburg or Minsk a whole November-March without
  snow on the ground is not plausible: these are gaps in transmission.
- Where they bite: in most of these years a national value exists and
  outranks GHCN in the merge. GHCN alone decides in 5 city-years: Gomel
  1974, Grodno 1974, Mogilev 1973, Vitebsk 1973 (all "validated by country
  only", in the 1970s decade and the 1961-1990 normal), and Kazan 2010 (the
  2010s and the 1991-2020 normal, after the validation period). In the
  other years they enter the validation as likely false zeros, so a usable
  station can fail its 5% limit because of a gap, not because of how it
  reports snow.
- Action: one more clause in condition 1 or 2. Read SNWD as 0 cm only if
  the station sent at least one SNWD value in the winter of Y itself, or if
  an independent source (IMS from 1997, ERA5-Land before) shows no snow
  cover at the city on every day of that winter. Without a snow-free
  winter in the independent source, an empty GHCN winter means "no
  transmission", and its 31 December is unknown. Apply the clause to
  validation and application alike. It touches about 17 city-years and
  needs no new data.

### m5 leftover: closed
S08 now reads "958 meteorological stations in Russia", up to 2010, matching
the abstract I found in round 1. It is marked checked (IOPscience
abstract). The README wording is reduced to what the abstract says.

### M3 minor: closed
`SOURCES.md` gives 22:33 UTC for the station files and says the version
file was fetched about 30 minutes later.

### m6: closed
`ims()` skips any file in which no cell is 2 (snow-free land). Both 1997
files drop out: there are no IMS rows for 1997 in `snow-dates.csv`, and the
`ims` rows fell from 638 to 616. The `SOURCES.md` note now gives the
format as the cause. Tallinn's 24 km sea cell (1998-2003) is still
disclosed.

### m7: closed
`ims_cell()` uses the Table 5 corner. Rechecked against
`imslat/imslon_24km.bin` with a point-in-cell test: all 22 cities are
inside the chosen cell, and Kaliningrad is now in column 668. The 4 km
reading is unchanged: the nearest official centre is the chosen cell for
25 of 27 test points, and the other two lie within about 0.2 km of a cell
boundary, as in round 2. `SOURCES.md` now states the convention for each
grid.

### m8: closed
`CRITERIA.md` names the file named 31 December as primary (valid at 00 UTC
on 31 December, analysis of 30 December imagery) and the 1 January file as
the sensitivity check. `SOURCES.md` records the header evidence.

### Blockers after round 3
None. M6 is open. It should be answered (fixed or disputed) before step 7,
but it does not block it.

### Author, reply to round 3 (2026-12-13)
- M6: Fixed: `CRITERIA.md`, dated section "after round 3": an inferred zero
  also needs at least one unflagged SNWD value in the winter of Y itself;
  otherwise the year is unknown, in validation and application alike. The
  independent-source branch (IMS or ERA5-Land snow-free on every day of the
  winter) is not used, because only 31 December is downloaded from those
  sources; the cost (a truly snow-free winter is dropped, not counted green)
  is stated and the dropped city-years will be listed with the results.
- No blockers remain; step 6 is closed.
