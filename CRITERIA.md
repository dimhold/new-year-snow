# Criteria: new-year-snow

Written before the first run. Not edited after the first number. Changes
after that are added below as dated sections, never by rewriting.

## What was seen before this file (2026-12-13)
While checking which data exist, a first look printed for each station:
the number of years with a value on 31 December in GHCN-Daily and in ECA&D
(per period 1950-1979, 1980-1999, 2000-2025), and, for ECA&D, the number of
years with a zero on 31 December over the whole record (for example Minsk 10
of 80). No share by decade, no comparison of periods and no city ranking was
computed or seen. The first search printed the non-empty GHCN values on
31 December per city (counts only).

## For all depths (pop: this block only)

### What we measure (metric)
- **White New Year's Eve:** snow depth on the ground on 31 December of at
  least 1 cm, as the station's daily value for that date. The year is named
  by 31 December (the night 2017/18 is "2017").
- **Per city and decade** (1950s ... 2010s, and 2020-2025 as a short last
  period): white years / years with a known value, with a 95% Wilson
  interval.
- **Two climate normals:** 1961-1990 against 1991-2020 (WMO standard
  periods), the difference in share with a 95% interval (Newcombe method).
  This is the headline comparison. No p value is the headline; with 22
  cities any test is Holm corrected and reported with the effect size.
- **Secondary:** median depth on 31 December per decade; the Christmas date
  (24 December) only for the Vienna check.

### Cities and stations
- A city is represented by a station named after it or within 25 km of its
  centre. A station further away is not used for the city (Vasilevichi,
  85 km from Gomel, is not Gomel).
- 22 cities (21 chosen by the owner plus Vienna): Minsk, Brest, Grodno, Gomel, Mogilev, Vitebsk; Moscow, Saint
  Petersburg, Voronezh, Rostov-on-Don, Nizhny Novgorod, Kaliningrad, Kazan,
  Yekaterinburg; Kyiv, Vilnius, Riga, Tallinn, Warsaw; Almaty, Astana;
  Vienna (check against GeoSphere).

### Sources (all open daily snow depth sources we can get)
1. ECA&D blend, element SD (records zero; quality flag 0 only).
2. HSDSD (NSIDC G01092, former USSR stations to 1995).
3. RIHMI-WDC (meteo.ru) daily snow cover for Russian stations, if it can be
   downloaded without terms that forbid publication; otherwise listed as not
   used, with the reason.
4. IMGW public synop data for Warsaw (field PKSN).
5. GHCN-Daily, element SNWD.
6. ERA5 reanalysis snow depth at the city's coordinates (through Open-Meteo
   or Copernicus), a model, not an observation: reported as a separate series
   and never merged into the station series.
Web archives of weather sites without an open licence are not used as
series; they may be quoted for single checks with a link.

### Merging station sources into one series per city
- Priority for a city and year: ECA&D, HSDSD, RIHMI-WDC, IMGW, GHCN.
- **GHCN does not write zero.** A missing SNWD on a day when the same
  station reported temperature or precipitation is read as "no snow" only if,
  over all city-years where ECA&D (or HSDSD) has a value, this reading agrees
  with the zero / non-zero of that source in at least 95% of cases, checked
  per country. Otherwise such a day is unknown.
- A city-decade is reported only if at least 7 of its 10 years are known
  (4 of 6 for 2020-2025); otherwise "not enough data". A normal period is
  compared only if both periods have at least 24 of 30 years known.

### Cross check of sources (owner's request)
- For every pair of sources and every city-year where both have a value:
  agreement on white / not white, and the depth difference. Depths within
  2 cm count as the same (different observation times). Report agreement per
  pair and per city, and list every disagreement on white / not white.
- ERA5 against the merged station series in the same way, per city.
- If two station sources disagree on white / not white in more than 10% of
  shared years for a city, that city is reported with this flag and the
  disagreement is described.

### Checks against published numbers
- **Vienna:** white Christmas (24 December, at least 1 cm) per decade from
  our data against GeoSphere Austria (1950s ... 2010s: 3, 6, 3, 2, 2, 2, 2;
  2020s: 0). Pass if every decade differs by at most 1 year. If it fails, we
  stop and find the cause before any other city is counted.
- **Moscow:** 31 December 2017 without snow; 2007, 2013, 2015, 2019 with
  1 to 4 cm, as quoted by weather services. Mismatches are reported.

### What counts as a failed run
A source file that cannot be parsed, a checksum that changes between
download and use, or a station whose coordinates move by more than 25 km
within the series (the years after the move are dropped for that city).

### Budget (money, limits, time)
Money 0 (open data); about 2 days.

### Repeat: how many times and how we compare
The repeat is the independent sources themselves: wherever two sources
cover the same city-years, the decade shares are computed from each and
reported side by side. All scripts are deterministic; the interval
computations use no random numbers.

## 2026-12-13, before any snow number: corrections
- City count: the owner's list is 21 cities; with Vienna 22. Earlier text
  said 23 by a counting slip; corrected everywhere.
- ERA5 and ERA5-Land values (Open-Meteo archive API, models=era5 from 1940
  and models=era5_land from 1950) are taken at 06:00 UTC of the date, the
  hour closest to the morning station observation in the region; threshold
  0.01 m (1 cm), the same as for stations.
- One station per city and source (list in `data/stations.csv`, made from
  station lists only): the city's main synoptic station named after the
  city; where several lie within 25 km, the one with the city's name and the
  longest record. Where sources give the same city different station
  indexes (Voronezh, Rostov-on-Don, Nizhny Novgorod), the cross check of
  sources reports this.
- HSDSD values count only with snow depth quality 0 and snow depth
  characteristic not 5 (humidity written into the field) and not 9;
  characteristic 1 to 4 means no snow at the site (0 cm).
- IMGW: PKSN with status 9 ("no phenomenon") is 0 cm.
- ERA5 (0.25°) through Open-Meteo returns no snow depth (null for every
  hour, checked on Minsk 1940 ... and Moscow 1985); only ERA5-Land is used
  as the reanalysis series, from 1950.

## 2026-12-13, after the Vienna check, before any other city is counted
- Vienna check (24 December, white per decade, ECA&D and GHCN): 1950s to
  2000s equal to GeoSphere in every decade (3, 6, 3, 2, 2, 2) in both
  sources. 2010s and 2020s: not enough data in either source (ECA&D 3 and
  3 known years, GHCN 2 and 2), so these two decades cannot be checked.
  The check passes for every decade that can be checked.
- Cause found while checking: the ECA&D national series for Vienna
  (source 2164) ends in 2010; after that the blend holds only pieces from
  "Synoptical message from GTS" (source 911035), which mostly report snow
  days and contain impossible depths with quality flag 0 (75 cm on
  24 December 2011, 183, 177, 988, 840, 710 cm on other days).
- New rule: blend values from GTS synop sources (SOUID 900000 and above)
  form a separate source `ecad_gts`, last in the merge priority (after
  GHCN), and are listed in the cross check like any other source. On
  31 December they give 9 city-years in all (Minsk 5, Moscow, Saint
  Petersburg, Kyiv, Vienna 1 each).
