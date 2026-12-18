# Science review 4: the morning of 1 January (round 1, with the author's answers)

Scope: the addition of 16-17 December 2026. `CRITERIA.md` sections dated
2026-12-16 and 2026-12-17; `CLAIMS.md` C54-C69; `paper/new-year-snow.md`,
"The morning of 1 January" with its subsections and the 1 January bullet of
"Conclusions"; `FINDINGS.md`, "The morning of 1 January"; `README.md`, the
1 January paragraph, the `NYS_DAY=0101` block and the log lines of 16-17
December; `src/day.py`, `jan1_compare.py`, `belhydromet.py`,
`new_year_night.py`, `text_numbers_jan1.py`, `rihmi_letter.py` and the
`NYS_DAY=0101` paths of `series.py`, `merge.py`, `analyze.py`,
`indirect_check.py`, `people_check.py`, `isd_check.py`; `results/jan1/`.
The 31 December part (reviews 02 and 03) is not reviewed again.

## What was rerun

- The 1 January chain exactly as in the README block, from the raw files
  (`NYS_DAY=0101`: series, merge, analyze, ogimet_snow, ogimet_calibrate,
  belarus_synop, synop_cities, indirect_check, people_check, isd_check;
  then jan1_compare, `NYS_DAY=0101` rihmi_letter, belhydromet,
  new_year_night, text_numbers_jan1). About 30 s. `git status` afterwards:
  no tracked file changed, so `results/jan1/` and `data/jan1/` rebuild
  byte for byte.
- The 31 December chain after it (series, merge, analyze, check_rostov,
  ogimet_snow, ogimet_calibrate, belarus_synop, synop_cities, rihmi_letter,
  people_check, isd_check, indirect_check, flickr_check, text_numbers):
  no tracked file changed. The date switch leaves the 31 December outputs
  as they are in git. (hsaf_check and figures were not rerun.)
- Own code, not the authors': sums of `dec31-vs-jan1.csv`; the green-run
  probabilities by a Monte Carlo of 200,000 runs per city (Kaliningrad
  0.0041, Brest 0.0070, Warsaw 0.096: the exact values hold); a
  comparison of the two RIHMI letters row by row; HSDSD against ECA&D
  at day lags -1, 0, +1 for 16 stations (lag 0 agrees in 0.79-1.00, lags
  ±1 in 0.34-0.64, so there is no date shift between them); the thaw rule
  applied to every city year with both mornings known; the ISD hourly
  rows of the night for Tallinn 2017 and 2024, Warsaw 2017 and Brest 2017;
  the raw text of S10 and S11.

## Claims matrix

Recomputed and matching the text: C54, C55, C56, C57, C60, C62, C63, C64,
C65, C66, C67, C68, C69. C58 matches in its numbers (the framing is M4).
C59 does not match (B1). C61 matches in `CLAIMS.md` but not in the paper
(B2). Two sentences of the text have no support in their rows (B3, B4).

## Blockers

### [B]1. Minsk "more than 15 cm": wrong year for the last case and for the largest since
- Where: paper, "Belhydromet's list for Minsk", "the last on 1 January
  2012"; FINDINGS, "the last on 1 January 2012, as Belhydromet says";
  `CLAIMS.md` C59, "the last on 1 January 2012 (night 2011) ... (largest
  12 cm, 1 January 2020)".
- Observed: in `src/belhydromet.py` the keys of `parta` are years of
  1 January (`int(r["year"]) + 1`, and the same for SYNOP). So the years
  in `results/jan1/belhydromet-quotes.csv` are years of 1 January, and
  `text-numbers.csv` copies them: "13 of 65; ... 2002 2011" and
  "2012:3 ... 2019:12 ...".
- Evidence: `results/jan1/belhydromet-minsk.csv`: 1 January 2011, SYNOP
  group 47033 (33 cm); 1 January 2012, group 47003 (3 cm); 1 January
  2019, group 43012 (12 cm); 1 January 2020, 43004 (4 cm). The last case above
  15 cm is 1 January 2011 (night 2010); the largest since is 12 cm on
  1 January 2019 (night 2018). S11 says "Однако с 2012 года такая высота
  не наблюдалась" (not since 2012), which our data now match exactly.
- Why it matters: a wrong date in all 3 texts; the claim row reads a
  year of 1 January as a night and adds 1 again.
