# Science review: new-year-snow

Reviewer: science critic (fresh context), 2026-12-13.

Scope: `paper/new-year-snow.md` against `CLAIMS.md`, `CRITERIA.md` (all dated
sections), `SOURCES.md`, `data/`, `src/series.py`, `src/merge.py`,
`src/analyze.py`, `results/`, and `reviews/01-material.md`.

## What was recomputed and how

- **Pipeline rerun.** A fresh copy of the repository was
  run with `python -I src/series.py`, `src/merge.py`, `src/analyze.py`
  (Python 3.10.11, about 20 s on a laptop). Every file in `results/` and
  `data/snow-dates.csv`, `data/ghcn-winters.csv`,
  `data/national-winters.csv` came out byte-identical to the committed files.
- **Independent rebuild.** The critic wrote separate readers for the raw
  ECA&D, HSDSD, RIHMI (`data/raw/rihmi/snow-daily-1950-2025.zip`), IMGW and
  LHMT files, applied the quality rules and merge priority as written in
  `CRITERIA.md`, and rebuilt the 31 December series for all 22 cities. With
  the zero-winter rule, the rebuild matches `results/merged.csv` in every
  city-year (no difference in known/unknown and none in white/green). GHCN
  contributes no city-year to the merged series (sources in `merged.csv`,
  threshold 1: ecad 1002, rihmi 113, hsdsd 18, lhmt 10), so the GHCN
  thresholds 1, 10 and 30 give identical shares.
- **Statistics.** Wilson, Newcombe (hybrid score, method 10) and Holm
  recomputed with the critic's own code; two-sided Fisher recomputed with
  exact rational arithmetic and checked against `scipy.stats.fisher_exact`
  (scipy 1.15.3). All values in `results/normals.csv` and
  `results/era5land-normals.csv` match to the printed precision.
- **Code check.** `newcombe()` in `src/analyze.py` is correct for p2 - p1:
  lower = d - sqrt((p2-l2)^2 + (u1-p1)^2), upper = d + sqrt((u2-p2)^2 +
  (p1-l1)^2), with Wilson limits without continuity correction. `fisher()`
  sums all tables with probability <= the observed one (relative tolerance
  1e-9), which is the standard two-sided definition and agrees with scipy.
  `holm()` is the step-down procedure with the running maximum, capped at 1.
  `wilson()` is the standard score interval.
- **Sources.** S01 (GeoSphere), S02 (lenta.ru), S03 (mentoday.ru) and S07
  (Cheng et al. 2024, MDPI page) were opened on 2026-12-13 and say what
  `SOURCES.md` records (details under m1 and m3).

Matrix of claims: C01, C02, C03 (Kazan, Yekaterinburg), C04, C05, C07, C08,
C09, C10, C13, C14, C15, C18, C19, C20, C21, C22, C23, C24 reproduce as
stated. C06 (one bound), C11, C12, C16 (extent), C17 and C03 (Nizhny
Novgorod) do not; see B1 and B2. Every `[Cnn]` tag in the text has a row in
`CLAIMS.md` and every row is used.

## Items

### [B]1. Model and satellite comparison numbers in the text and the registry are from an older run
- Where: paper, "Where the stations go quiet", [C11], [C12]; `CLAIMS.md` C11, C12; also [C06].
- Observed: the text and C11 say 1149 city years, model white in 176 of 313 station-green years, green in 6 of 836 station-white years, agreement 0.842. `results/model-vs-stations.csv` (row `era5_land,ALL`) says 1143 city years, 151 of 287, 6 of 856, agreement 0.863. The text and C12 say IMS on 328 city years, 38 of 113 and 11 of 215, agreement 0.851; the file (row `ims,ALL`) says 326, 33 of 108, 11 of 218, agreement 0.865. Separately, the Tallinn row of the normals table prints "-42 to +5"; the Newcombe lower bound is -0.4149, i.e. -41 points (the -42 comes from rounding the already rounded -0.415).
- Evidence: critic's recount from `results/merged.csv` and `data/snow-dates.csv` gives 1143 / 151 of 287 / 6 of 856 and 326 / 33 of 108 / 11 of 218, as in the results file. The differences are exactly the zero-winter rule: 1149 - 1143 = 6 Rostov-on-Don years made unknown; 313 - 287 = 6 Rostov + 20 Nizhny Novgorod years moved from green; 836 + 20 = 856. For IMS: 2 Rostov years (2006, 2007) removed and 3 Nizhny Novgorod years (2001-2003) moved from green to white. The text therefore reports the run without the rule while every other number uses the rule.
- Why it matters: numbers in the text and the registry disagree with the script output that is cited as their evidence; by the topic's own rule this is a blocker. The direction of the conclusion (the model puts too much snow on the ground, IMS is closer) does not change.
- Action: update C11, C12 and C06 in `CLAIMS.md` first, then the text (1143; 151 of 287; 6 of 856; IMS 326, 33 of 108, 11 of 218; Tallinn -41 to +5). Add a check (for example a short script) that compares every number in `CLAIMS.md` with the cited output file so stale numbers fail loudly.
- Author: Fixed. The text and `CLAIMS.md` were rewritten after the reruns, and every number is now read back from the results by a new script, `src/text_numbers.py` → `results/text-numbers.csv`; claims point to it. After the B2 fix the values are: ERA5-Land 1142 city years, white in 150 of 285 station-green, green in 7 of 857 station-white; IMS 325, 32 of 107, 11 of 218 (C11, C12). Newcombe bounds are now stored with 4 decimals, so Tallinn reads -41 to +5 (C06).