- Disclosed, no rule change: the ECA&D blend for Brest (653) takes
  31 December from the Polish station Terespol (7.4 km from the centre of
  Brest, across the border) in 29 years from 1973 to 2025, and in every
  year after 2007. Allowed by the 25 km rule; reported in the article and
  compared with GHCN and HSDSD Brest.

## 2026-12-13, after the material review (reviews/01-material.md), before any share is computed
Replaces the paragraph "GHCN does not write zero" and the merge priority
above; everything else stays.

**Sources added (open, no registration).**
- LHMT (Lithuanian Hydrometeorological Service) API, station Vilniaus AMS,
  hourly `snowDepth` with explicit zeros, 31 December 2016-2025, value at
  06:00 UTC (CC BY-SA 4.0).
- IMS daily Northern Hemisphere snow and ice analysis (NSIDC G02156):
  snow cover yes/no for the grid cell containing the city centre, 4 km grid
  from 2004, 24 km grid 1997-2003. The file named 31 December is used
  (valid at 00 UTC of the date in the file name, user guide 1.4.1); the
  user guide also says that for v1.3 files the name is one day after the
  data date, so the file named 1 January is taken as well and the
  agreement of the two is reported. IMS is a yes/no cover map made by
  analysts from satellite imagery and other data, not a depth; it is
  compared with "white / not white", never merged.

**Origin of each source** (for the cross check):
- national archives: ECA&D non-GTS pieces, HSDSD, IMGW, LHMT. For former
  USSR stations ECA&D and HSDSD both come from the RIHMI archive (Obninsk),
  and ECA&D Warsaw and IMGW are the same IMGW series: agreement between
  them is a parsing check, not a confirmation.
- GTS synop: GHCN-Daily SNWD with source flag S, ECA&D GTS pieces
  (`ecad_gts`). Same origin as each other.
- GHCN values with source flag E are ECA&D copies (Vienna 1916-2010) and
  are dropped.
- models and maps: ERA5-Land, IMS.
Independent comparisons are national vs GTS, station vs ERA5-Land, station
vs IMS. The 10% disagreement flag applies to independent pairs only;
same-origin pairs are reported as parsing checks.

**Merge priority** for a city and year: ECA&D (non-GTS), HSDSD, IMGW,
LHMT; then GHCN (flag S); then `ecad_gts`. GHCN stands above `ecad_gts`
because GHCN applies quality control flags and the GTS pieces of ECA&D
carry impossible depths with flag 0 (Vienna).

**GHCN "missing = 0 cm" (rule B1).** A missing GHCN SNWD on 31 December of
year Y is read as 0 cm only if all of these hold:
1. the station reported TMAX, TMIN, TAVG or PRCP on that day without a
   quality flag, and SNWD for that day is absent, not flagged (a flagged
   SNWD makes the day unknown);
2. the station was sending the snow group in the neighbouring winters: at
   least 10 unflagged SNWD values in November(Y-1) to March(Y) and at least
   10 in November(Y+1) to March(Y+2); for Y = 2025, the two winters before
   instead (Nov 2023 - Mar 2024 and Nov 2024 - Mar 2025). The winter of Y
   itself is not used, so the condition does not depend on whether
   31 December Y had snow;
3. the station passes validation. Validation set: years where 1 and 2 hold
   and a national archive value exists for the same city. Confusion
   matrix GHCN-read (value >= 1 cm / value < 1 cm or inferred 0) against the
   national value (>= 1 cm / < 1 cm), reported in full. Pass: at least 20
   validation years, agreement >= 95%, and among national-white years at
   most 5% read as 0 by GHCN. Stations with a reference of their own
   are validated alone, not pooled by country.
4. Stations with no national value in their city (Grodno, Gomel, Mogilev,
   Vitebsk; Voronezh, Rostov-on-Don and Nizhny Novgorod use a national
   value from a station with a different index in the same city, which
   counts as their own reference): allowed only if every GHCN station of
   the same country that has a reference passes; such cities are marked
   "validated by country only" wherever they appear.
5. Out of sample: for 1997-2025, agreement with IMS is reported separately
   for inferred zeros and for explicit values. If, for a city, IMS shows
   snow on more than 20% of the inferred zeros, the city is flagged and
   the flag is reported next to its numbers.
A station that fails gets no inferred zeros; its city-periods without
other data are "not enough data".

**Moscow check, restated on the dates the sources use** (lenta.ru,
29 Dec 2025): 1 January 2018 without snow cover; 1 January 2008 2 cm,
2014 3 cm, 2016 3 cm. Our series give 1 January for Moscow for this
check only. The claim "New Year without snow only once in 90 years, 2017"
(Central UGMS via mentoday.ru, 1 Dec 2026) is compared with our 31 December
Moscow series as a quote, not as a pass/fail test.

**Vienna check, reworded.** The check validates parsing and station
choice, not independent data: ECA&D Vienna is the Austrian service's own
series and GHCN Vienna up to 2010 is a copy of it. GeoSphere counts snow
cover as at least 1 cm at 07:00; its 2020s figure covers 2020-2024.

**Site changes disclosed.** Riga: the ECA&D blend (446) takes 31 December
2019-2025 from RIGA LU (central urban site, about 4 km from the old one).
Brest: Terespol (see above). Both are within 25 km and are used; the
change of site is reported for these cities.

**ERA5-Land hour.** 06:00 local standard time (current offset): 05 UTC
Vienna and Warsaw; 04 UTC Kaliningrad, Kyiv, Vilnius, Riga, Tallinn;
03 UTC Minsk, the Belarusian oblast centres, Moscow, Saint Petersburg,
Voronezh, Rostov-on-Don, Nizhny Novgorod, Kazan; 01 UTC Yekaterinburg;
00 UTC Almaty and Astana. Values come in steps of 0.01 m, so ">= 1 cm"
means a model value of at least 0.01 m. ERA5-Land is known to overestimate
snow depth over Eurasia (Cheng et al. 2024); this is stated with its
results.

**Claims narrowed in advance.** A normal comparison is made only for
cities with at least 24 of 30 known years in both periods after these
rules; Grodno and Mogilev (GHCN files end 2004) are reported only as far
as their data go. The article says which cities meet the threshold.

## 2026-12-13, after round 2 of the material review, before any share is computed
Replaces condition 2 of the GHCN rule and fixes the IMS file choice.

