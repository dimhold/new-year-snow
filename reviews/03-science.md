# Science review 3: new-year-snow (after closing)

Reviewer: science critic (fresh context).

Scope: the whole of `paper/new-year-snow.md` and `FINDINGS.md` as they stand
on 2026-12-14, with extra care for what changed after the last round of
`reviews/02-science.md`: CLAIMS C34-C51, the `CRITERIA.md` sections
dated 2026-12-13 (after closing) and 2026-12-14, the "Checks after closing"
section of `FINDINGS.md`, and the RIHMI-WDC values sent by letter that were
folded into the station series. Also read: `README.md`, `CLAIMS.md`,
`CRITERIA.md`, `SOURCES.md` (data table), `data/README.md`,
`data/indirect-labels.csv`, `data/forum-review-items.csv`, every script in
`src/` that is not a fetcher, and the change history since that round.

## Round 1 (2026-12-14)

### What was rerun and recomputed

- **Full rerun from local raw data** (Python 3.10.11, standard library;
  a separate environment with h5py 3.16.0, numpy 2.2.6 for H10), from the topic
  folder, in this order: `series`, `merge`, `analyze`, `check_rostov`,
  `ogimet_snow`, `ogimet_calibrate`, `belarus_synop`, `synop_cities`,
  `rihmi_letter`, `people_check`, `indirect_check`, `isd_check`,
  `flickr_check`, `hsaf_check` (venv), `text_numbers`. Every script exited 0.
  Afterwards `git status` showed no change under `results/` or in
  `data/snow-dates.csv`: the whole pipeline reproduces the committed outputs
  byte for byte.
- **Numbers in the text against `results/text-numbers.csv` and the result
  files.** Every number of `paper/` tagged C01-C33, C41-C45, C51 was found in
  the rerun outputs. The decade table of the paper equals
  `results/table-decades-stations.md` cell by cell (18 rows compared by a
  script).
