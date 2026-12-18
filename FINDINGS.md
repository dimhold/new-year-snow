# Findings: `new-year-snow`

Short, with numbers; every figure carries a `[C..]` tag and a row in
`CLAIMS.md`. Access: see README.

"White" means at least 1 cm of snow on the ground on the morning of
31 December at the city's main station; "green" means less.

## Answer

Snow on New Year's Eve has probably become somewhat rarer in the western
and Baltic cities. "Probably" rests on directions, not on a test: of the
10 cities that can be compared, 7 lost white years and none gained, and
the model agrees in 13 of 22 cities with none the other way. These cities
share their winters, so the directions are not independent, and no single
city shows a change that is clear of chance.

- In the east it barely changed. Kazan (75 of 75 known years), Yekaterinburg
  (76 of 76) and Nizhny Novgorod (75 of 75) were white every year. So was
  Astana in all 50 years up to 2005 [C03][out: src/text_numbers.py →
  results/text-numbers.csv]. Moscow had 2 green years out of 74, 1951 and
  2017 [C04][out: src/text_numbers.py → results/text-numbers.csv].
- In the west and south a green New Year's Eve was always common. Over all
  known years the share white is 32% in Vienna, 39% in Rostov on Don, 44%
  in Warsaw and 52% in Brest [C29][out: src/text_numbers.py →
  results/text-numbers.csv].
- 10 cities can be compared between 1961-1990 and 1991-2020. 7 got less
  white, 3 stayed white every year, none got whiter. The largest drops are
  Kaliningrad 18 of 29 to 11 of 30 (-25 points, 95% interval -47 to
  -0.03), Tallinn 21 to 15 of 30 (-20, -41 to +5), Saint Petersburg 27 to
  22 and Warsaw 17 to 12 (-17 each) [C05][C06][C07][out: src/analyze.py →
  results/normals.csv]. Kaliningrad's interval stops just short of zero,
  but its exact test gives p = 0.07 and 0.70 after the correction for 10
  cities; every other interval includes zero. With a 2 cm threshold the
  directions are the same. Warsaw, Saint Petersburg and Kaliningrad then
  have intervals that exclude zero, but none survives the correction
  [C25][out: src/text_numbers.py → results/text-numbers.csv].
- Kaliningrad is in this comparison only because of values that the
  Russian archive RIHMI sent by letter, which I folded in after seeing
  them. Without them 9 cities are compared, with the same numbers, and
  Kaliningrad has too few recent years [C53][out: src/analyze.py →
  results/normals.csv].
- Warsaw and Brest had 7 green New Year's Eves in a row, 2018 to 2024. That
  is their longest run since 1950. Even so, a run this long would turn up by
  chance with probability 0.43 for Warsaw and 0.20 for Brest. Vienna had a
  run of 7 in 1986-1992 and Kaliningrad one of 8 in 1987-1994 (chance
  0.20); 6 of Kaliningrad's 8 years come from the letter [C08][C28][C53][out:
  src/analyze.py → results/green-runs.csv].
- The ERA5-Land model points the same way. In 13 of 22 cities it is less
  white in 1991-2020 than in 1961-1990, 9 are unchanged and none is whiter.
  None of these changes survives the correction either [C10][out:
  src/analyze.py → results/era5land-normals.csv].

## The morning of 1 January (added 17 December 2026)

Same rules, morning moved to 1 January; the night keeps the name of
31 December, and "overnight" means the 24 hours between the 2 morning
readings. The Obninsk centre sent its 1 January values for the same 4
stations on 17 December; they were folded in by a rule written before the
file was opened, agree with the other sources (the same archive) in 169
of 169 years and bring Kaliningrad to 75 known years and Rostov on Don to
62 [C68][out: src/rihmi_letter.py → results/jan1/rihmi-letter-summary.csv].

- The 2 mornings agree in 1100 of the 1162 city years where both are
  known. At 1 cm the snow was gone by morning 20 times and came 42 times
  (5 of them doubtful); at 10 cm it went below the line 28 times and came
  21 times [C54][out: src/text_numbers_jan1.py → results/jan1/text-numbers.csv].