**GHCN condition 2, applied to the whole GHCN year.** GTS-derived SNWD has
no zeros, so a count of SNWD values counts snow days, not transmission. The
condition is therefore applied to the GHCN value of 31 December as a whole:
if it fails, GHCN gives nothing for that 31 December, neither a depth nor
an inferred zero. Validation (condition 3) uses exactly the same sample.
- Primary threshold: at least 1 unflagged SNWD value in each of the two
  neighbouring winters (the weakest form, closest to "the station sent the
  snow group at all"; the winter of the year itself is still not used).
- Sensitivity: thresholds 10 and 30 values per neighbouring winter; the
  decade shares and the normal comparison are reported for all three, and a
  result that changes direction between thresholds is reported as not
  robust.
- The guard against a station that sends the snow group only on some snow
  days is condition 3 (per-station validation with at most 5% of
  national-white years read as 0) and condition 5 (IMS on inferred zeros).

**IMS.**
- The primary IMS value for 31 December is the file named 31 December:
  valid at 00 UTC on 31 December, the time closest to the morning station
  observation; its headers show it is the analysis of 30 December imagery
  (data log day 30 December). The file named 1 January (analysis of
  31 December, valid 00 UTC 1 January) is the sensitivity check.
- Files in which no cell has the value 2 (snow-free land) are not used:
  the two 1997 files are in the old unpacked form where snow-free land and
  sea are both 0, so a city could only read as snow or missing.
- 24 km grid: cell edges from the user guide, Table 5 (upper-left corner
  x = -12126597.0 m, y = 12126840.0 m, 23684.997 m cells). 4 km grid: upper
  left corner -12288000, 12288000 m, 4000 m cells.

## 2026-12-13, after round 3 of the material review, before any share is computed
**GHCN, one more clause (review item M6).** A missing SNWD on 31 December
of year Y is read as 0 cm only if the station also sent at least one
unflagged SNWD value in November(Y) to March(Y+1). A winter with no SNWD
at all is treated as a transmission gap and its 31 December is unknown;
the clause applies to validation and application alike (an explicit value
on 31 December already satisfies it). Cost, stated in the results: a
station-winter that truly had no snow from November to March is dropped
instead of being counted green; the city-years dropped by this clause are
listed with the results (about 17 before the merge, 5 where GHCN would
decide).

## 2026-12-13, after the GHCN validation, before any share is computed
Seen: `results/ghcn-validation.csv` only (confusion matrices against
national values). At threshold 1, two stations pass (Brest, Warsaw; also at
10 and, for Brest, at 30); every other station with a reference fails,
with 19% to 68% of national-white years missing in GHCN. Explicit GHCN
depths never show snow where the national value has none.
- Consequence made explicit: for a station that fails, a missing value is
  unknown, so GHCN would contribute only white years. Its explicit depths
  are therefore not used in the merged series either (they would push every
  share up); they stay in the cross check (GTS vs national) and in the
  Moscow check. Cities whose GHCN station is not validated get no GHCN
  values in the merge at all.
- Consequence for the question: for most former USSR cities the station
  series end where the national archives end (2005-2008 in ECA&D, 1995 in
  HSDSD; Kyiv and Vilnius earlier). For the years after that the article
  reports ERA5-Land and IMS as separate series, as planned, with their
  agreement with station data on the overlap years; they are not merged
  into station shares. Decades and normals without enough station years
  are "not enough data" in the station table.
- The silence of the GTS reports on snowy days is itself reported as a
  finding about open data (with the matrices).
- The same applies to the GTS pieces of ECA&D (`ecad_gts`, the same
  reports, mostly snow days; 9 city-years): not used in the merged series,
  kept in the cross check.

## 2026-12-13, RIHMI added (owner's decision), before any RIHMI value is read
- Source: RIHMI-WDC data set "Characteristics of snow cover at
  meteorological stations of Russia and the former USSR" (daily), through
  AISORI-M with a free account; stations in it: Saint Petersburg 26063,
  Nizhny Novgorod 27459, Kazan 27595, Moscow VDNKh 27612, Yekaterinburg
  28440, Voronezh 34123, Brest 33008 (Kaliningrad and Rostov-on-Don are not
  in the set). Data to October 2024, so 31 December to 2023.
- A value counts only if H is not 9999, Q1 is not 9, and the two quality
  flags are 0 (Q2 = 0: no suspicious jump; Q3 = 0: no snow reported at
  mean temperature above 5 C with positive minimum). Q1 = 1, 2 or 3 (no
  snow, snow only around the station, below 0.5 cm) is read as 0 cm. This
  mirrors the rules for ECA&D (quality 0 only) and HSDSD (quality 0 only).
- Origin: the RIHMI archive, the same as ECA&D's Russian series and HSDSD,
  so agreement with them is a parsing check. Brest in RIHMI is the
  Belarusian station (CIS exchange), so RIHMI Brest against ECA&D Brest
  after 2007 (Terespol, Poland) is an independent comparison.
- Merge priority in the national tier: ECA&D, HSDSD, RIHMI, IMGW, LHMT.

## 2026-12-13, after the cross-check of sources (post hoc, stated as such)
Seen before this rule: `results/crosscheck.csv`, `results/disagreements.csv`,
`results/normals.csv` and `results/era5land-normals.csv` (first run), the
Vienna and Moscow checks. This rule is therefore made after seeing shares
and is reported as a post hoc correction, with the run without it.

**What was found.** The ECA&D series for Nizhny Novgorod (STAID 3224,
SOUID 117022, RIHMI origin) reports 0 cm with quality flag 0 on every day
from 1 January 1977 through 2008 except a few winters, while RIHMI-WDC and
HSDSD for the same station report snow on 114-151 days of each of these
winters (7-48 cm on 31 December). Same origin, so the ECA&D copy carries a
defect that its quality control does not flag. Searching every national
series used here for the same pattern (a winter, November to March, with at
least 100 valid days and not one day with 1 cm or more), 1950-2025:
Nizhny Novgorod ECA&D (20 winters), Rostov-on-Don ECA&D (1992-1995, 2006,
2007), Warsaw ECA&D and IMGW (2019/20), Vienna ECA&D (2024/25).

**Zero-winter rule.** A 0 cm on 31 December from such a winter is used only
if IMS (file named 31 December) also shows no snow in the city's cell;
otherwise that value is unknown and the next national source in priority
order is used (for Nizhny Novgorod: RIHMI). ERA5-Land does not confirm or
refute (a model). Result: Warsaw 2019 and Vienna 2024 are kept (IMS green;
both winters are known as snowless); Nizhny Novgorod 20 winters go to RIHMI;
Rostov-on-Don 6 winters become unknown (no independent observation; IMS is
white in 2006 and 2007). Every case: `results/zero-winters.csv`.

**Sensitivity.** The station shares and normals are also computed without
this rule (`stations_without_zero_winter_rule` in `results/decades.csv` and
`results/normals.csv`, threshold 1). The rule changes the Nizhny Novgorod
1961-1990 share from 16/30 to 29/30; this is reported with the defect.
- Correction of a fact in the RIHMI note above (not a rule): the download
  holds 31 December through 2025 for six stations and through November
  2025 for Nizhny Novgorod; the set was updated after the October 2024
  remark on its page.

## 2026-12-13, after the science review (post hoc, stated as such)
Seen: everything in `results/` and the review `reviews/02-science.md`.
Item B2 showed that the zero-winter rule missed part of the Nizhny
Novgorod defect (31 December 1978 and 1995, ECA&D 0 cm against 27 and
31 cm in RIHMI and HSDSD) and Rostov-on-Don 2008 (61 valid days, all 0).
- **The original archive comes before its copy.** For a city-year whose
  ECA&D value is a RIHMI copy (former USSR city, SOUID 17xxx), the merge
  tries RIHMI, then HSDSD, then ECA&D. ECA&D pieces from other national
  services (Estonia, Latvia, Terespol, Vienna, Warsaw) keep their place.
- **Zero-winter test for partial winters:** the minimum is 60 valid days
  (about November and December, the part of a winter that leads to
  31 December) instead of 100. New cases: Rostov-on-Don 2008 (not used);
  Nizhny Novgorod 1995 and 2000 are now covered by the rule above.
- **Sensitivity for the threshold:** white = at least 2 cm, decade shares
  and normals, reported next to the 1 cm results (`stations_2cm`).
- **The run without corrections** (`stations_without_zero_winter_rule`)
  now leaves out both post hoc corrections: plain priority ECA&D first,
  no zero-winter test.
- **Not changed:** the LHMT reading at 06 UTC (Vilnius 2016-2025) stays as
  registered; its known dropouts (2018: 0 cm at 06 and 07 UTC between
  readings of 2 and 4 cm) are reported in the text instead of being fixed
  by a new rule.

## 2026-12-13, after the topic was closed: checks against what people said and indirect evidence (written before any comparison)
Seen before this section: everything in `results/` (the year × city table
included). This is an extra check, not a change of the counts: nothing from
it enters `results/merged.csv`, the decade shares or the normals.

**A. Published statements.** Every statement about snow on New Year's Eve
(or Christmas, where a service gives one) quoted in the card and
`SOURCES.md` is set against our series for the same place, date and years.
Match: the same years named, or a share within 10 points of ours over the
period the statement covers (if no period is given, the last 30 known
years and the whole record are both shown). A statement for a region or a
country is compared with the cities inside it and marked as such. Christmas
statements are checked on 24 December from the same raw station files
(threshold 1 cm), not on 31 December.

**B. Indirect evidence (photos, video, news).** Collected blind: the
the searches get no snow values from this topic. For a city and a year
(night 31 December to 1 January), evidence counts only if it is dated to
31 December or 1 January of that night, shows or describes the city itself,
and its link was opened. Each item is labelled `white` (snow on lawns,
roofs or roadsides), `green` (bare ground, no lying snow), `patchy`
(remnants) or `unclear`; a city-year takes a label only if its items do
not contradict each other (`patchy` plus `white` is `white`, plus `green`
is `green`; `white` plus `green` is `conflict`).
- **Calibration first.** Cities with a station value (Warsaw, Riga,
  Saint Petersburg, Vienna, Tallinn, Moscow, Brest, Vilnius) are searched
  the same blind way. Agreement of `white`/`green` labels with the station
  on these city-years is reported before anything is said about the cities
  without a station value. `patchy` is compared with both and reported apart.
- Where the station is missing (Minsk after 2007, Grodno, Gomel, Mogilev,
  Vitebsk, Kyiv, Kaliningrad, Rostov-on-Don, Almaty, Astana in recent
  years), indirect labels are set against ERA5-Land and IMS, and the share
  of years where each agrees with the indirect label is reported.
- Indirect evidence is a check only. It is quoted with its link, never
  converted into a depth and never merged into the series.

## 2026-12-13, Belarus from raw SYNOP reports (owner's request), before any count
Seen before this section: the rp5.ru archive for Gomel, Vitebsk, Mogilev and
Minsk (31 December only) and four raw reports in OGIMET (Grodno 2000, 2018,
2019; Minsk 2018). The rp5 table leaves the snow columns empty on 31 December
2018 in Minsk, while the raw report has 13 cm, so rp5 is not used; the raw
reports are. No share or count for any Belarusian city has been computed.

- **Source.** OGIMET archive of raw SYNOP reports (getsynop), 31 December,
  03 to 09 UTC, blocks 26 and 33. Stations: Grodno 26825, Vitebsk 26666,
  Mogilev 26863 (and 26862 if 26863 is silent; which one is the city
  station is checked from the station list first), Gomel 33041, Minsk 26850.
  Years 2000-2025.
- **Reading.** Section 3 group 4E'sss of the 06 UTC report (03, then 09 UTC
  if 06 has no snow or ground group): 001-996 cm as given; 997 (less than
  0.5 cm) is 0 cm; 998 (cover not continuous) is `patchy`, counted as not
  white (below 1 cm of continuous cover) and reported apart; 999 is
  unknown. Group 3Ejjj with E given and no group 4 is bare ground, 0 cm.
  Script: `src/ogimet_snow.py`.