### [B]2. The ECA&D defect in Nizhny Novgorod is wider than the zero-winter rule catches; two false green years stay in the series
- Where: paper lead and "Where the stations say nothing changed" ("Nizhny Novgorod missed 2 of 75 (1978 and 1995)") [C03]; "A bug in a public archive" ("20 winters", "the original archive gives 29 of 30") [C16][C17]; decade table (Nizhny Novgorod 1970s 9/10, 1990s 9/10); normals (Nizhny Novgorod 29/30 and 29/30); `results/green-runs.csv`. Same pattern, Rostov-on-Don 2008.
- Observed: the only two green years of Nizhny Novgorod in `results/merged.csv`, 1978 and 1995, both come from ECA&D (SOUID 17022) with 0 cm. On the same dates RIHMI 27459 has 27 cm (1978) and 31 cm (1995), HSDSD has 27 and 31 cm, GHCN has 31.0 cm (1995). Raw RIHMI lines: `27459;1978;12;31;  27;10;0;0;0` and `27459;1995;12;31;  31;10;0;0;0`. The ECA&D file has 0 cm with flag 0 on every day 28 Dec 1978 - 3 Jan 1979. These are the same defect as the 20 caught winters, but the rule misses them: in winter 1978/79 ECA&D has 15 days >= 1 cm of 151 (RIHMI: 136), and in 1995/96 ECA&D has only 61 valid days (all 0; RIHMI: 139 snow days of 152), below the 100-day minimum. The defect also covers 1976/77 (ECA&D 61 snow days vs 151) and 2000/01 (90 valid days, all 0). Rostov-on-Don 2008: ECA&D winter 2008/09 has 61 valid days, all 0 (directly after the two all-zero winters 2006/07 and 2007/08 the rule caught); 31 Dec 2008 is 0 cm, while IMS shows snow and ERA5-Land 13 cm. It stays green in the merged series.
- Evidence: `data/national-winters.csv` (Nizhny Novgorod rows 1976-2003; Rostov-on-Don 2006-2008); `results/disagreements.csv` already lists 1978 and 1995 as ECA&D-vs-RIHMI and ECA&D-vs-HSDSD disagreements of 27-31 cm; RIHMI alone gives Nizhny Novgorod 30/30 in 1961-1990 and 30/30 in 1991-2020, and no green 31 December at all in 1950-2025. Critic's variant rule ("a RIHMI-origin ECA&D zero is not used when RIHMI or HSDSD for the same station has >= 1 cm that day") changes only Nizhny Novgorod 1978 and 1995 among the cities used in the normals: Nizhny Novgorod becomes 75 of 75 known years white, 1970s 10/10, 1990s 10/10, normals 30/30 and 30/30.
- Why it matters: three statements in the text are false as written: Nizhny Novgorod did not miss 2 of 75; the original archive gives 30 of 30, not 29 of 30, in 1961-1990; the defect is not limited to 20 winters 1977-2003. The paper's own claim to have searched "every national series for the same pattern" rests on a definition (>= 100 valid days and zero snow days) that the evidence already in `results/disagreements.csv` shows to be too narrow. The bias is one-directional (only false greens), the same direction the zero-winter rule was introduced to remove. The headline counts (6 down, 3 unchanged) do not change, but the eastern group then has three always-white cities, not two.
- Action: replace or extend the zero-winter rule with a same-station rule that uses the evidence the cross-check already produces: where a RIHMI-origin ECA&D value disagrees on white/green with RIHMI or HSDSD for the same station, use the original archive (RIHMI, then HSDSD); where no second source exists, apply the zero-winter test also to partial winters (for example a share of snowy days rather than a 100-day minimum) so that Rostov-on-Don 2008 becomes unknown like 2006 and 2007 (Rostov 2000s then (2/6)). State the rule as post hoc in the same dated section. Rerun, and correct C03, C16, C17, the decade table, the normals and the lead (Nizhny Novgorod joins Kazan and Yekaterinburg).
- Author: Fixed, post hoc, in `CRITERIA.md` "after the science review". (1) The original archive comes before its copy: for a city-year whose ECA&D value is a RIHMI copy (SOUID 17xxx in a former USSR city), the merge tries RIHMI, then HSDSD, then ECA&D (`order()` in `src/merge.py`). Nizhny Novgorod is now 75 of 75 white, normals 30/30 and 30/30. (2) The zero-winter test uses at least 60 valid days instead of 100; Rostov-on-Don 2008 is now unknown (7 Rostov winters in all). The text gives the defect with 1978 and 1995 (C16) and the run without both corrections (C17, C18).