- The east is unchanged: Kazan, Yekaterinburg, Nizhny Novgorod and Astana
  were white on every known 1 January. 17 of 18 cities keep their group;
  Tallinn moves from often green to mostly white (49 to 55 of 76), a move
  of 2 years across the line [C55][out: src/jan1_compare.py →
  results/jan1/conclusions.csv].
- The change in the west is weaker. Of the 10 cities compared between
  1961-1990 and 1991-2020, 5 had a lower share of white 1 Januaries, 5 no
  change, none a higher one. Tallinn shows no drop on 1 January (21 of 30
  in both), because of 6 years (1 of them doubtful) with 1 to 3 cm of new snow between the
  readings. Kaliningrad falls by 25 points again, 17 of 29 to 10 of 30,
  but its interval reaches zero, and 18 of its 30 recent years come from
  the letter. No interval excludes zero at 1 or 2 cm; at 10 cm Brest no
  longer does either. These are 60 exploratory comparisons [C56][out:
  src/analyze.py → results/jan1/normals.csv].
- Green runs on 1 January: Kaliningrad 14 in a row, 2011 to 2024 (mornings of
  1 January 2012 to 2025), all
  from the letter, and needing 2014 and 2017, when only the letter records
  the snow gone by morning; Brest and Warsaw 10, 2015 to 2024. Per city,
  with independent years, a run that long has probability 0.004, 0.007
  and 0.096; but with 18 cities on 2 mornings the chance that at least one
  is as unlikely as Kaliningrad's is about 0.15, so these runs are not rare
  by chance. All 3 were white on 1 January 2026 [C57][out: src/analyze.py →
  results/jan1/green-runs.csv].
- Belhydromet's list of Minsk New Years with no snow cover at all
  (1975-2025, its own rule, patches count as snow): 41 years readable,
  39 agree, but mostly snowy ones. Of the 11 listed years 5 agree (3 only
  by a 0 cm depth), 1 disagrees and 5 cannot be read, among them all 4
  recent ones. 1 January 1981: Belhydromet snow, the Obninsk original no
  cover in the morning (1 cm on 2 January). 1 January 1985: Belhydromet no
  snow, the original and ECA&D 16 cm with full cover on both mornings,
  which the centre confirmed [C58][out: src/belhydromet.py →
  results/jan1/belhydromet-minsk.csv]. More than 15 cm in 13 of 65 known
  years, about 1 in 5 against Belhydromet's 1 in 4; the last on 1 January
  2011, none since 2012, as it says [C59]. Found after the comparison: the
  Minsk morning report is silent on 1 January in exactly the 6 listed
  years of 2001-2025; Belhydromet very likely uses the same station, so
  this shows agreement, not the state of the ground [C60][out:
  src/belarus_synop.py → results/jan1/belarus-synop.csv].
- Other channels: photos and news of the night agree with the 1 January
  station value in 76 of 83 city years [C61]; ERA5-Land again shows snow
  where photos show bare ground, 13 of 45, never the reverse [C62]; NOAA
  ISD agrees in 357 of 375 and answers 7 open city years [C64]; no forum
  post or service review was written on 1 January [C65]; Moscow's "one
  snowless New Year in 90 years, 2017" is consistent with 1 January
  [C63][out: src/text_numbers_jan1.py → results/jan1/text-numbers.csv].
- Snow gone by morning, 20 nights: 12 shown by a second record of the
  same observation, 8 by the main series only. A thaw in 18 of the 19
  with weather data, against 39% of the city years when the snow stayed
  and 69% when it came (not in Rostov on Don 2014, 1 cm to 0 in frost).
  At least 6 times the snow came only for that night. Largest Kaliningrad
  1964, 11 cm to 0. At 10 cm, 28 nights, mostly the depth settling a few
  centimetres (median 4 cm), 5 doubtful [C66][C67][out:
  src/new_year_night.py → results/jan1/snow-gone-overnight.csv].

## What it rests on

- National station series. ECA&D blended series come first, then for
  Belarus and Russia the original RIHMI archive, the NSIDC set derived from
  it (HSDSD), IMGW for Poland and LHMT for Vilnius after 2016. Terms are in
  `data/README.md`. The 31 December values RIHMI sent by letter fill only
  years no other source has: Kaliningrad 1987-1991, 1994, 1997, 1998 and
  2009-2025, Rostov on Don 2006 and 2011-2025 [C51][C53][out:
  src/rihmi_letter.py → results/rihmi-letter.csv].