- **The open question: a report without group 4.** The GHCN validation
  showed that GTS reports are silent on many snowy days. So a report with
  no group 3 or 4 is read in two ways, and the calibration below decides
  which one is used, before any Belarusian count:
  - rule S (silence is unknown): only group 4 and group 3 values count;
  - rule Z (silence is no snow): a 06 UTC report that exists and has a
    section 3 but no group 4 counts as 0 cm.
- **Calibration.** The same reading on stations of the same blocks with a
  national daily value for the same 31 December: Saint Petersburg 26063
  and Brest 33008 (RIHMI), Vilnius 26730 (LHMT, 2016-2025), Riga 26422 and
  Tallinn 26038 (ECA&D national pieces), Kyiv 33345 if any national value
  exists. Reported: agreement of white/not white where group 4 is present;
  and, for reports without group 4, how often the national value is below
  1 cm.
  - group 4 is accepted if it agrees with the national value in at least
    90% of the shared city-years (at least 20 of them);
  - rule Z is used only if, of at least 30 city-years without group 4,
    at least 95% have a national value below 1 cm; otherwise rule S.
- **Use.** The Belarusian SYNOP series is a separate station tier,
  `synop`, not merged with ERA5-Land or IMS; its agreement with both is
  reported on the same years. In the merged series it ranks after the
  national sources (Minsk keeps ECA&D where it exists). It enters
  decades only under the existing rule for enough known years.
- **What it can change.** The article's Belarus part (the four regional
  centres and Minsk after 2007), C13 and the station table; each changed
  number goes through CLAIMS and `src/text_numbers.py`. If calibration
  fails both ways, the result is reported as "open SYNOP reports do not
  answer this" with the numbers, and nothing else changes.

## 2026-12-13, raw SYNOP for the other cities with gaps (owner's request), before any count
Seen before this section: the Belarusian and calibration results above
(C41-C43); no report of the cities below has been read.
- Cities and years: Kyiv 33345, Kaliningrad 26702, Vilnius 26730, Riga
  26422 (blocks 26 and 33, already downloaded), Rostov on Don 34731,
  Almaty 36870, Astana 35188 (blocks 34, 35, 36); 31 December 2000-2025.
- Reading as for Belarus (`src/ogimet_snow.py`), rule S: a report without
  the snow group is unknown. The pooled calibration above (rule Z failed,
  41 of 45) is not redone per region; a silence rate for CIS stations
  alone (Saint Petersburg, Brest, Voronezh 34123 with RIHMI) is reported
  as context only, marked post hoc, and changes no rule.