- Action: correct C59 first, then the paper and FINDINGS: "the last on
  1 January 2011"; "largest 12 cm, 1 January 2019".
- Author: Fixed: C59 corrected first (the years in belhydromet-quotes.csv are years of 1 January); paper and FINDINGS now say the last case was 1 January 2011 (33 cm) and the largest since 2012 was 12 cm on 1 January 2019; "about 1 in 5 against Belhydromet's 1 in 4" added (M4).

### [B]2. Photo misses on 1 January: 3 new, not 2
- Where: paper, "Other channels on 1 January": "2 new misses are Tallinn
  2017 and 2024".
- Observed: C61 and `results/jan1/indirect-agreement.csv` (no service,
  cities with a station value) list 7 misses on 1 January: Saint
  Petersburg 2020, 2024, Moscow 2013, Riga 2023 (kept from 31 December),
  and Brest 2017, Tallinn 2017, Tallinn 2024 (new). On 31 December 8
  misses: the 4 kept, Warsaw 2011, 2017, Tallinn 2022 (resolved) and
  Vienna 2010 (no 1 January value). 4 + 3 = 7 = 83 - 76.
- Evidence: `data/indirect-items.csv`: the Brest 2017 white label comes
  from a photo of the morning of 31 December ("выглянув утром 31 декабря
  ..."); the station has 2 cm on 31 December and 0 on 1 January.
- Why it matters: the paragraph shows that nights when the snow left by
  morning turn 31 December misses into agreements, and leaves out the one
  case where the same thing turns an agreement into a miss.
- Action: "3 new misses: Tallinn 2017 and 2024 ..., and Brest 2017, a
  photo of the morning of 31 December, before the snow left".
- Author: Fixed: paper, "Other channels on 1 January": 3 new misses, Brest 2017 named as a photo of the morning of 31 December, before the snow left; C61 says the same.

### [B]3. "The reverse happened more often" is false at 10 cm
- Where: paper, end of "Snow gone by morning": "At 10 cm the snow fell
  below the line 28 times. ... The reverse happened more often. Snow came
  overnight 42 times at 1 cm and 21 times at 10 cm"; C54, "1 January
  slightly whiter".
- Observed: at 10 cm the snow went 28 times and came 21 times.
- Evidence: `results/jan1/dec31-vs-jan1.csv`, depth 10, sums over 18
  cities: white-white 520, white-green 28, green-white 21, green-green
  593 (also in `text-numbers.csv`, C54).
- Why it matters: the sentence follows the 10 cm paragraph and states
  the opposite of the numbers. At 1 cm 1 January is whiter (42 against
  20); at 10 cm it is less white (21 against 28), which fits the
  "settling" reading of the same paragraph.
- Action: "At 1 cm the reverse happened more often, 42 times; at 10 cm
  less often, 21 times." Qualify C54's direction to 1 cm.
- Author: Fixed: the sentence now gives 21 arrivals at 10 cm (3 doubtful) against 28 departures and says 1 January is a little less white at that depth; C54 states the direction per depth ("at 1 cm ... whiter, at 10 cm slightly less white").

### [B]4. Minsk 1985: "after 7 cm the morning before" is only the NSIDC copy
- Where: paper, "Belhydromet's list for Minsk": "the original, its NSIDC
  copy and ECA&D all have 16 cm with the ground fully covered, after 7 cm
  the morning before".
- Observed: on the morning of 31 December 1984 the original archive has
  16 cm, not 7.
- Evidence: `data/raw/rihmi-letter/files/26850.csv` (letter of 14
  December): `26850;1984;12;31;16;10;0;0;0`; ECA&D 399, 19841231: 16 cm;
  HSDSD 26850, 1984-12-31: 7 cm. C58 says correctly "7 cm in HSDSD";
  the paper drops "in HSDSD". `results/rihmi-letter.csv`: Minsk 1984,
  letter 16 cm / station 7 cm, one of the 4 depth differences between
  the letter and the 31 December series (with Kyiv 1988, Rostov on Don
  1954 and 1982).
- Why it matters: the sentence reads as a fact of the original archive
  (snow growing from 7 to 16 cm overnight). By the original the ground had
  16 cm on both mornings, which makes Belhydromet's "no snow" harder still
  to explain.
- Action: "16 cm on both mornings in the original and in ECA&D (the NSIDC
  copy has 7 cm on 31 December)". See also M2 for the same 4 years.