- 2 independent checks of the reading. Vienna 24 December matches
  GeoSphere's published count in all 6 decades from the 1950s to the 2000s
  [C14][out: src/text_numbers.py → results/text-numbers.csv]. Moscow on
  1 January 2008, 2014, 2016 and 2018 matches the published depths [C15][S02][out: src/analyze.py → results/moscow-check.csv].
- Steps taken after results were seen, each disclosed with what changes
  without it:
  - the original archive is used before an ECA&D copy of it;
  - a 0 cm from a winter of at least 60 valid days without snow counts only
    if the IMS satellite map is also clear;
  - the RIHMI letter folded into the series on the owner's decision, and
    its merge order corrected after the first rerun, when it had replaced
    2 values of other sources;
  - the Rostov on Don check below, which had no rule written in advance.

  The first 2 fix a defect in ECA&D's copy of Nizhny Novgorod. There, 20 winters
  in 1977-2003 read 0 cm every day, while the original has snow on 114 to
  151 days in each [C16][out: src/merge.py → results/zero-winters.csv].
  The 7 Rostov on Don winters set to unknown look like the same fault:
  the copy has 0 cm on every day from November 1992 to December 1996 and
  from March 2006 to its end in 2008, while the GHCN temperature and
  precipitation of the same station show ordinary winters. The original
  sent by letter has no observation on 31 December of 1992-1995, 2007 and
  2008 [C33][out: src/check_rostov.py → results/rostov-winters.csv].
  Without the first 2 rules, Nizhny Novgorod changes most among the 10
  compared cities (16 to 22 of 30 instead of 30 and 30), and Kaliningrad
  gains one white year in 1961-1990 (1977), which gives it p = 0.038
  before the correction (interval -50 to -3) [C17][C18][C53][out:
  src/analyze.py → results/normals.csv]. Without the letter, see above.
- GHCN Daily was tested as a gap filler. It passed at 2 of 17 stations, so
  none of its values entered the tables [C01][C31][out:
  src/text_numbers.py → results/text-numbers.csv].
- The pipeline is scripted and reruns to identical bytes. The first
  science review rebuilt the merged series and the normals with its own
  code, before the letter was folded in (`reviews/02-science.md`). The
  second, after the letter was folded in, reran the scripts to identical outputs and
  recomputed the statistics and the counts added after closing with its own code,
  but did not rebuild the series (`reviews/03-science.md`).

## What we do not know

- Whether the decline is real in any single city. The samples are 30
  years per period; only Kaliningrad's 1 cm interval stops short of zero,
  and it does so only with the letter [C05][C53][out: src/analyze.py →
  results/normals.csv].
- Whether the gaps in the copies are random. The 8 Kaliningrad years of
  1987-1998 that the copies lack and the letter filled are all green, so
  years missing from the RIHMI copies are more often green. Decade shares
  that rest on copies with gaps may be too white [C53][out:
  results/merged.csv].
- The share of white years in the 4 Belarusian regional centres. There
  are no national series. Their raw weather reports from 2000 give the
  white years (Vitebsk 20, Mogilev 17, Gomel 13, Grodno 11 of 26) but are
  silent in 5 to 11 years each, so no share can be taken [C42][out:
  src/belarus_synop.py → results/belarus-synop.csv]. ERA5-Land calls about
  half of the years white when the station saw bare ground (157 of 315)
  [C11][out: src/text_numbers.py → results/text-numbers.csv], so its
  counts for these cities are likely too high.
- Shares for recent years in Minsk, Kyiv, Almaty, Astana. Their station
  series end in 2007 (Minsk), 1992 (Kyiv) and 2005 (Almaty, Astana) [C23][out:
  src/text_numbers.py → results/text-numbers.csv]. The raw reports give
  counts: Minsk 13 white New Year's Eves in the 18 years after 2007 [C42][out:
  results/belarus-synop.csv], Astana 21 of 21 and Almaty 19 of 21 years
  without a station value, Kyiv 12 white, 8 green or patchy and 6 silent
  in 2000-2025 [C45][out: results/synop-cities.csv].