- Group 4 is checked again on the new overlap (Voronezh against RIHMI;
  Almaty, Astana, Kaliningrad, Rostov on Don against ECA&D where the years
  overlap); it stays in use if the pooled agreement stays at 90% or more.
- Output: known white years per city, separate from the station table, as
  for Belarus. For Riga and Vilnius the reports fill only the years the
  table lacks (Riga 2009-2018, Vilnius 2000-2015).
- Note added after the download, before any count: Rostov on Don sends
  its reports as 34730, not 34731 (34731 gave no report in any year); 34730
  is used.

## 2026-12-13, Meteosat snow mask H SAF H10 (owner's request), before any file is read
Seen before this section: all station, model and photo results above. No
H10 file has been read.
- Product: EUMETSAT H SAF H10 (SN-OBS-1), the daily snow mask from
  Meteosat SEVIRI, a composite of the day's 15-minute scenes; free under
  CC-BY-4.0, ordered from the H SAF archive. Archive from April 2012, so
  the nights are 31 December 2012-2025 (H34, the same method on the full
  disk, only if H10 is missing for a year). It covers 25-75° N,
  25° W-45° E: the 16 European cities; Almaty and Astana are outside.
- Day read: 31 December. The pixel is the one holding the city point of
  `data/cities.csv` (the point used for ERA5-Land and IMS). Classes kept
  as the file gives them; snow → white, snow-free land → green, cloud,
  water, dark or no data → no answer. Sensitivity, reported beside it and
  not instead: the majority of the 3 × 3 pixels around the city point,
  counting only pixels that answer.
- Reported: the answer rate (city nights with snow or snow-free out of
  all); agreement with the station (white = 1 cm or more) where the
  station has a value; agreement with the photo labels; and, where
  neither exists, the same one-way counts as for ERA5-Land and IMS
  (satellite white with photos green, and the reverse).
- Decision rule: if H10 answers in fewer than 30% of the city nights, the
  result is one sentence, "on 31 December the Meteosat snow mask mostly
  sees cloud", with the rate. Otherwise its agreement is reported next to
  IMS. In both cases H10 is a check, never merged into the series, and no
  earlier number changes.
- Note added before any file was read: the H SAF order form gives H10
  from 24 November 2011 (not April 2012), so the night of 2011 is
  included; the form lists 31 December 2018 at 0 MB, so that night is
  expected to be missing and is reported as missing.

## 2026-12-14, more channels and snowfall on the day (owner's request), before any count
Seen before this section: everything above, including the open city
years 2000-2025 (no station value and no SYNOP answer; 104 in all:
Rostov on Don 20, Kaliningrad 13, Vienna 13, Grodno 12, Gomel 11,
Riga 8, Mogilev 7, Kyiv 6, Minsk 5, Vitebsk 5, Almaty, Nizhny Novgorod,
Vilnius 1 each). No value from the channels below has been read.

Snowfall on 31 December (owner's rule: a weak argument, never decisive).
- Source: NOAA GSOD daily flag "snow or ice pellets" and ISD present
  weather (ww 68-79, 83-88) for the main station, 31 December 00-21 UTC.
- Calibrated first on city nights with a station value: share of white
  mornings with and without snowfall that day. Also counted: nights with
  0 cm in the morning and snowfall later (the morning reading misses them,
  as at Saint Petersburg in 2024).
- Use: a flag beside the label. It never sets or changes a label, never
  enters a series and is not counted as evidence on its own.

NOAA ISD / GSOD snow depth.
- 31 December: GSOD SNDP and ISD snow-depth groups at 06 UTC (else the
  nearest report 03-09 UTC). No group = unknown (rule S above).
- Calibrated on city nights with a station value, 1973-2025; used to fill
  open city years only if agreement is 90% or more (the bar used for
  group 4). Filled years are shown apart from the station table.

National monthly climate reviews (Belhydromet, LVĢMC, LHMT, Ukrainian
Hydrometeorological Centre, Roshydromet, GeoSphere Austria).
- A statement counts only if it names the city or its station and fixes
  the end of December (31 December, 1 January, "at the end of the month"
  with a depth). A region-wide sentence without the city does not count.
- Type "service" (measured, not independent); calibrated where a station
  value exists; fills open years as service evidence, apart from the
  table.

Weather-forum posts (amateur daily notes).
- A post dated 31 December or 1 January before noon, in a thread for that
  city, stating depth or "no snow / all white". Labels and the city-year
  rule as for photos (white + green = conflict). Links only, no user
  names. Calibrated on city nights with a station value.

Geotagged photos (VK photos.search, Flickr API).
- Taken (EXIF time) 31 December 12:00 to 1 January 12:00 local time,
  within 5 km of the city point of `data/cities.csv`; up to 30 per city
  night, chosen at random; each rated white / green / patchy / unclear;
  a city-night label needs 3 rated photos and follows the photo rule.
- Calibrated on city nights with a station value before any open year is
  read. Links only, no names.

Night lights (VIIRS Black Marble, 2012-2025).
- City radiance on the night of 31 December, cloud-free per the product
  mask, divided by the city's median for cloud-free December nights.
  Threshold for "white" chosen on 2012-2018 nights with a station value
  and tested unchanged on 2019-2025; reported only if the test agreement
  is 80% or more. Never merged.

All channels: no earlier number changes; each result goes to CLAIMS before
any text uses it.

Flickr, amended by the owner on 2026-12-14 (lists collected, no photo rated).
- Flickr API keys are sold only with a paid account, so the lists come from
  the Flickr site search (5 km, geotagged, date taken from 31 December 12:00
  to 1 January). The site returns photos up to the end of 1 January, so the
  morning of 31 December is not searched. Owner's rule: any photo taken on
  31 December or 1 January counts, whatever the hour.
- The day must be known: only photos whose Flickr date granularity is 0
  (exact date and time) are kept. Photos dated by year, month or "circa"
  are dropped (256 of 1,550 listed).
- Up to the first 20 photos in Flickr's order per night (not a random
  draw, a deviation from the line above); a night is rated if 3 or more are
  kept.
- One blind rater labels every tile on contact sheets with neutral ids;
  calibration and open nights are shuffled into one set. Agreement with the
  station on calibration nights is reported first; open-year labels are
  reported only if `white`/`green` agreement there is at least 80%.
- With up to 20 photos a night the photo rule above (`white` plus `green` is
  `conflict`) is kept as the main label. Reported apart, never instead of
  it: the majority of `white` against `green` tiles (`patchy` and
  `unclear` left out, a tie is `conflict`). Written while the rater works,
  before any label is read.

Flickr, owner's rule of 2026-12-14, set AFTER the calibration result above
was seen (so it is exploratory and reported as such). Street photos in a
city centre often show cleared pavement while snow lies elsewhere, so a
night is `white` if 2 or more of its photos show lying snow; otherwise
`green` if 3 or more photos show bare ground. The owner then checks every
tile label by eye on a page that shows city, date, time and photo but not
the station value; the owner's changes replace the rater's labels and are
logged.