- Author: Fixed: paper says the original and ECA&D have 16 cm on both mornings, the NSIDC copy 7 cm on 31 December; C58 lists the 3 sources for 31 December 1984.

## Major remarks

### [M]1. Kaliningrad on 1 January rests on the letter, and its 14-year run on 2 nights the letter alone records
- Where: paper, "The morning of 1 January" and the 1 January bullet of
  "Conclusions"; README "Answer"; FINDINGS "Green runs on 1 January";
  C56, C57, C66.
- Observed:
  - Kaliningrad 1 January, `results/jan1/merged.csv`: 28 letter years,
    3 white (2009, 2010, 2025); 47 years from other sources, 32 white. In
    1991-2020, 18 of the 30 years come from the letter (2 white) and 12
    from other sources (8 white). The fall 17/29 to 10/30 is carried by
    the letter years; without them the city is not comparable (C56 says
    so; the paper's 1 January text does not).
  - The run of 14 green 1 Januaries, 2011-2024, needs 2014 and 2017 to be
    green. In both the letter has 4 and 5 cm on 31 December and 0 on
    1 January, and both are "series only" in
    `results/jan1/snow-gone-overnight.csv` (GHCN has 4.1 and 5.1 cm on
    31 December and nothing on 1 January; SYNOP group 4 with 4 and 5 cm
    on 31 December and silence on 1 January). Around them: IMS snow on
    1 January 2014; ERA5-Land snow on 1 January 2014 and 2017; the
    Kaliningrad channel's list (service label) white for both. On
    31 December the same city's longest run is 8. Without the letter the
    1 January run is 2 (`results/jan1/green-runs-without-letter.csv`).
  - The paper puts the per-city chance (0.004) next to "I looked at 18
    cities on 2 mornings" but gives no figure for that. With 36
    city-mornings and independent cities, the chance that at least one
    shows p 0.004 or less is about 1 - 0.996^36 = 0.13 (0.22 for 0.007).
    The Conclusions bullet and README give the runs with no chance figure
    and no caveat, while the 31 December bullet next to them says such a
    run "is not rare".
- Why it matters: the most striking new number of the addition rests on
  one source and on 2 single readings of it, and the summary texts carry
  none of the caveats that the body has.
- Action: in Conclusions, README and FINDINGS add "all from the values
  sent by letter; the run needs 2014 and 2017, when the letter alone
  records 4-5 cm gone by morning; after allowing for 18 cities and 2
  mornings a run this long in some city is not rare (about 0.13)". Add
  Kaliningrad's 1 January normal to "What we do not know" with the
  letter-only split. A possible reason why the gaps are green (GHCN and
  GTS pieces carry no zeros after the ECA&D national series ends) can be
  checked with the source columns of `merged.csv`; until checked, write it
  as a guess.
- Author: Fixed: C57 gives the letter split of 1991-2020 (18 years, 2 white, against 12 and 8), the run needing 2014 and 2017, the run without the letter (2) and the chance over 36 city mornings (0.13; Brest 0.22), computed in src/text_numbers_jan1.py. Paper body, Conclusions, README and FINDINGS carry it ("runs this long are not rare by chance"); "What this does not show" and FINDINGS "What we do not know" have a 1 January item. The reason why gaps in the copies are green is not stated as fact anywhere in the new text.

### [M]2. "Overnight" is 24 hours, and the arrival list was not checked like the departure list
- Where: paper "The snow was gone by morning 20 times and came overnight
  42 times", "came overnight 42 times at 1 cm and 21 times at 10 cm";
  FINDINGS and README the same; C54.
- Observed:
  - The pair of readings is 31 December morning to 1 January morning.
    C54 says so in its uncertainty column ("24 hours, not only the
    night"); the text does not, and "overnight" or "by morning" frames a
    change of the night.
  - Part D gives each departure a verdict; arrivals are only listed. 3
    of the 63 arrivals are not changes between the mornings but 3 of the
    4 known disagreements between the NSIDC copy and the original on
    31 December (B4): Rostov on Don 1954 at 1 cm (HSDSD 0, letter 1 cm),
    Minsk 1984 at 10 cm (HSDSD 7, letter and ECA&D 16) and Rostov on Don
    1982 at 10 cm (HSDSD 2, letter and ECA&D 20).
    `results/jan1/snow-arrived-overnight.csv` shows the original values in
    `other_station_sources`. Tallinn 2018 (1 cm arrived) has GHCN 1 cm and
    a SYNOP snow group on 31 December as well.
- Evidence: `src/new_year_night.py` (verdict only for `kind == "gone"`);
  the rows named above.
- Why it matters: "1 January is a little whiter" rests on 42 against
  20; with the original archive on 31 December it is 41 against 20 at
  1 cm and 19 against 28 at 10 cm. The conclusion holds at 1 cm; the
  word "overnight" claims more than the data show.
- Action: "between the two morning readings" (or define "overnight" once
  as the 24 hours between them); run the D verdict rule on arrivals too,
  or at least mark the 3 rows and give 41 and 19 beside 42 and 21.
- Author: Fixed: "overnight" is defined once as the 24 hours between the 2 morning readings (paper, FINDINGS). Arrivals now get a verdict by the mirror of the departure rule (CRITERIA, section after this review, post hoc): doubtful when another measured record already had the threshold on 31 December. 5 of 42 at 1 cm and 3 of 21 at 10 cm are doubtful (the 3 rows named here among them); the text gives them. The rule is wider than "use the original archive" (it also takes GHCN and SYNOP), so the counts differ slightly from 41 and 19.

### [M]3. The thaw count needs its base rate
- Where: paper "18 of the 19 nights with a weather record were a thaw";
  README "almost always in a thaw"; C66.
- Observed: the rule (TMAX above 0 °C on 31 December or 1 January, or
  rain in ISD's night) is wide: it spans 2 calendar days, and TMAX of
  1 January can fall after the morning reading.
- Evidence: the same rule (`new_year_night.ghcn_weather`, `isd_night`, as
  coded) applied to every city year with both mornings known, 1 cm:
  white-white 328 of 818 (40%); white-white in the 12 cities that have a
  departure, 149 of 311 (48%); green-white (snow came) 29 of 42 (69%);
  white-green 18 of 19. Without TMAX of 1 January: 17 of 19; the case
  that depends on it is Rostov on Don 1979 (31 December -4 °C, ISD night
  maximum 0.0 °C, no rain, 1 January TMAX 2.1 °C). The code also counts
  an ISD night temperature above 0 °C as a thaw, which `CRITERIA.md` (D)
  does not list; it changes no count here.
- Why it matters: 18 of 19 against 40-48% is a real association; but
  "almost always in a thaw" alone reads as a cause, and the same rule
  calls 69% of the nights when snow arrived a thaw too.
- Action: give the base rate next to 18 of 19; mark Rostov 1979 as a thaw
  only by the day after; add the ISD temperature to the rule in the text
  or drop it from the code.
- Author: Fixed: src/new_year_night.py writes results/jan1/thaw-base-rate.csv; the text gives 39% when the snow stayed and 69% when it came beside 18 of 19, and says a thaw is no rare event. Rostov on Don 1979 is named as a thaw only by the maximum of 1 January (column thaw_without_tmax_1jan). The ISD temperature was dropped from the code to match CRITERIA (D); no count changed.

### [M]4. Belhydromet's list: "39 of 41 agree" is mostly the snowy years
- Where: paper and FINDINGS "41 years readable, 39 agree"; README "agrees
  with the station in 39 of the 41 years"; C58, C59, C60.
- Observed:
  - Of the 11 listed snowless years, 6 can be read: 5 agree, of them 2
    with a cover state (1976, 1990, RIHMI Q1 = 1) and 3 only by an ECA&D
    0 cm (1995, 2005, 2007, "depth only"); 1985 disagrees; 5 cannot be
    read: 1975, 2014, 2018, 2024, 2025, the 4 most recent among them. The
    other 34 agreements are snowy years. After 2007 the reading is SYNOP
    only, and since silence is unknown it can confirm snow but never
    absence.
  - C60, "In Minsk, in those years, a silent report meant bare ground":
    for 2014, 2018, 2024 and 2025 the only evidence of bare ground is the
    list itself, and Belhydromet very likely builds the list from the
    same station's observations. The coincidence shows the two agree; it
    does not show what the ground was.
  - 1981: Belhydromet "snow", original no cover on the morning; ECA&D
    and HSDSD have 1 cm on 2 January 1981. If Belhydromet reads the day
    of 1 January rather than its morning, 1981 is snow for it. The paper
    says "I cannot tell where they come from"; this one alternative can
    be named.
  - "More than 15 cm about once in 4 years" (S11; "3-4" in S10): the
    station has 13 of 65 (1 in 5) over 1951-2026 and 7 of 41 (1 in 6) over
    1975-2025. FINDINGS "as Belhydromet says" fits only "not since 2012".
- Evidence: `results/jan1/belhydromet-minsk.csv`,
  `belhydromet-quotes.csv`; text of S10 and S11 in
  `data/raw/belhydromet/`.
- Why it matters: the summary suggests the list is checked; for the
  years that make news (2014-2025) it is not checked at all.
- Action: give the 2 × 2 (listed / not listed × our absent / snow /
  unknown) in the paper or FINDINGS; reword C60 to "silent in exactly the
  listed years" without "meant bare ground", or add "as the list says";
  name the 2 January 1981 value; replace "as Belhydromet says" with "1 in
  5, against Belhydromet's 1 in 4; none since 2012, as it says".
- Author: Fixed: paper and FINDINGS give the split of the 11 listed years (5 agree, 3 of them by 0 cm only; 1 disagrees; 5 unknown, all 4 recent among them) and say the agreement is mostly snowy years; C60 no longer says "meant bare ground" but that report and list agree, very likely from the same station; the 2 January 1981 value is named as a possible explanation; "as Belhydromet says" replaced by "1 in 5 against its 1 in 4; none since 2012, as it says".

### [M]5. "Weaker" and "Tallinn's drop is gone" rest on a handful of thin snowfalls
- Where: paper "The comparison ... is weaker on 1 January", Conclusions
  "Tallinn's drop is gone"; README, FINDINGS; C55, C56.
- Observed: Tallinn's 1991-2020 count rises from 15 to 21 through 6
  arrivals (2003, 2006, 2007, 2015, 2017, 2018) and no departure; 5 of the
  6 are 1-2 cm, and in 2018 GHCN and SYNOP had snow on 31 December too
  (M2). At 2 cm Tallinn on 1 January is 19 to 18. Its group change: 49 of
  76 on 31 December was 1.7 years below the 2/3 line. The Newcombe
  intervals of the two mornings overlap almost entirely (Tallinn -41 to +5
  and -22 to +22), and no test compares the mornings.
- Evidence: `results/jan1/dec31-vs-jan1.csv`, `conclusions.csv`,
  `depth-thresholds.csv`.
- Why it matters: "the drop is gone" reads as a finding about Tallinn;
  it is 6 years of 1-3 cm falling between two readings.
- Action: "On 1 January Tallinn shows no drop (21 of 30 in both); the
  difference from 31 December is 6 years with 1-3 cm of new snow by
  morning". Say that the group change is a 2-year move across a line.
- Author: Fixed: paper, FINDINGS and Conclusions say Tallinn shows no drop because of 6 years with 1 to 3 cm of new snow between the readings (C56 lists them), and that the group change is a move of 2 years across the line.

### [M]6. Many readings, one correction, a dropped threshold
- Where: paper, 10 cm sentence on Brest; CRITERIA "Correction after the
  first 1 January run"; C56.
- Observed: normals are now read at 1, 2 and 10 cm on 2 mornings for 10
  cities (60 comparisons), with Holm only within each threshold and
  morning. The one interval excluding zero in the new set, Brest at 10 cm
  on 31 December (Holm 0.39), is a new 31 December result found during the
  1 January work. CRITERIA of 16 December registered "also 10 and 30 cm";
  the correction replaced this by 1, 2 and 10 cm without saying why 30 cm
  went.
- Why it matters: the Brest sentence is fine as written ("not after the
  correction"), but a reader cannot see that it is one of 60.
- Action: one clause: exploratory, one of 60 comparisons; one line in
  CRITERIA on why 30 cm was dropped (or report it).
- Author: Fixed: one sentence in the paper ("one of 60 comparisons"), the same in FINDINGS and C56; CRITERIA, section after this review, says why 30 cm is not computed and that all depth and morning readings are exploratory.

### [M]7. Public rerun gives different results without a warning
- Where: README `NYS_DAY=0101` block; `src/series.py` (`rihmi_letter`),
  `src/belhydromet.py` (`rihmi(..., letter=True)`),
  `src/new_year_night.py` (`isd_night`).
- Observed: the letter files are not in git, and each script skips a
  missing file silently (`glob` on a missing folder, `path.exists()`
  checks). Without them `results/jan1/merged.csv`, the Kaliningrad and
  Rostov numbers, the 1981 Belhydromet reading and the thaw marks all
  change, and nothing says so. The 31 December block names the letter as
  "not redistributed"; the 1 January block does not.
- Evidence: code paths named above; the byte-for-byte rerun works only
  with `data/raw/rihmi-letter/files-0101/` and `data/raw/isd/isd-0101.csv`
  present.
- Why it matters: the repository is public and the README promises
  identical outputs.
- Action: make the scripts stop with a message when a needed raw file is
  missing; in the README say which outputs need the letter. The values may
  now be published (the owner's confirmation of 17 December); `results/jan1/rihmi-letter.csv`
  already holds every raw row, so the series can be rebuilt from it if the
  owner wants.
- Author: Partly fixed: series.py and belhydromet.py print a warning to stderr when the 1 January letter files are missing, and new_year_night.py when the ISD file is missing; README says which outputs need the letter and that its values are in results/jan1/rihmi-letter.csv. Disagree with stopping: the rest of the chain stays useful without the letter, and the warning says what differs.

## Minor remarks

### [m]1. Tallinn 2017 and 2024: the timing is supported, but not cited
- Where: paper "snow that came after the photos were taken [C61][C54]".
- Evidence: `data/raw/isd/isd-0101.csv`, Tallinn: present weather 71-73
  (snow) from 23:50 UTC 31 December 2017 and from 01:20 UTC 1 January 2025,
  depth 0 before and 3 and 8 cm at 06 UTC; the photos are 00:58 and
  00:07-00:15 local time (UTC+2), before the snow.
- Action: add this to C61 as evidence.
- Author: Fixed: C61 cites the ISD hours of snow; the paper says the hourly reports show snow starting after the photos.

### [m]2. Labels named differently in C61 and C68
- C68 "photo labels 17 of 19" includes service-only labels (Kaliningrad
  2014 and 2017, white from the weather channel's list); C61 and C62
  leave them out. Say "photo and service labels" in C68. In the paper
  "they agree every time, in 169 of 169 years" add "the same archive, so
  this checks the reading".
- Author: Fixed: C68 says "photo and service labels"; the paper says the 169 of 169 overlap is the same archive and checks the reading.

### [m]3. One-night snow is a lower bound
- `new_year_night.py` sets `one_night_snow` to 0 when the source has no
  30 December value (Kaliningrad 2014, 2017, Rostov on Don 2014, all
  letter-only). They are unknown, not "no". "6 times" is "at least 6".
- Author: Fixed: "at least 6" in paper, FINDINGS and C66.

### [m]4. GHCN validation on 1 January
- `results/jan1/ghcn-validation.csv`: Brest fails on 1 January (0.915,
  2 false zeros, 2 false whites), only Warsaw passes. No GHCN value enters
  the 1 January series, so nothing changes, but no claim row records it.
- Author: Fixed: C69 records the 1 January GHCN validation (Warsaw passes, Brest fails, 0.915).

### [m]5. Tags and the "before the first number" sentence
- Paper, first paragraph: "[C55][out: CRITERIA.md ...]" tags a sentence
  about when the rules were written; C55 is about city groups. Section D
  was written after `dec31-vs-jan1.csv` (with the list of departures) had
  been seen, as CRITERIA says; the paper's "written down before the first
  number" does not.
- Author: Fixed: the first paragraph now has its own claim, C70, and says that the rule for nights when the snow left was written after the list of those nights had been seen.

### [m]6. Small wording
- Moscow "fits the station exactly": 73 of the 90 years are known; "is
  consistent with".
- Rostov on Don 2014: the letter's 31 December row is 1 cm with 30% cover
  (`1;3;0;0;0`), which supports "at the edge of 1 cm"; worth a clause.
- "20 of the 26 mornings from 2000 to 2025": these are nights 2000-2025,
  mornings of 1 January 2001-2026.
- "What this does not show" and FINDINGS "What we do not know" have no
  1 January item; the 24-hour window, Kaliningrad's letter-only years and
  SYNOP silence belong there.
- Author: Fixed: Moscow "is consistent with"; Rostov on Don 2014 "1 cm with the ground 30% covered"; Belarus counts given for the mornings of 1 January 2001 to 2026.

## Checks that passed

- CRITERIA order: Part A and B before any 1 January count; the letter
  rule before the file was opened (dated sections of CRITERIA); the
  post-hoc items (10/2 cm correction, C60, the readings of the photo
  misses) are marked in CRITERIA or CLAIMS.
- Groups, normals, Holm, Newcombe, Fisher and the run DP recomputed; all
  numbers of C55, C56, C57 match.
- Departures at 1 and 10 cm: counts, verdicts, depths, one-night list,
  same-night cities and the weather figures quoted for Kaliningrad 1964,
  2014, 2017, Brest and Warsaw 2017, Rostov 2014 match the CSV.
- The two letters differ row by row (31 December and 1 January: 46 of 76
  rows identical for Kaliningrad, 25 of 42 for Minsk), so the 1 January
  file is not a copy of the 31 December one; the 1 January overlap agrees
  in depth as well (0 differences in 169).
- No day shift between HSDSD and ECA&D at the 16 stations they share.

## Blocker list

- B1: Minsk > 15 cm, last case 1 January 2011 and largest since 12 cm on
  1 January 2019 (C59, paper, FINDINGS).
- B2: 3 new photo misses on 1 January, not 2 (Brest 2017 missing in the
  paper).
- B3: at 10 cm the reverse happened less often (21 against 28), not more;
  C54 direction holds only at 1 cm.
- B4: Minsk 31 December 1984 is 16 cm in the original and in ECA&D; 7 cm
  is only the NSIDC copy.

## Round 2

Checked against the version after round 1. Reran the whole 1 January chain (README
order) and then the 31 December chain: `git status` shows no tracked file
changed, so `results/jan1/` (with the new `thaw-base-rate.csv` and the new
columns of the overnight lists) and `results/` rebuild byte for byte. The
missing-file warnings were tested by pointing `series.RAW` and
`belhydromet.RAW` at an empty folder in a scratch run (no data touched):
both print their warning and return no letter rows.

New numbers recomputed:
- Thaw base rate (rule of CRITERIA D, without the ISD temperature):
  white-white 323 of 818 (39%), green-white 29 of 42 (69%), green-green 217
  of 258, white-green 18 of 19; the same as my own count with that rule.
  Rostov on Don 1979 is the only departure that is a thaw by TMAX of
  1 January alone.
- Doubtful arrivals: 5 of 42 at 1 cm (Kaliningrad 1977, Rostov on Don 1954,
  Tallinn 2018, Vilnius 2018, Voronezh 2015) and 3 of 21 at 10 cm (Brest
  2009, Minsk 1984, Rostov on Don 1982); each row checked in
  `snow-arrived-overnight.csv` against its other sources and SYNOP group.
- Tallinn 1991-2020 arrivals: 2003 (1 cm), 2006 (2), 2007 (2), 2015 (1),
  2017 (3), 2018 (1); 15 + 6 = 21.
- Kaliningrad 1991-2020: 18 letter years (2 white), 12 others (8 white).
- Belhydromet 2 × 2: listed 2 / 3 / 1 / 5, not listed 34 / 1 / 5.
- Chance over 36 city mornings: Brest 0.22 holds. Kaliningrad does not, see
  B5.

### Items of round 1
- B1 Closed. C59, paper and FINDINGS: 1 January 2011 (33 cm), 12 cm on
  1 January 2019; "1 in 5 against 1 in 4".
- B2 Closed. 3 new misses, Brest 2017 explained, in paper and C61.
- B3 Closed. 21 arrivals (3 doubtful) against 28 departures at 10 cm, "a
  little less white"; C54 gives the direction per depth.
- B4 Closed. Original and ECA&D 16 cm on both mornings, NSIDC copy 7 cm,
  in paper and C58. (Nit: "with the ground fully covered" is the original's
  cover state; ECA&D has depth only.)
- M1 Closed. Letter split, the 2014/2017 dependence, the run of 2 without
  the letter and the 36-morning chance are in the body, C57 and FINDINGS;
  Conclusions and README say the runs are not rare by chance and that
  Kaliningrad's are all from the letter; "What this does not show" and
  "What we do not know" carry the dependence. The figure 0.13 itself is
  wrong, see B5.
- M2 Closed. "Overnight" defined once as the 24 hours between readings;
  arrivals have a post hoc verdict, labelled as such in CRITERIA and C70;
  text gives 5 of 42 and 3 of 21.
- M3 Closed. Base rate in paper, FINDINGS and C66; Rostov 1979 named; the
  code now follows the written rule. README still says "mostly in a thaw"
  without the base rate (minor, see n2).
- M4 Closed. 2 × 2 in C58 and the text; C60 reworded; 2 January 1981 named;
  "1 in 5 against 1 in 4".
- M5 Closed. Tallinn's 6 years and the 2-year move across the line in the
  paper, FINDINGS and C56 (but see n1).
- M6 Closed. "One of 60 comparisons", exploratory, Holm scope in C56 and
  CRITERIA; the 30 cm line explained.
- M7 Closed. Warnings on stderr in series.py, belhydromet.py and
  new_year_night.py, README names what differs and where the values are.
  The author disagrees with stopping; a warning that names the affected
  outputs is proportionate, so I accept it.
- m1-m5 Closed. m6 Partly: the paper says "is consistent with" for
  Moscow, but C63 still says "fits exactly".

### [B]5. "About 0.13" is computed from a rounded probability
- Where: paper "The morning of 1 January" and Conclusions (via "not rare"),
  FINDINGS, C57; `src/text_numbers_jan1.py` (`con_p` reads
  `conclusions.csv`, where p is rounded to 3 decimals).
- Observed: the script raises the rounded per-city 0.004 to 36 mornings.
- Evidence: `analyze.p_run(75, 14, 40/75)` = 0.00443, so
  1 - (1 - 0.00443)^36 = 0.148. Brest: p_run(76, 10, 32/76) = 0.00685,
  giving 0.219, so 0.22 stands. (The 0.13 in my round 1 remark came from
  the same rounded value; the error is mine as much as the text's.)
- Why it matters: a number of the text differs from its recomputation; the
  conclusion ("not rare") does not change.
- Action: compute from the unrounded p (call `p_run` in
  `text_numbers_jan1.py`, or read `green-runs.csv` with more digits) and
  write "about 0.15" in the paper, FINDINGS and C57.

### New minor notes
- n1. Tallinn 2018 is one of the 6 years said to have "a thin layer ...
  fell between the 2 readings", and also one of the 5 arrivals the new rule
  calls doubtful (GHCN 1 cm on 31 December, the trigger; SYNOP also sent a
  snow group, 47999, depth not measurable). Say
  "6 years, 1 of them doubtful" or "5 to 6 years".
- n2. README "mostly in a thaw": add "(39% of nights with snow kept were
  a thaw too)", or drop the phrase.
- n3. C63 "fits exactly" against the paper's "is consistent with".

### Blocker list, round 2
- B5: the 36-morning chance for Kaliningrad is about 0.15, not 0.13.

## Author's answers to round 2

- B5: Fixed: `src/text_numbers_jan1.py` now computes the per-city chance with
  `analyze.p_run` on the unrounded 1 January series (Kaliningrad 0.00443,
  Brest 0.00685), giving 0.15 and 0.22; paper, FINDINGS and C57 say "about
  0.15".
- B4 nit: Fixed: "16 cm, the original with the ground fully covered".
- n1: Fixed: paper, FINDINGS and C56 say that 1 of Tallinn's 6 years, 2018,
  is doubtful (another record had 1 cm on 31 December).
- n2: Fixed: README gives 18 of 19 with the base rate (39% when the snow
  stayed).
- n3 (m6): Fixed: C63 says "is consistent with the station".

## Round 3

Checked against the version after round 2. Reran `src/text_numbers_jan1.py`:
`results/jan1/text-numbers.csv` is unchanged against git, so the new
numbers are what the script writes. It gives per-city 0.00443
(Kaliningrad) and 0.00685 (Brest), so 0.15 and 0.22 over 36 mornings. My
own call to `analyze.p_run(75, 14, 40/75)` and `p_run(76, 10, 32/76)` gives
the same: 0.148 and 0.219. No "0.13" is left in the paper, FINDINGS,
README or CLAIMS.

- B5 Closed. The chance is computed from the unrounded p; paper, FINDINGS
  and C57 say "about 0.15" (Brest 0.22). C57 records the correction.
- B4 nit Closed. "16 cm, the original with the ground fully covered".
- n1 Closed. Paper, FINDINGS and C56 say that 1 of Tallinn's 6 years,
  2018, is doubtful (GHCN 1 cm on 31 December).
- n2 Closed. README gives 18 of 19 with the base rate (39% when the snow
  stayed).
- n3 Closed. C63 now says "is consistent with the station".

No new blocker. No open blocker remains in review 04.