- What station moves, the switch to automatic sensors (Vilnius from 2016),
  the change of station in Rostov on Don and changed surroundings did to
  the counts [C30][C33][out: data/stations.csv; results/rihmi-letter.csv]. A station is one point, not the city's streets.
- Whether the green run of 2018-2024 in Warsaw and Brest starts a trend.
  6 recent years cannot tell it from chance [C28][out: src/analyze.py →
  results/green-runs.csv].
- On 1 January: whether Kaliningrad's recent green years would hold
  without the letter, its only source after 2007 [C57][C68]; what the
  ground was in the recent years of Belhydromet's list (2014-2025), where
  only silent reports exist [C58][C60]; and whether a change between the
  2 morning readings happened in the night or in the day before [C54].

## Checks after closing (13-14 December 2026)

Checks were added after the topic was closed. For each, its rule was
written in `CRITERIA.md` before its numbers, except the steps listed above
and 3 comparisons marked post hoc below. Only one changes the tables above: the
RIHMI values sent by letter, which the owner decided to fold into the
series after they were seen.

**What weather services and newspapers said.** Most of it matches the
station series. The odds quoted by neg.by from unnamed experts, a snowless
New Year "once in 4-5 years" in the centre, fit Minsk, with 24 white of
the last 30 known years. "Every second year" in the south fits Brest at
39 of 75. The Moscow depths quoted for 1 January 2008, 2014, 2016, 2018
and 2020 are the same as ours. Riga had 0 cm at Christmas in every year
the Latvian service called snowless across the country for which Riga has
data, 5 of 8. A Kaliningrad weather channel's list of years with snow on
31 December, 2004-2023, matches the station in 16 of 20 [C34][out:
src/people_check.py → results/people-check.csv]. 2 statements do not fit.
In Tallinn the Estonian service said Christmas Eve was snowy in about half
of 50 years, while the station has 35 of 50. For Gomel the "every second
year" does not fit the satellite map either [C35][out:
results/people-check.csv]. Moscow's "one snowless New Year in 90 years,
2017" leaves out 1951, which the original archive records as a thaw with
half or less of the ground covered on 29-31 December [C36][S09].

**Photos and news of the night, 2010-2025.** The search was blind,
without our numbers. Where a station value exists, their white or green
label matched it in 78 of 86 city years. In 5 of the 8 misses the photos
showed bare ground while the station had 1-3 cm, a layer too thin to see.
In the other 3 the station read 0 cm in the morning and the snow came later
or lay only on the city edge [C37][out: src/indirect_check.py →
results/indirect-agreement.csv]. Against the raw weather reports, a
comparison added after the science review, the photos do worse. Where the
report measured snow, the photos show bare ground on 14 of 58 nights
(about 1 in 4), among them Minsk in 2019-2022 with 6, 2, 6 and 15 cm; on
no night do the photos show snow that the report lacks [C52][out:
results/indirect-agreement.csv]. So a green photo label is weak evidence.
Where neither a station nor a report answers, 41 nights have a label: 14
are green in the photos and white in ERA5-Land, none the other way, and
for IMS it is 8 and none [C38][out: results/indirect-agreement.csv].
Part of that gap is the photos. Every item is listed with its
link in `data/indirect-items.csv`.

For Minsk the photos show white streets on 4 of 6 nights in 2010-2015 and
on none of 8 in 2017-2024, but the reports had snow on the ground in
2018-2022; as measurements they take precedence. Gomel looks the same:
bare streets in the photos in 2019-2024, snow in the reports in 2019,
2021 and 2022 [C39][out: results/belarus-synop.csv]. The night of 2025
was white almost everywhere, in 15 of 17 cities with a label [C40][out:
src/text_numbers.py → results/text-numbers.csv].

**Raw weather reports for Belarus, 2000-2025.** The OGIMET archive keeps
the reports as stations sent them. Their snow depth agrees with the
national archives of 5 nearby stations in 49 of 51 city years [C41][out:
src/ogimet_calibrate.py → results/ogimet-calibration.csv]. A report
without the snow group is not a reliable zero (41 of 45, below the bar
set in advance), so silent years stay unknown. The reports give the
Belarusian regional centres their white years: Vitebsk 20, Mogilev 17,
Gomel 13, Grodno 11 of 26; Grodno has sent no reports under its number
since 2021 [C42][out: results/belarus-synop.csv]. They also show that
GHCN loses depths the reports carry: Grodno has 4 of its 11 snowy New
Year's Eves in GHCN, Mogilev 3 of 12 [C43][out: results/ogimet-vs-ghcn.csv].
The article's earlier sentence blaming the reports was wrong and is
corrected.