Flickr, owner's decision of 2026-12-14 after looking through the photos:
the channel is dropped. Photos dated 31 December or 1 January include
trees in blossom and many unrelated scenes, so the date taken that Flickr
shows cannot be trusted. The eye check was not finished and the rule of
2 snowy photos was not applied; the blind calibration above (C49) stands
as the record.

Note on H10 class codes, added 2026-12-14 before any city value was read.
The H10 files carry no attributes with class names, and the H10 Product
User Manual (SAF/HSAF/PUM-10) is no longer served by the H SAF site (404
at every address found). The codes were therefore identified from places
whose answer is known, over all 14 files: 255 fills every pixel outside
the Earth disk (LAT = 9000); 212 is every pixel north of 68° N (polar
night); 170 covers the Mediterranean and Black Sea; 85 covers the Sahara;
0 covers much of the Alps and eastern Turkey in most years and almost
never the Sahara (12 pixels in one year); 42 dominates days that were
overcast; 233 covers whole blocks in some files and is read as "not
processed". LAT and LON are degrees × 100. Rule as set above: 0 → white,
85 → green, every other code → no answer. The 2011 night has two files,
FMI and merged; the merged file is used, as for every other year.

## 2026-12-14, RIHMI-WDC data by letter (owner's request), before any value is read
Seen before this section: everything above. Only the file names and the
header line of the four files have been read.
- Source: RIHMI-WDC (VNIIGMI-MTsD), department of climatology, file sent
  by email on 2026-12-14 in answer to the owner's request: one row per
  31 December, columns station; year; month; day; snow depth; degree of
  cover; Q1; Q2; Q3 (the layout of the daily snow data set already read).
  Stations: Kaliningrad 26702, Minsk 26850, Kyiv 33345, Rostov-on-Don 34730.
  Each is the station of `data/stations.csv` for its city (for Rostov the
  GHCN station 34730, not HSDSD 34731). The letter says that Rostov had
  different stations at different times, so its series may have gaps.
- A value counts by the rule of "RIHMI added": H not 9999, Q1 not 9,
  Q2 = Q3 = 0; Q1 = 1, 2 or 3 is 0 cm. White = 1 cm or more.
- Where the city year already has a station value: agreement white/green
  is reported. The origin is the same RIHMI archive as ECA&D, HSDSD and
  GHCN for these stations, so this is a parsing check, not an independent
  one; disagreements are listed and the existing value stays.
- Open city years (the 104 without a station value and without a SYNOP
  answer, listed above): a value that counts answers the year. Reported as
  an addition next to the earlier results: how many of the 104 it answers,
  and white/green by city. The station series, merged tables and earlier
  numbers are not rebuilt; whether to fold these values into the series is
  the owner's decision, after this report.

## 2026-12-14, RIHMI letter folded into the series (owner's decision), before the rerun
Seen before this rule: the letter values and their summary (C51). The
owner decided to fold them into the station series.
- The letter values become a national source `rihmi_letter`, read by the
  rule of "RIHMI added", placed right after `rihmi` in the merge priority
  (ECA&D, HSDSD, RIHMI, RIHMI letter, IMGW, LHMT; for years whose ECA&D
  value is a RIHMI copy: RIHMI, RIHMI letter, HSDSD, ECA&D, IMGW, LHMT).
  So a letter value fills a year only where no earlier national source
  has one; where both exist the earlier value stays (168 of 170 agree).
- The zero-winter rule needs a whole winter of the same series; the letter
  has one day a year, so the rule cannot apply to it, and this is stated.
- The GHCN validation is rerun with the extra national years as reference.
  Every result, table and number of the text is recomputed; changes against
  the run before are listed in LOG and in the claims they touch. The run
  before stays in git history as the earlier version.
- Correction after the first rerun (stated as such): the order written
  above for RIHMI-copy years put the letter before HSDSD and ECA&D, which
  contradicts the next sentence (the letter only fills years with no
  earlier national value). The first rerun showed the effect: the letter
  replaced HSDSD and ECA&D values and turned Kyiv 1988 and Rostov 1954
  from 0 to 1 cm. The order is corrected to the stated intent: RIHMI,
  HSDSD, ECA&D, RIHMI letter, IMGW, LHMT.

## 2026-12-14, after the science review of the post-closing checks (post hoc, stated as such)
Seen before these lines: every number of the text and the review
`reviews/03-science.md`. None of them changes a rule above; they add
sensitivity runs and comparisons and say which earlier steps were post hoc.
- Post hoc steps, listed in the text with what changes without them: the
  original archive before its ECA&D copy; the zero-winter rule; the RIHMI
  letter folded into the series after its values were seen (owner's
  decision); the merge order corrected after the first rerun of the fold-in;
  the Rostov on Don check (C33), which had no section here before it was
  run; the silence rate near Belarus (C44); the Flickr rule of 2 snowy
  photos (C49).
- Sensitivity without the letter: the station series without the
  `rihmi_letter` rows (the letter only fills years no other source has, so
  this is the series as it stood before the fold-in), decades, normals and
  green runs, reported next to the 1 cm and 2 cm results.
- Photo labels against the SYNOP snow group: on city years where both exist,
  the white/green photo label is compared with the report. The report is a
  measurement and takes precedence over the photo label; the label
  comparisons with ERA5-Land and IMS are also given for the city years with
  neither a station value nor a SYNOP answer.
- Forum and service answers: an item counts only if it meets the rule of
  2026-12-14 as written (the morning or night of 31 December, a stated depth
  or "no snow / all white"; a review fixing the end of December). Nizhny
  Novgorod 2025 (an evening guess after a day of snowfall) and Kyiv 2017
  (cover gone by 27 December, inferred for the 31st) do not, and are listed
  apart. Nights labelled patchy are reported next to the white/green
  agreement.
- H10: the script reads every city inside the product area (20, not the 16
  written on 2026-12-13; Kazan and Yekaterinburg lie inside it). Codes 170
  and 212 are reported as "no answer (class not identified)": 170 appears
  at Minsk and Yekaterinburg, which are not on water, and 212 at 57-60° N,
  south of the polar night.
- Open city years 2000-2025 (no station value, no SYNOP answer): the list
  of 2026-12-14 sums to 103, not 104 as written above; the counts are
  recomputed by `src/text_numbers.py`.
- Correction of the forum line above (2026-12-14, after round 2 of the
  review): the paraphrase "the morning or night of 31 December" is
  withdrawn. The rule is the one written earlier on 2026-12-14, as written:
  a post dated 31 December or 1 January before noon, stating depth or "no
  snow / all white". Green answers from afternoon or evening posts meet it
  and are marked as such in C48.

## 2026-12-16, 1 January (owner's request), before any 1 January count
Request: the same counts on the morning of 1 January, first by our
criteria, then by Belhydromet's criteria, and a check that the two agree
with Belhydromet's published list for Minsk (S10, S11).