- **Statistics, own code.** Wilson, Newcombe (method 10), two-sided Fisher
  and the run probability (dynamic programming, independent years with the
  city's green share) were recomputed independently: Kaliningrad 18/29 vs
  11/30 gives -0.254, Newcombe [-0.4664, -0.0003], Fisher p 0.0698; Tallinn
  [-0.4149, 0.0456], p 0.187; Saint Petersburg [-0.3561, 0.0333]; Warsaw
  [-0.3885, 0.0819]; at 2 cm Warsaw [-0.4709, -0.0231], p 0.0596, Saint
  Petersburg [-0.4238, -0.0229], p 0.0575; Holm over 10 gives 0.6985 (1 cm)
  and 0.5747 for each of the 3 (2 cm). Run chances: Warsaw 0.432, Brest
  0.196, Kaliningrad 0.195, Vienna 0.791. All match `results/normals.csv`,
  `results/green-runs.csv` and the text.
- **FINDINGS-only numbers** (C34-C40, C46-C51), which `src/text_numbers.py`
  does not read back, were checked by hand against `results/people-check.csv`,
  `results/indirect-agreement.csv`, `results/isd-calibration.csv`,
  `results/hsaf-agreement.csv`, `results/hsaf-nights.csv`,
  `results/flickr-agreement.csv`, `results/rihmi-letter-summary.csv`,
  `data/indirect-labels.csv` and `data/forum-review-items.csv`. Most match;
  the exceptions are in B3.
- **Order of rules and numbers.** For every post-closing check the commit
  adding its `CRITERIA.md` section precedes the commit with its numbers
  (checked for each of the 8 sections). Since the last round of the first
  review no line of `CRITERIA.md` was deleted or rewritten (additions only;
  one pronoun changed).
  The exceptions to "rules first" are in B1.

### B1. The RIHMI letter was folded in after its values were seen; the text still says only 2 rules are post hoc and gives no run without it
- Where: `paper/new-year-snow.md`, "What I counted" ("2 rules were added after I had seen results and both are described below with what changes without them"); `FINDINGS.md`, "What it rests on" ("2 rules added after the results were seen, both disclosed and both also run without") and "Checks after closing" ("Their rules were written in `CRITERIA.md` before any comparison"); `README.md`, Method ("The 2 rules added after seeing results"); [C05], [C06], [C28], [C51].
- Observed: `CRITERIA.md` 2026-12-14 ("RIHMI letter folded into the series") says "Seen before this rule: the letter values and their summary (C51). The owner decided to fold them into the series." The summary the owner saw reported Kaliningrad bare in 12 of 13 open years. After the fold-in Kaliningrad enters the normal comparison for the first time, becomes the largest drop and the only city whose 1 cm interval excludes zero (-47 to -0.03), and supplies "the longest run of all" (8 green, 1987-1994). A second post hoc change, the merge order corrected "after the first rerun" because the letter had replaced HSDSD/ECA&D values (Kyiv 1988, Rostov 1954), is recorded only in `CRITERIA.md`. The Rostov check (C33) has no `CRITERIA.md` section at all; the CIS silence rate (C44) and the Flickr "2 snowy photos" rule are marked post hoc in `CRITERIA.md` but the blanket sentence in `FINDINGS.md` covers them too.
- Evidence: `results/merged.csv`, threshold 1: Kaliningrad has 25 values from `rihmi_letter`: 1987, 1988, 1989, 1990, 1991, 1994, 1997, 1998 (all 0 cm) and 2009-2025. So 4 of the 29 known years of 1961-1990, 16 of the 30 of 1991-2020, and 6 of the 8 years of the 1987-1994 run come from the letter. Before the letter (`results/merged.csv` of the earlier version) Kaliningrad ended in 2008 and its 1991-2020 period had 14 known years, below the 24 needed; the paper's earlier table shows Kaliningrad 1980s 5/7 and 1990s (3/5). The decision is plausible on its merits (the letter is the original archive, and in the overlap it agrees 168 of 170), but it is still a choice made after seeing which way the values went.
- Why it matters: the article's own standard is that every post hoc rule is named and its effect shown. The headline table and the one interval that excludes zero depend on a post hoc data decision that the reader is not told about as such, and the general sentences about rules written in advance are now false.
- Action: (1) Say in the article and in FINDINGS that the letter was folded in on the owner's decision after its values were seen, and list it with the other post hoc steps (also the merge-order correction; and that C33 had no rule written in advance). (2) Report the run without the letter next to the 1 cm and 2 cm results, as for the zero-winter rule: 9 cities compared, Kaliningrad not comparable, and the Kaliningrad run as it stood. Narrow "Their rules were written ... before any comparison" to the checks for which it holds.
- Author: Fixed. `CRITERIA.md` 2026-12-14 "after the science review" lists every post hoc step (original before copy, zero-winter rule, letter fold-in, merge-order correction, C33 Rostov check, C44 silence rate, Flickr 2-photo rule). New run without the letter: `src/analyze.py` writes `stations_without_letter` into `results/decades.csv` and `normals.csv` and `results/green-runs-without-letter.csv`; new claim C53 (9 cities, unchanged numbers; Kaliningrad 14 known years in 1991-2020, not compared; longest run 3, 1954-1956; 6 of the 8 run years from the letter; raw p 0.038 without both earlier corrections). Paper: "What I counted" now says 4 steps came after seeing results and that the letter values were added after I had seen them; normals and run paragraphs give the run without the letter; the merge-order correction is told in "Where the stations go quiet". FINDINGS: Answer has a bullet on the letter; "What it rests on" lists the post hoc steps; "Checks after closing" narrows "rules written before" to exclude these steps and the 2 post hoc counts. README Method updated. The 2 cm results without the letter are the same as with it for the 9 cities (the letter touches only Kaliningrad and Rostov), stated in C05.

### B2. Photo labels for the cities without a station disagree with measured SYNOP depths, and FINDINGS keeps both versions
- Where: `FINDINGS.md`, "Checks after closing", photos paragraph ("So photos are a fair check where a station is missing ... ERA5-Land called 28 green nights white and no white night green") and the next paragraph ("That settles one gap above. Minsk had a white New Year's Eve ... in none of 8 from 2017 to 2024. Gomel had none from 2019 to 2024 ... The ERA5-Land counts for the Belarusian cities without a station are too high"); [C38], [C39]; against [C42], [C45], [C48].
- Observed: the photo labels (C37-C39) were written before the SYNOP readings (C41-C45) existed and were never set against them. The SYNOP snow group passed its calibration (49 of 51, then 35 of 35) and gives measured depths. On the nights where both exist, the photo label is `green` while the report has snow in 14 of 68 city years; the reverse never occurs. Minsk 2019-2022 are `green` by photos and 6, 2, 6, 15 cm by the report; Minsk 2018 is `patchy` with 13 cm. Minsk 2021 also has a forum post with 6 cm (C48, counted as agreeing with the report) while its photo label is `green`. Gomel 2019, 2021, 2022 are `green` by photos and 1, 3, 1 cm by the report.
- Evidence: own join of `data/indirect-labels.csv` (no service-only rows) with `results/belarus-synop.csv` and `results/synop-cities.csv`: 54 agree, 14 disagree (Almaty 2025 5 cm; Gomel 2019 1, 2021 3, 2022 1; Grodno 2017 1; Kyiv 2021 2; Minsk 2019 6, 2020 2, 2021 6, 2022 15; Mogilev 2020 2, 2022 7; Vitebsk 2015 1, 2016 5). Of the 28 "ERA5-Land white, photos green" nights behind C38, 12 have a SYNOP report with snow: Almaty 2025, Kyiv 2021, Minsk 2019-2022, Gomel 2019, 2021, 2022, Mogilev 2020, 2022, Vitebsk 2016. FINDINGS also states, from the reports, "Minsk 13 white New Year's Eves in the 18 years after 2007", which cannot hold together with "none of 8 from 2017 to 2024" unless the 2018-2022 reports are wrong.
- Why it matters: "photos are a fair check where a station is missing" and "the model disagrees in one direction only" are presented as findings, and the Minsk and Gomel runs are given as settled. Against measurements the photo channel misses snow 1 time in 5 in exactly these cities, with depths up to 15 cm, so the one-way disagreement with ERA5-Land is partly a property of the photos (cleared city-centre streets, thin layers), not only of the model. A reader taking FINDINGS at face value gets two incompatible answers for Minsk 2018-2022.
- Action: Add the photo-vs-SYNOP comparison (counts above) to CLAIMS and FINDINGS. Narrow C38 to the nights without a SYNOP answer, or report how many of the 28 are contradicted by a report. Withdraw "That settles one gap above" and the Minsk/Gomel run statements, or restate them as "photos show bare streets; the station reports had snow in 2018-2022", with the reports taking precedence as measured values. Keep "ERA5-Land counts are likely too high" only on the station overlap (C11) and the silent-year count (C42).
- Author: Fixed. `src/indirect_check.py` now joins the photo labels with the SYNOP snow group (`synop_white` in `results/indirect-check.csv` and `indirect-agreement.csv`) and adds the group "without a station value or a SYNOP answer". New claim C52: 65 city years with both, agree 51, photo green and report white 14 (your list), reverse 0. C38 narrowed: where neither a station nor a report answers, ERA5-Land 14 of 41 and IMS 8 of 41, reverse 0; the 28 of 100 is kept with "12 of those 28 have snow in the report". C39 restated: photos show bare streets in Minsk 2017-2024, reports have snow in 2018-2022 and take precedence; Gomel the same. FINDINGS: "photos are a fair check" and "That settles one gap above" withdrawn; the photo paragraph now says photos miss snow about 1 time in 5 where measured, and "ERA5-Land counts are likely too high" rests on C11 only. The CRITERIA section of 2026-12-14 (after the review) records that a measurement takes precedence over a photo label.

### B3. Numbers and statements left stale by the rerun of 14 December
- Where: `FINDINGS.md`, `paper/new-year-snow.md`, `CLAIMS.md` as listed.
- Observed and Evidence:
  1. `FINDINGS.md`, "What we do not know": "every 1 cm interval reaches zero [C05]". `results/normals.csv`: Kaliningrad 1 cm Newcombe upper -0.0003; the Answer section of the same file says the interval "stops just short of zero".
  2. [C40] "white in 14 of the 16 cities with a label" (CLAIMS, FINDINGS). `data/indirect-labels.csv` has 17 labels for 2025, 15 white (green: Vienna, Almaty). Vitebsk 2025 was added after C40 was written; C39 already lists Vitebsk 2025 as white. Correct: 15 of 17.
  3. [C23] "Station series end between 1992 and 2008" (paper, FINDINGS, CLAIMS) and "Minsk, whose station series ends in 2008, was white in 13 of the 18 years after that" (paper). `results/merged.csv`: last known year Minsk 2007, Kyiv 1992, Almaty 2005, Astana 2005. The "2008" was Kaliningrad's end before the letter. "18 years after that" (2008-2025) is right only with 2007.
  4. Paper, "Where the stations go quiet": "Rostov still lacks 1988-1995 and 2007-2010". `results/merged.csv`: Rostov also lacks 1970, 1971, 1972, 1975, 1976 (17 missing years in all; the decade table shows 1970s (1/5)).
  5. `FINDINGS.md`, "What it rests on": "Kaliningrad and Rostov on Don since about 2008 rest on the 31 December values that RIHMI sent". Letter values in the series: Kaliningrad 1987-1991, 1994, 1997, 1998, 2009-2025; Rostov 2006, 2011-2025.
  6. `FINDINGS.md`, last sentence: "That leaves 75 city years in 2000-2025 without a measured value." 104 - 29 = 75 ignores ISD's measured Vienna 2014 (5 cm, C46), so it is 74; the forum/service answers (C48) are a further 9.
- Why it matters: rule 1 of the review: a number that differs from its source is a blocker. Item 1 also contradicts the Answer section of the same file.
- Action: fix each item in `CLAIMS.md` first, then the text. To stop this class of error, extend `src/text_numbers.py` to the FINDINGS-only claims (C34-C40, C46-C51), see M3.
- Author: Fixed, each in CLAIMS first. (1) FINDINGS "What we do not know": "only Kaliningrad's 1 cm interval stops short of zero, and it does so only with the letter". (2) C40 15 of 17, now read back by `text_numbers.py`. (3) C23: Minsk 2007, Kyiv 1992, Almaty and Astana 2005, in paper, FINDINGS and CLAIMS, read back. (4) Paper and C23: Rostov lacks 17 years, 1970-1972, 1975-1976, 1988-1995, 2007-2010, read back. (5) FINDINGS lists the letter years exactly (Kaliningrad 1987-1991, 1994, 1997, 1998, 2009-2025; Rostov 2006, 2011-2025). (6) The open count: the itemised list of 14 December sums to 103, not 104 (an addition slip in my log); so 103 before the letter, 74 after it, 73 without any measured value once ISD's Vienna 2014 is counted. `text_numbers.py` now computes this (C51); CLAIMS C46, C51 and the CRITERIA note say so.

### M1. Missing years in the RIHMI copies are not missing at random
- Where: paper, decade table and "Some cells come from a different place"; "What this does not show"; [C23], [C51].
- Observed: every one of the 8 Kaliningrad years 1987-1998 that ECA&D and HSDSD lack and the letter filled is green (0 cm, Q1 = 1 "no snow"). In ECA&D Kaliningrad, -9999 with flag 9 covers whole stretches around those dates. `data/national-winters.csv` shows many RIHMI-derived winters (HSDSD and ECA&D, 1966-1998) whose valid days are nearly all snow days, e.g. Kaliningrad ECA&D 1990/91 48 valid, 39 with snow; 1991/92 42 and 37; Rostov HSDSD 1966-1975 every valid day white. The copies appear to drop many snow-free days.
- Evidence: `results/merged.csv` (letter rows), `data/raw/ecad/SD_STAID000077.txt` lines for 19911231, 19941231, 19971231, 19981231 (-9999, flag 9), `data/raw/rihmi-letter/files/26702.csv` (0;0;1;0;0), `data/national-winters.csv`. Before the letter the Kaliningrad 1990s cell read (3/5), after it 3/10.
- Why it matters: "white / years with a value" leans white wherever a copy has gaps that the original archive or the letter has not filled: Vilnius 1989 and 1994-1999, Almaty and Astana 1996-2000, the bracketed cells generally. Most of the 10 compared cities are not affected (complete or filled), so the normals stand, but the decade table and the "white in every year with a record" sentences rest on the assumption that gaps are random.
- Action: State the Kaliningrad 8-of-8 finding as a property of the copies and add a limitation sentence: years missing from HSDSD/ECA&D are more often green, so shares with gaps may be too white. No new work needed.
- Author: Fixed. FINDINGS "What we do not know" and the paper after the decade table: the 8 Kaliningrad years of 1987-1998 filled by the letter are all green, so years missing from the RIHMI copies are more often green and cells with gaps may lean white (C53).

### M2. Forum and service answers: two open years do not meet the rule set in advance; patchy cases left out of "9 of 9"
- Where: `FINDINGS.md`, "More channels" ("They settle 9 more of the open city years ... in 2025 Nizhny Novgorod was white"); [C48]; `CRITERIA.md` 2026-12-14, "National monthly climate reviews" and "Weather-forum posts".
- Observed: (a) Nizhny Novgorod 2025 rests on 2 posts at 19:15 and 21:38 on 31 December: "snow is falling almost all day" and "10 cm I think surely? / I think so". This describes the evening after a day of snowfall, not the morning, and the depth is a guess. The rule asks for a post "stating depth or 'no snow / all white'". (b) Kyiv 2017 (service) is "by the 27th it had fully melted (inferred for 31 December)". The rule for reviews requires that the statement "fixes the end of December (31 December, 1 January, 'at the end of the month' with a depth)". (c) The calibration "9 of 9" leaves out Minsk 2018 (`patchy` by the forum, 13 cm by the report) and Gomel 2019 (`patchy`, 1 cm). The photo rule asks that `patchy` be reported apart, and here it is not.
- Evidence: `data/forum-review-items.csv` rows for Nizhny Novgorod 2025, Kyiv 2017, Minsk 2018, Gomel 2019; `results/belarus-synop.csv`. The Wilson 95% lower bound for 9 of 9 is 70%.
- Why it matters: "settle" overstates single posts with a 9-night calibration, and 2 of the 9 answers fall outside the rule written before counting. Your own C47 shows that snow falling on 31 December after a bare morning is common (72 city years), which is exactly the Nizhny Novgorod case.
- Action: Drop Nizhny Novgorod 2025 and Kyiv 2017 from the answered years, or keep them marked as outside the rule. Report the 2 patchy-vs-white cases next to "9 of 9". Use "suggest" instead of "settle".
- Author: Fixed. Nizhny Novgorod 2025 and Kyiv 2017 are listed as outside the rule (CRITERIA 2026-12-14 after the review; C48; FINDINGS). The 3 patchy nights with a measured value (Minsk 2018 13 cm, Gomel 2019 1 cm, Vienna 2024 0 cm) are reported next to 9 of 9. "Settle" replaced by "suggest"; the answered open years are now 7, all green; Wilson lower bound 70% in C48. All of this is read back by `text_numbers.py`.

### M3. Reproducibility: README commands, manifest and read-back do not cover the post-closing checks
- Where: `README.md`, "Reproducibility"; `data/manifest.tsv`; `src/text_numbers.py`.
- Observed: (a) The command list omits `people_check.py`, `indirect_check.py`, `isd_check.py`, `flickr_check.py` and does not give the place of `rihmi_letter.py` (it reads `results/merged.csv`, `synop-cities.csv` and `belarus-synop.csv`, so it has to run after `synop_cities.py`) or of `hsaf_check.py` (after `indirect_check.py`). (b) The h5py and numpy versions are not given (the venv used here has h5py 3.16.0, numpy 2.2.6; `hsaf_pictures.py` also needs Pillow 12.3.0). (c) "The sha256 of every file used is in `data/manifest.tsv`" is no longer true: the manifest has only the downloads of 12-13 December. OGIMET (`data/raw/ogimet/`), ISD/GSOD (`data/raw/isd/`), the letter files and the H10 files are missing from it; `SOURCES.md` holds a hash for the H10 package and the letter archive only. (d) `src/text_numbers.py` reads none of the outputs behind C34-C40 and C46-C51, so those FINDINGS numbers are typed by hand. This is how C40 went stale (B3). (e) "The last 3 steps take about 20 s ... checked by the science reviewer on a copy" describes round 2, before the post-closing scripts.
- Evidence: README text; `data/manifest.tsv` timestamps (all 2026-12-12/13); `grep csv src/text_numbers.py`. The full rerun above did reproduce every output byte for byte, so the code is fine; what is missing is the record.
- Why it matters: a reader cannot rerun the post-closing checks from the README alone or see whether the OGIMET and ISD inputs changed.
- Action: Complete the command list in run order, with the venv versions. Add the post-closing raw files (or one hash per directory) to the manifest. Extend `text_numbers.py` to the FINDINGS-only claims. Update the timing and rerun note.
- Author: Fixed. README: full command list in run order (rihmi_letter after synop_cities, then people_check, isd_fetch, isd_check, indirect_check, flickr_check, hsaf_check, text_numbers), venv versions h5py 3.16.0, numpy 2.2.6, Pillow 12.3.0 for hsaf_pictures; the rerun note now names your rerun of 14 December. `data/manifest.tsv`: 163 rows added (OGIMET 131, ISD 4, letter 5, H10 package and files, Flickr metadata) with sha256 and file time. `src/text_numbers.py` now reads back C23, C37, C38, C40, C46-C48, C50-C52.

### M4. OGIMET, ISD/GSOD and the letter have no stated terms, yet derived values are in `results/`
- Where: `SOURCES.md` (data table), `data/README.md`; paper "Data and code" ("All scripts, the merged series and every table are in this repository").
- Observed: OGIMET carries C41-C45, a whole section of the article, and NOAA ISD/GSOD carries C46-C47. Neither has a row in the `SOURCES.md` data table or in `data/README.md` (no terms, version or hash). For the letter, `data/README.md` says "no terms stated ... only derived values". But `results/merged.csv`, `results/rihmi-letter.csv` and `data/snow-dates.csv` contain every letter value with its year, so in effect the data are republished. The paper's source list begins "Every open source of daily snow depth I could find went in" and then lists the letter, which is not open.
- Evidence: `grep -i ogimet SOURCES.md data/README.md` finds nothing; `results/rihmi-letter.csv` has 236 rows.
- Why it matters: access is `internal` now, but the folder is meant to be ready for a public repository. Republishing values whose terms are unknown is a decision for the owner, not a default.
- Action: Add data-table rows for OGIMET and ISD/GSOD with their terms. Ask RIHMI-WDC, or decide explicitly, whether derived 31 December values may be published, and record that. Reword "open source" for the letter.
- Author: Partly fixed. SOURCES data table and `data/README.md` now have rows for OGIMET (licence page: coded reports are copyright of each national service, WMO Resolution 40; tables usable with a link to OGIMET) and NOAA ISD/GSOD (metadata C00532, C00516: disclaimers and a citation, no redistribution terms), plus H10 (CC BY 4.0). The paper no longer says every source is open: the letter is "the one source that is not open". Whether the derived letter values may be published is put to the owner before the public repository is made; the decision will be recorded in `data/README.md`.

### M5. Novelty statements not updated after the post-closing searches
- Where: `README.md`, Prior work ("Nobody has published a year by year table of snow on the ground on 31 December for any of our 22 cities"); paper, "That gives the Belarusian regional centres their first open station record".
- Observed: the people check found a Kaliningrad weather channel list of the years with snow cover on 31 December, 2004-2023 (newkaliningrad.ru 2024; `results/people-check.csv`, C34). That is a year-by-year record for one of the 22 cities. "First open station record" for Grodno, Gomel, Mogilev and Vitebsk is a priority claim with no prior-work search behind it. OGIMET and rp5.ru already publish the same reports openly; what is new is reading the snow group for 31 December.
- Evidence: `results/people-check.csv` (Kaliningrad rows); README Prior work.
- Why it matters: a "first" or "nobody has" that a source in the same topic contradicts undermines the rest of the prior-work section.
- Action: Narrow to "for most of our cities", naming the Kaliningrad list. Replace "first open station record" with "a station record of white years".
- Author: Fixed. README Prior work: "no published year by year table ... for most of our 22 cities", naming the Kaliningrad weather channel list (C34). Paper: "a station record of their white years" instead of "their first open station record".

### m1. "Belhydromet's" odds are attributed to unnamed experts in the source
- Where: `FINDINGS.md`, "What weather services and newspapers said" ("Belhydromet's 'once in 4-5 years without snow'").
- Observed: README Prior work and `results/people-check.csv` give the source as "neg.by 2025, 'experts'", in an article that opens with Belhydromet's autumn summary.
- Action: "the odds quoted by neg.by (experts, no service named)".
- Author: Fixed in FINDINGS: "The odds quoted by neg.by from unnamed experts".

### m2. Snowfall "after a bare morning" overstates what the flag shows
- Where: `FINDINGS.md`, "More channels" ("on 72 days the snow fell after a bare morning"); [C47].
- Observed: `src/isd_check.py` flags snowfall at any hour 00-21 UTC, before the morning reading too, and counts mixed rain and snow (ww 68-69, 83-84).
- Action: "on 72 days snow or sleet was reported on 31 December although the morning reading was 0 cm".
- Author: Fixed in FINDINGS and C47: "on 72 days snow or sleet was reported on 31 December although the morning reading was 0 cm".

### m3. H10: area, city count and class names differ from what was set in advance
- Where: [C50]; `CRITERIA.md` 2026-12-13 H10 section ("covers 25-75° N, 25° W-45° E: the 16 European cities").
- Observed: the script reads 20 cities, including Kazan (49.1° E) and Yekaterinburg (60.6° E), so 280 = 20 × 14 city nights. Code 170, read as "water", appears at Minsk (2 nights) and Yekaterinburg (2), neither of which is on water. Code 212, identified as polar night north of 68° N, fills Saint Petersburg, Riga and Tallinn (57-60° N) and 10 Yekaterinburg nights. Without Kazan and Yekaterinburg the answer rate is 28 of 252 (11%), so the decision (below 30%) does not change.
- Evidence: `results/hsaf-nights.csv`, counts of `h10_code` by city.
- Action: Note the deviation in scope, call 170 and 212 "no answer (class not identified)" instead of "water" and "dark", or explain them.
- Author: Fixed. CRITERIA (after the review) records the 20 cities and the reading of 170 and 212 as "no answer (class not identified)"; C50 gives 28 of 252 (11%) without Kazan and Yekaterinburg and the code counts, read back by `text_numbers.py`. FINDINGS: "cloud (70%) or classes I could not identify".

### m4. Rostov letter: station history and the 2006 zero
- Where: paper, "A bug in a public archive" (Rostov 2006 "now counts as green"); "Where the stations go quiet".
- Observed: `CRITERIA.md` records that the sender warned "Rostov had different stations at different times", and 16 of the 59 known Rostov years, including all of 2011-2025, now come from the letter (index 34730, while HSDSD is 34731). The paper does not say this. For 31 December 2006 the letter's 0 cm stands against IMS and ERA5-Land (both white) and a silent report. That is the configuration the zero-winter rule treats as unknown, but here it counts as green because the rule needs a whole winter.
- Action: Add Rostov to the "different place or instrument" paragraph, and say that 2006 is green against the satellite map without the check the rule would apply.
- Author: Fixed. Paper, "different place or instrument" paragraph: Rostov changed stations, values from 2011 come from the letter under a different station number (C33). The 2006 sentence now says the snowless-winter rule would have made such a zero unknown but needs a whole winter. FINDINGS lists the Rostov station change among the unknowns.

### m5. Claim tags in FINDINGS without evidence tags
- Where: `FINDINGS.md`, "Checks after closing": [C35], [C36], [C38], [C39][C40], [C42] (Minsk 13/18 in "What we do not know"), [C44], [C45][C51], [C46], [C47], [C48], [C49], [C50], [C51].
- Observed: the tagging rule asks for a claim tag and an evidence tag after each statement. These carry only the claim id. The rows in `CLAIMS.md` do have evidence.
- Action: add the `[out: ...]` or `[S..]` tag.
- Author: Fixed: every claim tag in "Checks after closing" and "What we do not know" now carries an `[out: ...]` or `[S..]` tag.

### m6. Small wording points
- `FINDINGS.md`: "Silence stays unknown: near Belarus it meant less than 1 cm in 24 of 26 cases". The 3 stations are Saint Petersburg, Brest and Voronezh, and the count is post hoc (the paper says so; FINDINGS does not).
- `FINDINGS.md`: the heading "Checks after closing (13 December 2026)" covers work of 14 December.
- `FINDINGS.md`, Answer: "has probably become somewhat rarer" rests on a direction count (7 down, 0 up of 10; ERA5-Land 13, 0 of 22) across cities that share winters, with no pooled test. Say what "probably" rests on.
- Without both post hoc corrections Kaliningrad's raw Fisher p is 0.038 (interval -50 to -3). FINDINGS says only "gains one white year". Mention it with the sensitivity, so the reader sees which way the corrections move the one near-significant city.
- Author: Fixed. Silence count now names the 3 stations and says it was made after the fact; heading "Checks after closing (13-14 December 2026)"; the Answer says what "probably" rests on (directions, not a test, in cities that share winters); Kaliningrad's p 0.038 without both earlier corrections is given with the sensitivity (C53).

### Checked and found in order
- All numbers tagged C01-C33 and C41-C45 in the paper; the decade table; C29 shares; C33 Rostov runs and winter counts; C34 (Minsk 24/30, Brest 39/75, Moscow 1 January depths, Riga 5 of 8); C35; C37 (78 of 86, misses 5 + 3 with the stated depths); C38 counts as computed; C41-C45; C46 (356 of 365); C47 (367/439 = 84%, 120/272 = 44%); C49 (27 of 35); C50 (29 of 280; 195, 52, 4); C51 (168 of 170; 29 of 104; Kaliningrad 13 of 13, 1 white; Rostov 16 of 20, 6 white; photos 17 of 17; ERA5-Land 24 of 29; IMS 22 of 29).
- The Flickr channel follows its pre-registered rule: calibration below 80%, no open year labelled; the later rule was not applied and is described as exploratory.
- The ISD fill (Vienna 2014) follows the 90% bar set in advance.

## Blockers (round 1)

- B1. The RIHMI letter was folded in after its values were seen; this, the merge-order correction and the unregistered Rostov check are not disclosed in the text, the "2 rules" and "rules written before any comparison" statements are false, and there is no run without the letter.
- B2. Photo labels disagree with measured SYNOP depths in 14 of 68 city years (all one way); C38/C39 and "That settles one gap" contradict the SYNOP counts given in the same file.
- B3. Stale numbers after the rerun: "every 1 cm interval reaches zero"; C40 14 of 16 (15 of 17); series end "2008" (2007); Rostov missing years; "since about 2008"; 75 open years (74).

## Round 2 (2026-12-14)

Scope: only the closures of round 1: the `CRITERIA.md` section "after the
science review of the post-closing checks", marked post hoc, and the fixes.

**Rerun.** Same commands as in round 1, in the same order (`series`,
`merge`, `analyze`, `check_rostov`, `ogimet_snow`, `ogimet_calibrate`,
`belarus_synop`, `synop_cities`, `rihmi_letter`, `people_check`,
`indirect_check`, `isd_check`, `flickr_check`, `hsaf_check` in
its own environment, `text_numbers`). All exited 0. Afterwards `git status`
showed no change under `results/` or in `data/snow-dates.csv`; the new
outputs (`stations_without_letter`, `green-runs-without-letter.csv`, the
`synop_white` column, the new `text-numbers.csv` rows) reproduce byte for
byte. All 163 new rows of `data/manifest.tsv` were
hashed: 163 of 163 sha256 match the files on disk.

**Independent checks of the new numbers.**
- Run without the letter: the series of current `results/merged.csv`
  without the `rihmi_letter` rows equals the merged series before
  the fold-in in every city-year, known/unknown and white/green (1142 of
  1142). So `stations_without_letter` is indeed "the series as it stood".
  In `normals.csv` the 9 compared cities have identical rows with and
  without the letter; Kaliningrad goes to 18/25 and 7/14 (not compared),
  Rostov 9/22 and 3/10. `green-runs-without-letter.csv`: Kaliningrad 3,
  1954-1956. Decades without the letter: Kaliningrad 1980s 5/7, 1990s 3/5,
  2000s 4/9, nothing after. All as in C53.
- Open city years: an own count from `results/merged.csv`,
  `belarus-synop.csv` and `synop-cities.csv` (no station value and no SYNOP
  white/green/patchy, 2000-2025, with letter rows treated as absent) gives
  103 (Rostov 20, Kaliningrad 13, Vienna 13, Grodno 12, Gomel 11, Riga 8,
  Mogilev 7, Kyiv 6, Minsk 5, Vitebsk 5, Almaty, Nizhny Novgorod, Vilnius
  1 each). The itemised list of 14 December does sum to 103; "104" was an
  addition slip. With the letter rows: 74. Vienna 2014 is among the 74 and
  is answered by ISD with 5 cm, so 73 have no measured value. The author's
  reasoning holds.
- Photos against SYNOP: `indirect-agreement.csv` gives 65 city years
  without service-only labels, 51 agree, 14 photo green / report white, 0
  reverse. This matches round 1 (my 68 included 3 service-only rows). Of the
  58 nights on which the report has snow and the photo label is white or
  green, the photos say green on 14 (24%).

### Closures

- **B1. Closed.** The paper ("What I counted": 4 steps after seeing results,
  the letter added "after I had seen them"; the normals and run paragraphs
  with the run without the letter; the merge-order correction in "Where the
  stations go quiet"), FINDINGS (Answer bullet on the letter, "What it
  rests on" listing the post hoc steps, "Checks after closing" narrowed),
  README Method and C05, C28, C33, C53 now disclose the fold-in and give the
  run without it. The numbers were verified as above. One residue is below
  (m7).
- **B2. Closed.** C52 adds the comparison; C38 is narrowed to the 41 city
  years without a station or report (ERA5-Land 14, IMS 8, reverse 0, checked
  in `indirect-agreement.csv`) and keeps the 28 of 100 with "12 of those 28
  have snow in the report"; C39 now says the reports take precedence for
  Minsk 2018-2022 and Gomel 2019, 2021, 2022. "Photos are a fair check" and
  "That settles one gap" are gone. The precedence rule is recorded in
  `CRITERIA.md` as post hoc. Two wording slips in the new text are in m8.
- **B3. Closed.** (1) FINDINGS: "only Kaliningrad's 1 cm interval stops
  short of zero, and it does so only with the letter", correct. (2) C40 15
  of 17, read back. (3) Minsk 2007, Kyiv 1992, Almaty and Astana 2005 in
  paper, FINDINGS and CLAIMS, read back (C23 rows of `text-numbers.csv`).
  (4) Rostov's 17 missing years listed and read back. (5) Letter years
  listed exactly. (6) 103 / 74 / 73, independently confirmed; no "104",
  "14 of 16", "1992 and 2008", "since about 2008" or "every 1 cm interval"
  is left in the texts (grep), except where C46 explains the slip.
- **M1. Closed.** The paper (after the decade table) and FINDINGS ("What we
  do not know") state the 8-of-8 Kaliningrad finding and that cells with
  gaps may lean white.
- **M2. Closed**, with a note (m9). Nizhny Novgorod 2025 and Kyiv 2017 are
  listed outside the rule; the 3 patchy nights with a measured value are
  reported; "suggest" replaces "settle"; 7 open years answered, all green;
  Wilson bound in C48; read back.
- **M3. Closed**, with one slip (m10). README lists the commands in run
  order with the venv versions; the manifest covers the post-closing raw
  files (hashes verified); `text_numbers.py` reads back C23, C37, C38, C40,
  C46-C48, C50-C52. The timing note is updated.
- **M4. Not closed, by agreement.** OGIMET and ISD/GSOD now have rows with
  their terms in `SOURCES.md` and `data/README.md`, H10 has its licence,
  and the paper calls the letter "the one source that is not open". Whether
  the letter-derived values may be published remains with the owner. This
  does not block the `internal` text; it must be settled and recorded in
  `data/README.md` before any public repository, since `results/merged.csv`,
  `results/rihmi-letter.csv` and `data/snow-dates.csv` carry every letter
  value.
- **M5. Closed.** README Prior work: "for most of our 22 cities", naming the
  Kaliningrad weather channel list; paper: "a station record of their white
  years".
- **m1. Closed** ("odds quoted by neg.by from unnamed experts").
- **m2. Closed** (snow or sleet at any hour with 0 cm in the morning, in
  FINDINGS and C47).
- **m3. Closed** (20 cities recorded as a deviation; codes 170 and 212 "not
  identified"; 28 of 252 without Kazan and Yekaterinburg, read back).
- **m4. Closed** (Rostov's change of station in the paper and FINDINGS; the
  2006 zero explained against the snowless-winter rule).
- **m5. Closed** (evidence tags added in "Checks after closing" and "What we
  do not know").
- **m6. Closed** (silence count names the 3 stations and is marked after the
  fact; heading 13-14 December; "probably" explained; p 0.038 given).

### New comments from the fixes

### B4. FINDINGS credits this review with an independent rebuild it did not do
- Where: `FINDINGS.md`, "What it rests on": "2 critics who wrote their own code reproduced the merged series, the normals and every number in the text, the second after the letter was folded in (`reviews/02-science.md`, `reviews/03-science.md`)".
- Observed: this review reran the topic's own scripts and found byte-identical outputs. With its own code it recomputed the statistics (Wilson, Newcombe, Fisher, Holm, run chances), the photo/SYNOP join and the open-year count, and it checked the numbers of the text against the outputs. It did not write independent readers for the raw archives or rebuild the merged series; only `reviews/02-science.md` did that, before the post-closing additions. The new merged rows (the letter, the merge-order fix) have been rerun but not rebuilt independently.
- Evidence: `reviews/03-science.md`, "What was rerun and recomputed" (round 1) and the rerun note above.
- Why it matters: FINDINGS is the file projects read, and this sentence is the stated evidence for trusting the pipeline after the fold-in. It overstates what was checked.
- Action: say what each review did: review 2 rebuilt the merged series and the normals with independent code before the letter; review 3 reran the pipeline byte for byte after the fold-in and recomputed the statistics and the post-closing counts with its own code.
- Author: Fixed. FINDINGS now says what each review did: review 2 rebuilt the merged series and normals with its own code before the letter; review 3 reran the scripts to identical outputs after the fold-in and recomputed the statistics and the counts added after closing, without rebuilding the series.

### m7. "2 counts marked post hoc below": only one is marked
- Where: `FINDINGS.md`, "Checks after closing", first paragraph.
- Observed: the only count marked after the fact below is the silence rate (24 of 26). The photo-against-SYNOP comparison (C52) and the re-sorting of forum answers by the rule (C48) were both added after this review. `CRITERIA.md` marks them post hoc, but FINDINGS does not. Both make the text more cautious, so nothing is inflated.
- Action: mark C52 and the C48 re-sort as added after the review, or change "2 counts" to match what is marked.
- Author: Fixed. FINDINGS: "3 comparisons marked post hoc below"; the photo-against-report comparison and the sorting of forum answers by the rule are now marked as done after the science review (FINDINGS, C48, C52).

### m8. Two wordings in the new photo paragraph
- Where: `FINDINGS.md`, photos paragraph; C52 "direction and size".
- Observed: (a) "photos miss snow about 1 time in 5 where a station measured it". The comparison is with the SYNOP report, not a station series, and among the 58 nights on which the report has snow the photos say green on 14, which is about 1 in 4 (24%). 14 of 65 (22%) is the disagreement over all nights. (b) "ERA5-Land called white 14 of 41 nights that the photos show green" reads as if all 41 were green nights. The 41 are all labelled nights, and 14 of them are photo-green and model-white.
- Action: "where the report measured snow, the photos show bare ground on 14 of 58 nights (about 1 in 4)"; "of 41 labelled nights, 14 are green in the photos and white in the model, none the other way". Apply the same in C52.
- Author: Fixed as proposed in FINDINGS and C52: 14 of 58 nights (about 1 in 4) where the report measured snow; "41 nights have a label: 14 are green in the photos and white in ERA5-Land, none the other way".

### m9. The forum rule as restated in `CRITERIA.md` does not match the posts counted
- Where: `CRITERIA.md`, 2026-12-14 after the science review ("an item counts only if it meets the rule ... as written (the morning or night of 31 December, ...)"); C48.
- Observed: the rule of 2026-12-14 says "a post dated 31 December or 1 January before noon". The restatement narrows it to "the morning or night of 31 December". 3 of the 7 green answers rest on afternoon posts: Minsk 2024 13:38, Minsk 2017 17:27, Grodno 2019 17:28. They meet the rule as written but not the paraphrase. An evening "no snow" also describes the evening, not the morning (a thaw can clear a morning layer), although for green answers this matters less than for Nizhny Novgorod.
- Action: quote the rule as written instead of paraphrasing it, and add to C48 that several green answers come from afternoon or evening posts.
- Author: Fixed. CRITERIA gets a correction line withdrawing the paraphrase and quoting the rule as written; C48 and FINDINGS say 3 of the 7 green answers rest on afternoon or evening posts (with the times in C48).

### m10. README command for `isd_fetch.py` misses its argument
- Where: `README.md`, Reproducibility, `python -I src/isd_fetch.py`.
- Observed: the script takes an output folder (`main(sys.argv[1])`, usage "python3 isd_fetch.py OUTDIR") and its docstring says it runs on a server. As written, the README command stops with an IndexError. Not run here (network).
- Action: `python -I src/isd_fetch.py data/raw/isd`, with a note that it downloads about 1400 files.
- Author: Fixed: `python -I src/isd_fetch.py data/raw/isd`, with a note on the about 1400 files.

### m11. Read-back gives a flag where the text gives a depth
- Where: `results/text-numbers.csv`, C48 "forum/service patchy on measured nights": "Minsk 2018 (measured 1)"; FINDINGS and C48 say 13 cm.
- Observed: the read-back prints the white flag, not the depth, so "13 and 1 cm" is not read back.
- Action: print the depth in `text_numbers.py`.
- Author: Fixed: the read-back prints the measured depth and its source (Minsk 2018 13 cm SYNOP, Gomel 2019 1 cm SYNOP, Vienna 2024 0 cm station).

## Blockers (round 2)

- B4. FINDINGS says this review rebuilt the merged series with its own code; it reran the scripts and recomputed the statistics and counts, but did not rebuild the series.

B1, B2 and B3 are closed. M4 stays open by agreement and must be settled by the owner before any public repository.

- Author (M4): the owner decides on the letter values before the public repository; the decision goes into `data/README.md`.

## Round 3

Scope: closures of B4 and m7-m11. Rerun of `indirect_check.py` and
`text_numbers.py`: no change under `results/`.

- **B4. Closed.** FINDINGS now says that review 2 rebuilt the merged series and the normals with its own code before the letter. Review 3 reran the scripts to identical outputs and recomputed the statistics and the post-closing counts with its own code, but did not rebuild the series. That matches what was done.
- **m7. Closed.** "3 comparisons marked post hoc below". All 3 are marked in the text: the silence count ("a count made after the fact"), C52 ("a comparison added after the science review") and the forum sorting ("Sorted after the science review"). C48 and C52 in CLAIMS say the same.
- **m8. Closed.** "Where the report measured snow, the photos show bare ground on 14 of 58 nights (about 1 in 4)". The reverse is stated as no night with photo snow and report bare (0 in `indirect-agreement.csv`). "41 nights have a label: 14 are green in the photos and white in ERA5-Land". C52 is updated to match.
- **m9. Closed.** The correction line in `CRITERIA.md` withdraws the paraphrase and restores the rule as written. C48 and FINDINGS name the 3 afternoon or evening posts.
- **m10. Closed.** README: `python -I src/isd_fetch.py data/raw/isd`, with the note about about 1400 files. Not run (network).
- **m11. Closed.** The read-back now prints the depths: Minsk 2018 13 cm SYNOP, Gomel 2019 1 cm SYNOP, Vienna 2024 0.0 cm station.

No new comments.

## Blockers (round 3)

None. M4 (publication of the letter-derived values) stays open by agreement and is the owner's decision before any public repository.

## After round 3: M4

- Author (2026-12-15): closed. The owner asked RIHMI-WDC; the centre answered by email on 2026-12-15 that the values may be published. Recorded in `data/README.md` and `SOURCES.md`; the paper says so next to "the one source that is not open". The raw file stays out of the repository.