### [M]1. "6 of 9 down, 3 unchanged, none up" leans on the post hoc rule, on ceiling cities, and on one-year differences
- Where: paper, "Where it changed and by how much" [C05]; "A bug in a public archive" [C18].
- Observed: (a) Without the zero-winter rule, Nizhny Novgorod goes from 16/30 to 22/30, +20 points (Newcombe -4 to +41): the one city that would "go up". The rule (introduced after `results/normals.csv` had been seen, as `CRITERIA.md` states) is what makes "in none did it go up" true. The text discloses the rule in a later section but not next to the 6/0 statement. (b) The 3 "unchanged" cities (Kazan 29/29 and 30/30, Nizhny Novgorod, Yekaterinburg 30/30 and 30/30) are at 100%; with a 1 cm threshold they cannot show a rise and would need a large change to show a fall. (c) Of the 6 "drops", Moscow is one year (2017), Brest and Voronezh two years each. (d) "None of these drops is large enough to rule out chance once 9 cities are tested at once" suggests the correction is what removes significance; the uncorrected Fisher p are already 0.18 (Saint Petersburg), 0.19 (Tallinn), 0.30 (Warsaw).
- Evidence: `results/normals.csv` rows `stations_without_zero_winter_rule`; critic's recomputation matches all rows. A reader who applies a sign test to "6 down, 0 up" gets two-sided p = 0.031, but the 9 cities are not independent (Warsaw, Brest, Tallinn and Saint Petersburg share the same winters), so that reading is not valid either.
- Why it matters: per the American Statistical Association statement on p-values, the effect and its interval are the result; a count of signs over correlated cities, partly fixed by a post hoc rule, invites a stronger reading than the data carry.
- Action: give the drops in years ("1 to 6 more green New Year's Eves out of 30") with their intervals; say that three cities sit at 100% and cannot show a change at this threshold; put one sentence next to the count that it holds after the post hoc correction for Nizhny Novgorod (see also B2); drop "once 9 cities are tested at once" or say that no single city is significant even before correction.
- Author: Fixed. The text now says that the 3 unchanged cities were white every year in both periods and could not show a change at 1 cm; gives the drops in years (5 or 6 of 30; Moscow 1 year, Brest and Voronezh 2); says that no city is significant even before correction; and states next to the post hoc rules that without them Nizhny Novgorod would be the one city that got whiter (16 to 22 of 30). A 2 cm sensitivity was added (`stations_2cm`): same directions (C25).

### [M]2. "The line between them runs roughly from west to east" is not what the table shows
- Where: paper lead, last paragraph of the lead ("the line between them runs roughly from west to east"); "What this does not show", last paragraph ("The east of the region still gets ... The west, from Vienna through Warsaw and Brest to Tallinn").
- Observed: Rostov-on-Don (39.7 E, as far east as Voronezh) is the greenest series in the table: 17 white of 44 known (39%), below Warsaw (33 of 75, 44%) and Brest (39 of 75, 52%). Almaty, the south-easternmost city, is 48 of 51. Saint Petersburg and Tallinn (north) dropped most. The split in the data follows winter climate (a south-west to north-east gradient of continentality and January temperature), not longitude. The sentence also mixes level (how often it is white) with change (whether the childhood memory "holds up"): the western cities were close to a coin toss in the 1950s-1980s too (Warsaw 1950s 3/9, Vienna 1950s 1/10), so the memory never held there.
- Evidence: `results/table-decades-stations.md`; totals recomputed by the critic from `results/merged.csv`.
- Why it matters: it is the framing sentence of the piece and the one most likely to be quoted.
- Action: rephrase to what the table shows, for example "cities with cold continental winters (Kazan, Yekaterinburg, Nizhny Novgorod, Moscow, Astana) are white almost every year; cities near the Baltic and in the south-west (and Rostov-on-Don) have always been close to a coin toss", and keep level and change apart.
- Author: Fixed. "West to east" is gone. The section on the greener cities now gives the share over all known years (Vienna 32%, Rostov on Don 40%, Warsaw 44%, Brest 52%, C29), says these cities were close to even in the 1950s too, and that the split follows winter cold more than longitude, with Rostov on Don as the example. Level and change are in separate paragraphs.