Seen before this section: every result for 31 December; the four Moscow
1 January values of the Moscow check (2008, 2014, 2016, 2018); the IMS
files named 1 January only as a pooled agreement figure for 31 December;
the Belhydromet pages S10 and S11 (list of years, odds, the 15 cm
statement) and the owner's project note that sets that list against our
31 December values for Minsk. No 1 January value of any other city, and no
1 January share, run or normal has been computed or seen.

**Year.** The night from 31 December Y to 1 January Y+1 keeps the name Y,
as before. A year in Belhydromet's list is the year of 1 January (S11), so
"2025" in the list is our night 2024.

### Part A. Our criteria, on 1 January
Everything in the sections above stays as written, with the date moved
from 31 December Y to 1 January Y+1:
- White = the station's daily value for 1 January of at least 1 cm (also
  10 and 30 cm, and the 2 cm sensitivity). Merge priority, origin groups,
  the original archive before its ECA&D copy, the zero-winter rule (winter
  from November Y, the winter that holds 1 January Y+1), the GHCN rule with
  its validation rerun on the 1 January sample, decades, normals, Holm,
  green runs: unchanged.
- IMS: the file named 1 January (valid 00 UTC on 1 January) takes the role
  the file named 31 December had, in the zero-winter rule and in the model
  check; the file named 2 January is the sensitivity check (downloaded for
  this).
- ERA5-Land: 1 January at 06:00 local standard time (downloaded for this).
- LHMT Vilnius: 1 January at 06 UTC, 2017-2026 (downloaded for this).
- RIHMI letter: holds 31 December only, so it gives nothing on 1 January.
  The city years it filled (Minsk, Kaliningrad, Kyiv, Rostov on Don) are
  unknown on 1 January unless another source has them. Stated with the
  results.
- SYNOP (OGIMET): the reports of 1 January 03-09 UTC, 2001-2026, the same
  stations, reading (rule S, silence is unknown), group 4 acceptance test
  (at least 90% agreement with national values on at least 20 city years)
  and separate tier as for 31 December. If group 4 fails the test on
  1 January, the tier is not used.
- Not redone for 1 January: photos, forums, service reviews, H10, ISD and
  GSOD, night lights, the people check except Moscow and Belhydromet. No
  new figures (the request says so).

**Comparison of the two mornings**, threshold 1 and 10, station series:
- per city, on years where both mornings are known from the station
  series: white on 31 December and green on 1 January (snow gone
  overnight), green and then white (snow fell), and the depth change;
- the shares by decade and the two normals on both dates, side by side;
  the 31 December series is also shown without the letter rows, so both
  dates rest on the same sources;
- a conclusion of the article counts as changed if, on 1 January, a normal
  difference changes sign or its Newcombe interval moves to include or
  exclude 0, a city moves between "always white", "mostly white" and
  "often green" as the article groups them, or the Brest longest green run
  changes its length or years. Every such change is listed; nothing else
  is called a change.

### Part B. Belhydromet's criteria, on 1 January
Definition (S10, S11): a New Year without snow is a 1 January on which
"снежный покров вовсе отсутствовал", the snow cover was absent altogether.
So patches, traces and depths below 0.5 cm count as snow. Belhydromet
names no station and no observation time; we take Minsk 26850 (the city's
main station, ours) and the same morning value as in Part A. Reading:
- RIHMI daily (also the letter format): absent if Q1 = 1 (no snow, the
  degree of cover is then 0); Q1 = 2 (snow only around the station) or 3
  (below 0.5 cm), or H of 1 cm or more, is snow. Quality rule as before.
- HSDSD: absent if SD = 0 with SDC 1 or 2 or blank, and the state of cover
  is 0% (SCP 0 with SCC 0 or 2, SCQ 0). SDC 3 (no snow at the site, snow
  around) and 4 (below 0.5 cm), or any cover above 0%, is snow. If the
  state of cover is not valid (SCQ not 0), the site value alone decides and
  the year is marked.
- ECA&D: depth only, so 0 cm cannot tell "absent" from traces. Read as
  absent and marked "depth only"; the comparison is also shown with these
  years as unknown.
- SYNOP: absent if the morning report has group 3 (ground without snow)
  and no group 4; group 4 with 997 or 998, or a depth, is snow; silence is
  unknown.
- ERA5-Land (0.00 m = absent) and IMS (no snow in the cell = absent):
  shown beside the station reading, never deciding.
Source order for Minsk: HSDSD and RIHMI (they carry the cover state), then
ECA&D, then SYNOP.

**Check against the list.** Minsk, 1 January 1975-2025 (S11 says "the
last 50 years"; S10's list, which ends in 2018, also says that 1 January
2019, 2020 and 2021 had snow). For every year: Belhydromet absent or
present, our reading by Part B, the source, and the Part A value.
Reported: years that agree, years that disagree (each with every source
value we hold for that day), and years we cannot read. No rule is changed
after this comparison; if a disagreement points to an error of ours, it is
reported as a post hoc finding with the run before it.
Also set against Part B on 1 January, as quotes and not as tests:
- "about once in 4 years more than 15 cm in Minsk, not since 2012" (S11;
  "once in 3-4 years" in S10): our 1 January depths above 15 cm, over the
  known years;
- "once in 4-5 years in the centre, once in 8 in the north, every second
  year in the far south-west" (S11): Minsk (centre), Vitebsk (north),
  Brest (south-west), marked as region statements read through one city.

Outputs: `results/jan1/` with the same file names as `results/`, plus
`results/jan1/dec31-vs-jan1.csv`, `results/jan1/belhydromet-minsk.csv` and
`results/jan1/belhydromet-quotes.csv`. Scripts take the date from one
switch, so the 31 December results are rebuilt unchanged by the same code
(checked: byte for byte equal to the files in git).
- Note added before any 1 January value is read: "as the article groups
  them" is applied as: always white = every known year white; mostly
  white = at least 2/3 of known years; often green = below 2/3. Threshold
  1, the whole record of each city. The same grouping is shown for both
  mornings; the Warsaw run (stated next to Brest in the article) is
  compared as well.