**Raw weather reports for the other gaps.** On 35 more city years with a
station value the snow group agreed every time [C44][out:
results/synop-overlap.csv]. Astana was white on all 21 New Year's mornings
its series lacks (2000, 2006-2025), Almaty on 19 of 21. Vilnius fills
2000-2015 with 13 white, 2 green and 1 silent year. Kyiv, with no station
value after 1992, has 12 white, 8 green or patchy and 6 silent years in
2000-2025; 4 of the 5 mornings of 2020-2024 were green. Riga stays open:
its reports are mostly silent [C45][out: results/synop-cities.csv].
Silence stays unknown. At Saint Petersburg, Brest and Voronezh it meant
less than 1 cm in 24 of 26 cases, a count made after the fact, but
Voronezh was silent with 42 cm in 2001 [C44][out: results/synop-overlap.csv],
and Rostov on Don, as its station values showed later, with 17 cm in 2015
[C45][C51][out: results/rihmi-letter.csv].

**More channels (14 December 2026).** NOAA's ISD archive repeats the
weather reports read above. Its morning depths match the stations in 356
of 365 city years, but where the reports are silent ISD is silent too: of
the 103 city years from 2000 to 2025 then without a measured answer, it
adds only Vienna in 2014, white with 5 cm [C46][out: src/isd_check.py →
results/isd-calibration.csv]. Snowfall on the day is a weak hint. When
snow fell on 31 December the station already had snow that morning in
84% of city years, against 44% when it did not, and on 72 days snow or
sleet was reported on 31 December although the morning reading was 0 cm
[C47][out: results/isd-calibration.csv]. Posts by amateur observers on
weather forums and the national services' monthly reviews agree with the
station or report in 9 of 9 nights where both exist; 3 more such nights
they call patchy, 2 of them with 13 and 1 cm measured. Sorted after the
science review by the rule set in advance, they suggest 7 more open city
years, all green: Vienna 2017, Grodno 2019, 2020 and 2022, Minsk 2017,
2023 and 2024; 3 of these rest on afternoon or evening posts. Nizhny
Novgorod 2025 (an evening guess after a day of snowfall) and Kyiv 2017
(inferred from 27 December) fall outside the rule [C48][out:
data/forum-review-items.csv]. The national reviews almost never name a
city. Geotagged Flickr photos of the night do not pass the check set
before counting: their label matches the station on 27 of 35 nights,
below the 80% asked for, so they settle no open year. The misses go one
way: bare streets in the photos on nights the station had snow explain
all 8 of them. A look through the photos then found trees in blossom and
unrelated scenes among those dated 31 December or 1 January, so the dates
Flickr gives cannot be trusted and the channel was dropped [C49][out:
results/flickr-agreement.csv]. On 31 December the Meteosat snow mask
mostly sees cloud: at the city point it reports snow or bare ground on 29
of 280 city nights from 2011 to 2025 (10%); the rest is cloud (70%) or
classes I could not identify, so it settles nothing [C50][out:
src/hsaf_check.py → results/hsaf-agreement.csv]. The Russian archive
RIHMI-WDC sent, on request, the 31 December readings of 4 stations. Where
the series already had a value they agree in 168 of 170 years, which
checks the parsing, not the source. They answer 29 of the 103 open city
years. Kaliningrad was bare in 12 of its 13 open years (the exception is
2025, with 11 cm). Rostov on Don has 16 of its 20 open years answered, 6
of them white; there is no observation for 2007-2010. Photos or video of
the night exist for 17 of these 29 nights, and they agree with the
station on all 17 [C51][out: results/rihmi-letter-summary.csv]. That
leaves 74 city years in 2000-2025 without a station value or a report,
73 without any measured value [C51][out: src/text_numbers.py →
results/text-numbers.csv].