### [M]3. "In the last few winters the coin has mostly come up green" is untagged, post hoc, and false for one of the cities named
- Where: paper, last paragraph of "What this does not show" (no tag).
- Observed: the sentence names Vienna, Warsaw, Brest and Tallinn. In 2020-2025: Warsaw 1/6 and Brest 1/6 white, but Tallinn 4/6 white (mostly white), and Vienna 0/2 known (marked too few in the paper's own table). The window "last few winters" is chosen after seeing the run in Warsaw and Brest. Against each city's 1961-1990 share, 1 of 6 has probability 0.059 (Warsaw, Brest), 2 of 6 0.070 (Riga) and 0.053 (Vilnius), 4 of 6 0.58 (Tallinn); these cities share their winters.
- Evidence: `results/table-decades-stations.md`; critic's binomial tails from `results/merged.csv`.
- Why it matters: this is the closing conclusion; it is not in `CLAIMS.md`, extends beyond the evidence, and contradicts the table for Tallinn.
- Action: add a claim row and restrict it to the cities where it holds ("in Warsaw and Brest, 5 of the last 6 were green"), say that 6 years cannot separate a trend from chance, or drop it.
- Author: Fixed. The coin sentence is removed. The ending is restricted to Warsaw and Brest (5 of the last 6 green, C08) and says that 6 years cannot tell what comes next.

### [M]4. The lead presents a run of 7 that a coin toss produces often
- Where: paper, first paragraph [C08]; "Where it changed" (Tallinn run) [C09].
- Observed: the claim (longest run since 1950) is true. But with Warsaw's long-run green share (0.56 over 75 years), a run of at least 7 green years somewhere in 75 years has probability 0.43; for Brest (0.48) 0.20; even with the lower 1961-1990 green share of both cities (0.43), 0.11. Vienna had the same run of 7 in 1986-1992. Warsaw 2017 (the year before the run) is white with exactly 1 cm and Brest 2017 with 2 cm. For Tallinn's run 2015-2020 (C09), IMS shows snow in 3 of the 6 years (2018, 2019, 2020) and GHCN has 1 cm in 2018.
- Evidence: exact dynamic-programming probability of a longest run, computed by the critic; `results/green-runs.csv`; `results/merged.csv`; `results/year-city.csv` (Tallinn 2015-2020, column `ims_white`).
- Why it matters: the opening implies something unusual; the data say it is ordinary for a coin with these odds. the method asks for a repeat so that a striking result is not chance; the Brest repeat (RIHMI, Belarusian station) confirms the observation, not that it is unusual.
- Action: keep the fact, add one sentence of context (a run this long turns up in a 75-year coin-toss record roughly one time in 2 to 10, and Vienna had one in 1986-1992), and mention the IMS disagreement for Tallinn or drop the Tallinn run.
- Author: Fixed. `results/green-runs.csv` now gives the exact chance of a run at least this long in the city's known years with its overall green share (Warsaw 0.43, Brest 0.20), and the text says so, with Vienna's run in 1986-1992 (C28). The Tallinn run is dropped from the text (C09 withdrawn).

### [M]5. Site and method changes in the recent years of Riga and Vilnius are not disclosed; limitations omit them
- Where: paper, decade table (Riga 2020-25 2/6, Vilnius 2010s (0/4) and 2020-25 2/6); "What this does not show". `CRITERIA.md` ("Site changes disclosed ... the change of site is reported for these cities") and the author's answer to material item M5.
- Observed: (a) Riga: every value 2019-2025 comes from RIGA LU (SOUID 119179, a central urban site about 4 km from the old one); 2009-2018 have no value; the paper does not mention the change, so Riga's recent 2/6 is read as the same station. (b) Vilnius: all values 2016-2025 come from LHMT Vilniaus AMS, one hourly reading at 06:00 UTC from an automatic station; 1994-2015 have no value. On 31 Dec 2018 the hourly series is 2 cm from 00 to 05 UTC, 0 at 06 and 07 UTC, 4 cm from 08 to 14 UTC: the year is green only because of one reading at the chosen hour; IMS shows snow, ERA5-Land 12 cm, GHCN 2.0 cm. On 31 Dec 2022 LHMT is 0 all day while GHCN (same WMO index) has 2.0 cm and IMS snow. (c) The limitations paragraph names the point nature of a station and small samples but not site moves (Riga LU, Brest to Terespol), changes of method (manual stakes, the Soviet three-stake mean, to automatic sensors), time of observation, or urban growth around the stations (Okecie airport, Moscow VDNKh, a central Riga site).
- Evidence: `data/snow-dates.csv` (Riga `ecad` station column; Vilnius `lhmt`, `ghcn`, `ims`, `era5_land`); raw `data/raw/lhmt/vilniaus-ams-2018-12-31.json`; `results/crosscheck.csv` row `Vilnius,lhmt,ghcn` (1 of 3 agree, flagged).
- Why it matters: the recent green years of two of the cities that carry the "west" story come from a new site or a new instrument, and in Vilnius at least one of them (2018) is an artefact of picking one hour. Changes of this kind shift shares in one direction for a whole period.
- Action: disclose Riga LU and the LHMT method in the text next to the table; for LHMT use a rule that is robust to a single dropout (for example the median of 05-07 UTC, or the 06 UTC value only if neighbouring hours agree; state it as post hoc) or mark Vilnius 2016-2025 as a different instrument; extend the limitations paragraph to site, method, observation time and urbanisation, and say which direction each could push.
- Author: Fixed in the text, partly declined as a rule. The table note discloses Brest from Terespol (29 years; agreement with RIHMI Brest in all 24 overlapping years, C24), Riga LU from 2019, and Vilnius LHMT as an automatic sensor read at 06 UTC with the 2018 dropout (C30). The LHMT reading rule stays as registered: changing it now, after seeing which way 2018 and 2022 fall, would be a third post hoc rule chosen with the answer in view; the text says 2018 may be green by accident. The limitations paragraph now names site moves, the switch from stakes to sensors, observation hours and urban growth, and says their effect is not measured.

### [M]6. Pre-registered cross-check flags are not reported, and every independent disagreement in recent years goes the same way
- Where: `CRITERIA.md` ("If two station sources disagree on white / not white in more than 10% of shared years for a city, that city is reported with this flag and the disagreement is described"); paper has no such report.
- Observed: `results/crosscheck.csv` flags four independent pairs: Nizhny Novgorod `ecad`/`ghcn` (1 of 6 agree, the defect of B2), Saint Petersburg `ecad_gts`/`rihmi` (1994, 0 of 1), Vilnius `lhmt`/`ghcn` (1 of 3), Voronezh `rihmi`/`ghcn` (16 of 18). Outside the Nizhny Novgorod defect, every independent white/green disagreement in `results/disagreements.csv` is national 0 cm against GTS 1-2 cm: Saint Petersburg 1994, Tallinn 2018, Vilnius 2018 and 2022, Voronezh 2015 and 2024. None goes the other way. The national value wins in the merge, so each of these years is green.
- Evidence: `results/crosscheck.csv`, `results/disagreements.csv`.
- Why it matters: a pre-registered reporting rule is not followed. The disagreements sit at the 1 cm threshold (patchy or very thin cover), where national practice and synop coding may differ, and they all fall in recent years, so the threshold choice and the national-first priority both nudge recent years green.
- Action: report the flagged cities and the list of disagreements (a short note or a footnote table is enough for a pop text), and add a threshold sensitivity for the decade table and the normals (for example >= 2 cm, where these years and Warsaw/Brest 2017 move), stating whether any direction changes.
- Author: Fixed. The text reports the independent disagreements since 1990 (6 years, all national 0 cm against GTS 1-2 cm, all counted green, C27) next to the Nizhny Novgorod defect; the full list stays in `results/crosscheck.csv` and `results/disagreements.csv`. The threshold sensitivity at 2 cm is added; no direction changes (C25).

### [M]7. ERA5-Land "can still show direction" and "upper bound" are stated, not shown
- Where: paper, "Where the stations go quiet" ("The model can still show direction, if not level"; "Read those as an upper bound") [C10][C13]; "For the 4 Belarusian regional centres ... we found no open station series of daily snow depth at all" [C13].
- Observed: (a) No evidence in `results/` tests whether the model's change between normals follows the stations'. On the 9 cities with both, the signs agree or the model shows 0 where the stations show a small fall (Brest -0.067, Moscow -0.033); but ERA5-Land is at 100% in both periods for 6 cities (Almaty, Astana, Kazan, Moscow, Nizhny Novgorod, Yekaterinburg), so 6 of its "9 stayed the same" are at the ceiling the overestimate creates. (b) "Upper bound": on the overlap the model is white in 151 of 287 station-green years and green in 6 of 856 station-white years, so it is an upper bound in most years, not always, and the overlap years are mostly before 2008 and from other cities; no station data exist for the 4 centres to check. (c) GHCN-Daily files with SNWD exist for Grodno, Gomel, Mogilev and Vitebsk (`data/stations.csv`; `results/ghcn-validation.csv` rows "failed (country)"); the paper itself says GHCN files run into recent years. "No open station series ... at all" contradicts that.
- Evidence: `results/normals.csv`, `results/era5land-normals.csv`, `results/model-vs-stations.csv`.
- Why it matters: these are inferences presented as facts, and they carry the only numbers for 4 of the 21 chosen cities.
- Action: either add the 9-city comparison of station and model changes (a small table) and the ceiling caveat, or label "direction" as an assumption; write "likely an upper bound (the model shows snow in about half of the station-green years elsewhere)"; change (c) to "no national series; the GHCN files cannot be validated, so they are not used".
- Author: Fixed. "Can still show direction" is removed. The text says the model has 6 of its 9 unchanged cities at 100% in both periods (C10) and calls the Belarusian numbers "likely too high", with the reason (C13, C11). The 4 Belarusian centres are described as having no national series; the GHCN files are covered by the paragraph on GHCN validation.

### [m]1. The two checks test parsing and station choice, not the method against an independent answer
- Where: paper, "What we counted" ("so our method could be checked against a known answer") and "2 checks before anything else" [C14][C15].
- Observed: ECA&D Vienna to 2010 is GeoSphere's own series (`CRITERIA.md`, "Vienna check, reworded"); S02 does not name its station and the match is with RIHMI VDNKh, likely the same archive. S01 and S02 say what `SOURCES.md` records (S01: 3, 6, 3, then 2 per decade to the 2010s, none so far in the 2020s; "at least 1 cm ... at 7 a.m."; S02: "В начале XXI века ... нулевой снежный покров 1 января — в 2018 году"; 2, 3 and 3 cm). The Vienna check passes with difference 0 in all 6 checkable decades; the Moscow 4 numbers match in RIHMI (and GHCN, ECA&D where present).
- Action: say "checks that we read the same series the way the national services do", as `CRITERIA.md` already words it. Note that S02's 2018 statement is limited to "the beginning of the 21st century".
- Author: Fixed. The text says both checks test the reading of the data, not the stations.

### [m]2. Brest agreement: 70 years, but only 24 are an independent comparison
- Where: paper, "Where it changed" [C24].
- Observed: of the 70 years where ECA&D and RIHMI Brest both have a value, 24 (1990-2025) come from Terespol in ECA&D; the other 46 are the same RIHMI record twice (`results/crosscheck.csv` marks the pair "mixed").
- Action: "the Belarusian station agrees in all 24 years where the ECA&D value comes from Terespol".
- Author: Fixed. 24 of 24 Terespol years (C24).

### [m]3. Moscow 1951 is counted green but narrated as a near miss; "90 years" vs 74
- Where: paper, "Where the stations say nothing changed" [C04][C19].
- Observed: raw RIHMI 27612 has H = 9999 and Q1 = 9 (not observed) for all of December 1951 at least from the 10th; S = 1 (more than half covered) on 25-28 December and 1-5 January, S = 0 on 29-31 December. ECA&D turns S = 0 on those three days into 0 cm and is missing on the others. Counting it green is defensible under GeoSphere's own "more than 50%" definition, but the text then calls it "the only other near miss", while the decade table counts it as green. S03 (Tereshonok, Central UGMS) speaks of 90 years; the station record covers 74 known years from 1950. The wording "the depth was not measured" is accurate (9999 is "rejected or not observed").
- Action: one sentence that the table counts 1951 as green because less than half the ground was covered, and "in the 74 years we have".
- Author: Fixed. The text says the table counts 1951 as green, why, and "in the 74 years with a value"; the "near miss" wording is gone.

### [m]4. Untagged numbers and facts
- Where: title ("22 cities and 76 winters"); "21 cities in 8 countries" (README only); "The raw data come from 8 providers"; "GHCN Daily ... mostly built from synoptic reports"; "GTS reports carry a snow depth only when there is snow and many reports leave it out even then" (the second half is C02; the first half has no tag); the closing paragraph (M3).
- Action: tag or rephrase by the tagging rule.
- Author: Fixed. Title numbers have a registry row (C32); "8 providers" is replaced by a pointer to `data/README.md`; the GTS sentence is part of the GHCN paragraph whose numbers are C01 and C02; the closing sentence is C08.

### [m]5. Pre-registered secondary results are not reported
- Where: `CRITERIA.md` ("Secondary: median depth on 31 December per decade"; GHCN thresholds 10 and 30 "reported for all three").
- Observed: `results/decades.csv` holds median depths; the text does not use them. They support the eastern finding: Kazan median depth by decade 31.5, 16, 21, 23, 20, 25.5, 31, 25.5 cm; Yekaterinburg 27.5 ... 23 cm; no fall. The GHCN thresholds give identical shares because GHCN contributes nothing to the merge; that is worth one sentence.
- Action: one sentence each (every result is reported).
- Author: Partly fixed. The Kazan median depth is in the text (C26); the GHCN thresholds are covered by one sentence (no GHCN value enters the merged series, so the tables are identical, C31). Yekaterinburg medians stay in `results/decades.csv`.

### [m]6. Small wording points on tests and selection
- Where: "In the 14 stations with enough white years to tell" [C02]; ERA5-Land "with no change large enough to rule out chance" [C10].
- Observed: the 14 are the stations with at least one national-white year in the validation sample; "enough" is undefined. For ERA5-Land Tallinn the unadjusted Newcombe interval is -41 to -5 points (Fisher p 0.026, Holm 0.57); the statement is right after Holm but should say so.
- Action: "14 stations with at least one white year"; "none survives the Holm correction over 22 cities".
- Author: Fixed. "At least 1 white year to compare"; ERA5-Land: "none of these changes survives the correction for testing 22 cities".

### [m]7. Reproducibility section in README
- Where: README "Reproducibility" (a table of results and the exact command for each number, environment, run time and hardware, what each interval shows).
- Observed: the pipeline reproduces byte for byte from `data/raw/` (checked). Missing: a table mapping each number of the text to its output file and column (the `[out: ...]` tags partly do this, but they are stripped at publication), run time and hardware (about 20 s on a laptop here), the fact that ECA&D and Open-Meteo are not versioned and a re-download may change values (manifest sha256 shows whether it did), and one line on what the intervals show (Wilson and Newcombe for sampling variation between years, no account of measurement error or serial correlation).
- Action: add these lines.
- Author: Fixed. README "Reproducibility" now has `src/text_numbers.py`, run time and hardware, byte-identical reruns, the note that ECA&D, GHCN, RIHMI and Open-Meteo are not versioned (manifest sha256 shows a change), and what the intervals do and do not cover.

### [m]8. Novelty and the "bug" heading
- Where: paper, "A bug in a public archive"; README "Prior work".
- Observed: the paper makes no "first" claim; README's prior-work statements rest on `SEARCH-LOG.md` and are fair for a pop topic. Whether ECA&D already lists the Nizhny Novgorod problem was not checked.
- Action: check ECA&D's known-issues/news pages and report the defect to ECA&D (with the dates from B2); say in the text that it was reported, or that ECA&D already knows.
- Author: Open. Whether ECA&D lists the problem was not checked yet; reporting it to ECA&D is a message to an outside organisation and waits for the owner's decision. The text makes no claim either way.

## Blockers
- B1: C11, C12 (and C06's lower bound) in the text and `CLAIMS.md` do not match `results/model-vs-stations.csv` and `results/normals.csv`.
- B2: two false green years (Nizhny Novgorod 1978, 1995) from the ECA&D defect remain in the merged series, plus Rostov-on-Don 2008; C03, C16, C17, the decade table and the normals are wrong for Nizhny Novgorod as a result.

## Round 2 (2026-12-13)

Checked against the version after round 1. A fresh copy of the repository
was rerun with `src/series.py`, `src/merge.py`,
`src/analyze.py` and `src/text_numbers.py`: every file in `results/` and the
three derived `data/*.csv` files are byte-identical to the committed ones.
The critic's own rebuild from the raw files, with the rules of `CRITERIA.md`
"after the science review" (RIHMI, then HSDSD, before a RIHMI-copy ECA&D
value; zero-winter test from 60 valid days with IMS confirmation), matches
`results/merged.csv` in every city-year. The same rebuild without both
corrections matches `results/merged-without-zero-winter-rule.csv`. The
critic's own Newcombe and exact Fisher reproduce `results/normals.csv`. Every
number in the new text matches `results/text-numbers.csv` or its cited output.
The decade table in the text matches `results/table-decades-stations.md` row
by row. The only exception is the C18 statement (B3 below).

- **B1: closed.** The critic recounted ERA5-Land against the rebuilt station
  series: 1142 city years, white in 150 of 285 station-green years and green
  in 7 of 857 station-white years, agreement 0.863. IMS gives 325 years, 32
  of 107 and 11 of 218, agreement 0.868. The Tallinn bounds are -41.49 and
  +4.56, printed -41 to +5. These values agree with the text, with C06, C11
  and C12, and with `results/text-numbers.csv`. `src/text_numbers.py` reads
  the numbers back from `results/`, as asked.
- **B2: closed.** Nizhny Novgorod 1978 and 1995 now come from RIHMI (27 and
  31 cm). The city is 75 of 75 known years white, with no green year, and
  its normals are 30/30 and 30/30. Rostov-on-Don 2008 (61 valid days, all
  0 cm) is now unknown, and its 2000s cell is (2/6). C03, C16, C17, the
  table, the normals and the lead agree with the rebuild.

### [B]3. New: C18 ("the 2 post hoc corrections change only Nizhny Novgorod and Rostov on Don") is false after the B2 fix
- Where: paper, "A bug in a public archive" ("Without both rules, only Nizhny Novgorod and Rostov on Don change"); `CLAIMS.md` C18.
- Observed: the new `order()` puts HSDSD before a RIHMI-copy ECA&D value, also in cities that RIHMI does not cover. This changes 3 more city-years, all at the 0/1 cm edge. Kaliningrad 1977 was ECA&D 1 cm and is now HSDSD 0 cm, so it turns green and the 1970s cell drops from 7/10 to 6/10. Kyiv 1988 was ECA&D 1 cm and is now HSDSD 0 cm, so it turns green and the 1980s cell drops from 6/8 to 5/8. Vilnius 1983 was ECA&D 0 cm and is now HSDSD 1 cm, so it turns white and the 1980s cell rises from 4/9 to 5/9. The table in the text already shows the new cells (6/10, 5/8, 5/9). Only the sentence and C18 are wrong. The normals are not affected, because none of the 3 cities meets the 24/30 bar. The direction is mixed (2 to green, 1 to white).
- Evidence: `results/decades.csv`, `stations` against `stations_without_zero_winter_rule` at threshold 1. These two series differ in 9 cells: 4 for Nizhny Novgorod, 2 for Rostov-on-Don, and 1 each for Kaliningrad 1970s, Kyiv 1980s and Vilnius 1980s. The critic's rebuild lists exactly these 32 changed city-years: 22 in Nizhny Novgorod, 7 in Rostov-on-Don, and Kaliningrad 1977, Kyiv 1988, Vilnius 1983.
- Why it matters: a claim in the text contradicts the output it cites. This error was introduced by the fix.
- Action: correct C18 and the sentence. For example: "Without both rules, Nizhny Novgorod and Rostov on Don change, and three single years in Kaliningrad, Kyiv and Vilnius where the copy and the original differ by 1 cm."
- Author: Fixed. C18 now lists all changed city-years (Nizhny Novgorod 22, Rostov-on-Don 7, Kaliningrad 1977, Kyiv 1988, Vilnius 1983) and says the normals change only for Nizhny Novgorod. The text names the 3 single years and their 1 cm difference.

### [m]9. New: the 2 cm sensitivity sentence leaves out that two intervals no longer reach zero
- Where: paper, "The west and the south" ("With a 2 cm threshold every direction stays the same. Warsaw's drop grows to 15 of 30 against 7 of 30") [C25].
- Observed: the sentence follows "every interval reaches zero", which holds at 1 cm. At 2 cm it does not hold for 2 cities. Warsaw falls from 15 to 7 of 30, -27 points (-47 to -2). Saint Petersburg falls from 27 to 20 of 30, -23 points (-42 to -2). Both Newcombe intervals exclude zero. The raw Fisher p are 0.060 and 0.058, and Holm p is 0.52 for both. C25 records the Warsaw figures. The text does not mention Saint Petersburg or the change in the intervals.
- Evidence: `results/normals.csv`, rows `stations_2cm`. The critic's recomputation gives the same values.
- Why it matters: this is selective reporting of a sensitivity run, against the rule that every result is reported. A reader will carry "every interval reaches zero" over to the 2 cm run. The conclusion still stands: no change survives the Holm correction, and the score interval and the exact test disagree near the edge.
- Action: one sentence. For example: "At 2 cm the drops in Warsaw (-27 points, -47 to -2) and Saint Petersburg (-23, -42 to -2) no longer include zero in their intervals, but neither survives the correction for 9 cities." Add the Saint Petersburg figures to C25.

### Blockers after round 2
- B3 (new, introduced by the B2 fix): C18 and the sentence "Without both rules, only Nizhny Novgorod and Rostov on Don change".
- Author: Fixed. The text now says that at 2 cm Warsaw (15 to 7 of 30) and Saint Petersburg (27 to 20) have intervals that no longer reach zero and that neither change survives the correction for 9 cities; both are in C25 and in `results/text-numbers.csv`.


## Round 3 (2026-12-13)

Checked against the version after round 2. A fresh copy of the repository
was rerun with `src/series.py`, `src/merge.py`,
`src/analyze.py` and `src/text_numbers.py`. Every file in `results/` and the
three derived `data/*.csv` files are byte-identical to the committed ones.
Since round 2 the only change in `results/` is one added line in
`text-numbers.csv` (Saint Petersburg at 2 cm).

- **B3: closed.** C18 and the text now name all the city-years that change.
  The critic's rebuild from the raw files (round 2) lists exactly 32: 22 in
  Nizhny Novgorod (1977-1995 and 2001-2003), 7 in Rostov-on-Don (1992-1995,
  2006-2008), and Kaliningrad 1977, Kyiv 1988 and Vilnius 1983, each a
  difference of 0 against 1 cm. Only Nizhny Novgorod is among the 9 cities
  in the normals.
- **m9: closed.** The text now gives Warsaw (15 to 7 of 30) and Saint
  Petersburg (27 to 20 of 30) at 2 cm. It says their intervals no longer
  reach zero and that neither survives the correction for 9 cities. This
  matches `results/normals.csv` (`stations_2cm`: Newcombe -47 to -2 and -42
  to -2, Holm p 0.52 for both), C25, and `results/text-numbers.csv`.
- **Style edits: no number disagrees with `results/`.** The lead's new
  counts (Warsaw 6 green of 9 known in the 1950s, Brest 4 of 9) match
  `results/table-decades-stations.md` (3/9 and 5/9 white). Every number in
  the reworded sentences is unchanged and was verified in round 2: Vienna 6
  decades, the 14 stations at 6% to 68%, 20 winters 1977-2003 with 114-151
  days, the 7 Rostov winters, and the 6 disagreement years.

### [m]10. New: the style edits removed two caveats that an accepted fix relied on
- Where: paper, "What this does not show", last two paragraphs.
- Observed: the edit removed "With 10 years to a decade, one green decade is not a trend" and the closing "Whether the next 6 bring more white ones is something these data cannot say". The author's reply to M3 cited that closing sentence as part of the fix. The section now ends on the bare "In Warsaw and Brest, 5 of the last 6 New Year's Eves were green", and nothing follows it about how little 6 years can show.
- Evidence: the article before and after the style edits.
- Why it matters: the last sentence is the one readers remember. Standing alone, it invites the trend reading that M3 warned against. The 1 cm normals give no clear change, and a run of this kind has a 20% to 43% chance under a coin toss (C28). No number is wrong.
- Action: restore one short caveat after the last sentence, for example "Six years are too few to say whether this is a trend" (no new number, so no new claim row is needed).
- Author: Fixed. The last paragraph now adds that 6 years are too few to tell a trend from a run like Vienna's in 1986-1992 (C28).

### Blockers after round 3
- None.