- Correction after the first 1 January run (stated as such): the
  section above says "also 10 and 30 cm". That was a misreading of
  `src/merge.py`: there 1, 10 and 30 are the GHCN neighbouring-winter
  condition, not depths, and the article has no 10 or 30 cm series. The
  first comparison therefore printed the GHCN sensitivity twice. Now the
  primary series (GHCN condition 1) is read at depths of 1 cm, 2 cm (the
  existing sensitivity) and 10 cm (the owner's "enough for a sledge"),
  on both mornings, by the same decade and normal functions
  (`src/jan1_compare.py`, `results/jan1/depth-thresholds.csv`). Nothing
  else changed.

## 2026-12-17, 1 January: the other channels, and nights when the snow was gone by morning (owner's request), before any count
Request: on 1 January, check every other channel the way it was done for
31 December, and add a section on nights when there was snow on the
morning of 31 December and none on the morning of 1 January.

Seen before this section: every 1 January result in `results/jan1/`
(Part A, Part B, SYNOP), including `dec31-vs-jan1.csv`, which lists the
city years with snow gone overnight (17 at 1 cm) and with snow arriving
overnight (42); the Minsk daily values of 20 December 1984 to 10 January
1985 (HSDSD and ECA&D). Not seen: any 1 January comparison of the photo
and news labels, forums, service reviews, people's statements or ISD/GSOD;
any day other than 31 December and 1 January for the gone-overnight
cases; any temperature or weather of those nights.

### C. Other channels on 1 January
Each channel keeps the rules written for 31 December above, with the
morning moved to 1 January; nothing enters the series, no earlier number
changes, and calibration comes before any open year is read.
- **Photos, video and news of the New Year night** (`data/indirect-items.csv`,
  collected blind on 13 December, nothing new searched). Main: the same
  city-year labels, now set against the 1 January station value
  (calibration), then against ERA5-Land and IMS of 1 January where the
  station has no value, and against SYNOP of 1 January. Sensitivity,
  beside it: labels rebuilt by the same rule from the items whose scene
  time starts with "01.01" only.
- **Weather forums and service reviews** (`data/forum-review-items.csv`,
  nothing new searched): items posted on 1 January (forum rule: before
  noon) are set against 1 January; items of 31 December are not used for
  1 January. If none is left, one sentence says so.
- **People's statements** (`results/people-check.csv`): statements that
  name 1 January are tested on 1 January (Moscow and Belhydromet are
  done); statements about "New Year" with no date are shown on both
  mornings by the rule of 13 December.
- **NOAA ISD/GSOD**: fetched again on the server for 1 January (and the
  hours of the night from 31 December 06 UTC to 1 January 09 UTC, for D
  below). Depth at 06 UTC 1 January (else the nearest report 03-09 UTC),
  no group = unknown, calibrated on 1 January station values; fills open
  1 January years only at 90% agreement or more, shown apart.
- **Not done**, with the reason stated in the text: Flickr (dropped by
  the owner on 14 December), VK photos (no access), night lights (not done
  for 31 December either), rp5 (loses values), new blind searches (the
  items already collected cover the whole night). H10 needs a new order of
  1 January files; only if the owner asks.

### D. Nights when the snow was gone by morning
Series: the primary station series (GHCN condition 1), the same as Part A.
- **Gone overnight**: white (1 cm or more) on 31 December and green on
  1 January, both known. Also at 10 cm ("the sledge snow went"). The
  reverse, green then white ("snow arrived overnight"), is listed the same
  way for balance.
- **One-night snow**, a subset: also below 1 cm on 30 December in the
  same source, so the snow came for New Year's Eve and was gone by
  morning.
- For every gone-overnight case, shown and not deciding on its own:
  the daily values of the same source from 29 December to 2 January;
  every other station source of the city on both mornings; SYNOP group 4
  on both mornings (2000 on); IMS files named 31 December, 1 January and
  2 January (1997 on); ERA5-Land on both mornings; the weather of the
  night from GHCN (TMAX, TMIN, PRCP on 31 December and 1 January) and,
  where ISD has it, the hourly temperature and present weather (rain,
  drizzle, snow) from 31 December 06 UTC to 1 January 09 UTC; the other
  cities with snow gone the same night.
- Verdict per case:
  - **confirmed**: at least one other measured source (another station
    source of the city, SYNOP group 4) shows snow on 31 December and none
    on 1 January, and no measured source shows 1 cm or more on 1 January;
  - **doubtful**: a measured source other than the series shows 1 cm or
    more on the morning of 1 January, or the same source is white again on
    2 January with no snowfall recorded on 1 January (a single odd
    reading);
  - **series only**: nothing else measured on those mornings.
  ERA5-Land and IMS are shown but do not decide, since both were found to
  overstate snow against photos and news (C38).
- A **thaw** mark (explaining, not deciding): TMAX above 0 °C on 31
  December or 1 January, or liquid precipitation reported in the night.
- Outputs: `results/jan1/snow-gone-overnight.csv`,
  `results/jan1/snow-arrived-overnight.csv`; the counts by city and the
  verdicts go to CLAIMS before any text uses them.

## 2026-12-17, RIHMI-WDC data by letter for 1 January, before any value is read
Request: the owner's letter of 17 December (1 January, same format, for
Kaliningrad 26702 and Rostov-on-Don 34730 1951-2026, Minsk 26850 and Kyiv
33345 1951-1992). The centre answered on 17 December with a zip file.
Seen before this section: the text of the answer, which says that by the
archive Minsk had 16 cm on 1 January 1985; the name and size of the
attachment. Not seen: any value in the attachment.
- The values are read by the rules of the two sections of 2026-12-14
  above, with the date moved to 1 January: a row of 1 January Y+1 belongs
  to the night Y. If the file layout differs from the 31 December one, the
  difference is written here before any value is used.
- Overlap with a 1 January station value from another source: white/green
  agreement reported as a parsing check (same archive); the existing value
  stays.
- Fold-in: the owner decided on 14 December that the letter values are part
  of the series; the same holds for 1 January, decided now, before the
  values are seen. `rihmi_letter` takes the same place in the merge
  priority, so it only fills years with no earlier national value. The
  zero-winter rule does not apply to it (one day a year).
- Everything of the 1 January runs is rebuilt (Part A, Part B, C, D and
  the text numbers), and the 1 January series without the letter rows is
  shown beside it, as for 31 December. Changes against the run before are
  listed in LOG and in the claims they touch.
- Part B (Belhydromet) reads the letter by the RIHMI daily rule already
  written there (Q1 = 1 absent; Q1 = 2 or 3, or H of 1 cm or more, snow).
  The order for Minsk stays HSDSD and RIHMI first; the letter is the RIHMI
  original and is listed beside them for 1985 and any other year where it
  differs.
- The centre's statement on 1 January 1985 (16 cm by the archive) is
  reported as a fact from the original archive; it does not change
  Belhydromet's list, which stays as published.

## 2026-12-17, after the science review of the 1 January addition (post hoc, stated as such)
Seen before these lines: every 1 January result and `reviews/04-science-jan1.md`.
- Thaw mark: the code also counted an ISD night temperature above 0 °C,
  which section D does not list. Dropped from the code to match the rule;
  no count changed. A column without TMAX of 1 January is added, since that
  maximum can fall after the morning reading.
- Base rate: the same thaw mark over every city year with both mornings
  known (`results/jan1/thaw-base-rate.csv`), shown next to the departures.
- Arrivals get a verdict too: "doubtful" when another measured record (a
  station source other than the one in the series, or SYNOP group 4)
  already has the threshold on 31 December. Departures keep their rule.
- The 30 cm depth named in the section of 16 December was the misreading
  corrected there (1, 10, 30 are GHCN conditions); only 10 cm was asked
  for (a sledge), so 30 cm is not computed. All depth and morning readings
  of the normals (1, 2, 10 cm on 2 mornings) are exploratory; Holm is
  applied within each depth and morning only.
