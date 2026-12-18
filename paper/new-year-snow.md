# Is snow on New Year's Eve getting rarer? 22 cities and 76 winters of station data

Warsaw and Brest had no snow on the ground on 31 December for 7 years in a
row, from 2018 to 2024 [C08][out: src/analyze.py → results/green-runs.csv].
Neither city had a run that long since 1950 and in 2025 both were white
again. Green New Year's Eves were
nothing new there, though. In the 1950s Warsaw already had 6 green ones
out of 9 known and Brest 4 out of 9 [C23][out: src/analyze.py →
results/table-decades-stations.md]. In Kazan, Yekaterinburg and Nizhny
Novgorod the morning of 31 December was white in every year with a record [C03][out: src/text_numbers.py → results/text-numbers.csv]. So was
Astana, whose series ends in 2005 [C03][out: src/text_numbers.py →
results/text-numbers.csv].

![Snow on the ground on 31 December, city by city, 1950-2025](figures/fig1-city-years.png)

*Figure 1. Snow on the ground on the morning of 31 December at each
city's main station, 1950-2025. Blue: at least 1 cm (white). Orange:
less (green). Grey: no value. The percentage is the share of white years
among the known ones [C29][out: src/text_numbers.py →
results/text-numbers.csv]. 4 of the 6 Belarusian cities have no
station series and are left out. Kaliningrad 1987-1998 (8 years) and 2009-2025 and
Rostov on Don 2006 and 2011-2025 come from values the RIHMI archive sent on request [C51][C53][out:
src/rihmi_letter.py → results/rihmi-letter.csv]. Drawn by
`src/figures.py` from `results/merged.csv`.*

## What I counted

The question is narrow on purpose. On the morning of 31 December, was
there at least 1 cm of snow on the ground at the city's main weather
station? A year with such a morning is a white New Year's Eve. A year
without it is a green one. The year is named by 31 December, so the night
of 2017/18 is 2017. A city year is one city in one year, and a known year
is one with a station value. GeoSphere Austria uses the same 1 cm rule for a white
Christmas in Vienna, on the morning of 24 December [C21][S01].

I picked 21 cities:

- Belarus: Minsk, Brest, Grodno, Gomel, Mogilev, Vitebsk;
- Russia: Moscow, Saint Petersburg, Voronezh, Rostov on Don, Nizhny
  Novgorod, Kaliningrad, Kazan, Yekaterinburg;
- Ukraine, the Baltic states and Poland: Kyiv, Vilnius, Riga, Tallinn,
  Warsaw;
- Kazakhstan: Almaty, Astana.

Vienna is the 22nd. GeoSphere has published its count by decade, so it
tells me whether I read the station data the way the national service
does.

Every source of daily snow depth I could find went in. All but one are open:

- the European Climate Assessment and Dataset blend (ECA&D);
- the historical Soviet daily snow depth set (HSDSD, to 1995) from NSIDC,
  the US National Snow and Ice Data Center;
- the daily snow cover archive of the Russian hydrometeorological data
  centre in Obninsk (RIHMI), which has Brest plus 6 of the Russian
  cities (all but Kaliningrad and Rostov on Don);
- the 31 December values that the same centre sent on request in
  December 2026 for 4 stations (Kaliningrad and Rostov on Don to 2025,
  Minsk and Kyiv to 1991), the one source that is not open; the centre
  allowed me to publish the values. I added
  them after the topic was closed and after I had seen them. They fill
  Kaliningrad and Rostov on Don up to 2025;
- the Polish weather service IMGW for Warsaw and the Lithuanian service
  LHMT for Vilnius;
- the GHCN Daily archive from NOAA, the US weather agency, which for this
  region comes mostly from the routine reports weather stations send
  abroad several times a day (the GTS network);
- ERA5-Land, a weather model run over past decades (a reanalysis), at
  each city's coordinates;
- the daily snow map of the US Interactive Multisensor Snow and Ice
  Mapping System (IMS), drawn from satellite images, from 1997 on;
- for Belarus and 7 other cities with gaps, the raw weather reports of
  31 December 2000-2025 as OGIMET, a public archive of weather reports,
  keeps them, added after the
  topic was closed.

I merged the station sources into one series per city. The model, the
satellite map and the raw reports stayed apart and I only compared them with the stations. I wrote
the rules down before computing the first share. 4 steps came after I had
seen results: 2 rules for faulty copies of the archive, the values sent
by letter and a check of the Rostov on Don copy, which changes no number. Each is described below with what
changes without it. The checks made after the topic was first closed, and
the morning of 1 January with its own rules, are marked as such where
they appear.

## 2 checks

For Vienna on 24 December I counted the white Christmases by decade. In
each of the 6 decades from the 1950s to the 2000s my count equals
GeoSphere's [C14][out: src/analyze.py → results/vienna-check.csv][S01]. For Moscow, a news report gave the depth of a few years on 1 January, not
31 December, so I checked that date: 2 cm on 1 January
2008, 3 cm in 2014 and 2016, none in 2018 [S02]. The station archive has
the same 4 numbers [C15][out: src/analyze.py →
results/moscow-check.csv]. Neither check says whether the stations measured correctly.

## The cold east: white almost every year

Kazan has a value for 75 of the 76 winters from 1950 to 2025. All 75 were
white. Yekaterinburg has all 76 and Nizhny Novgorod 75, all white
[C03][out: src/text_numbers.py → results/text-numbers.csv]. The depth did
not shrink either. In Kazan the median depth on 31 December stayed between
16 and 31.5 cm in every decade [C26][out: src/analyze.py →
results/decades.csv].

Moscow's weather service speaks of a single snowless New Year in 90 years,
in 2017 [C19][S03]. In the 74 years with a value, the station has 2 green
ones: 2017 and 1951 [C04][out: src/text_numbers.py →
results/text-numbers.csv]. On 31 December 1951 nobody measured the depth.
The Obninsk archive only notes that half the ground or less around the
station was white [C04][S09][out: src/fetch_rihmi.py → data/raw/rihmi/].
The ECA&D copy of the series turned that into 0 cm. With no depth in the
original to prefer, the table keeps the ECA&D 0 cm and counts 1951 as green. 2017 is the one year with bare ground.

## The west and the south

Over all their known years, Vienna was white on 31 December in 32% of
them, Rostov on Don in 39%, Warsaw in 44% and Brest in 52% [C29][out:
src/text_numbers.py → results/text-numbers.csv]. Green New Year's Eves were common there in the 1950s as well.
Warsaw had 3 white New Year's Eves out of 9 known in that decade and
Vienna 1 out of 10. Rostov on Don lies as far east as
Voronezh and is one of the greenest cities here.

The fair test of change compares the 2 standard climate periods,
1961-1990 and 1991-2020. Only 10 cities have at least 24 known years in each: Brest, Kaliningrad,
Kazan, Moscow, Nizhny Novgorod, Saint Petersburg, Tallinn, Voronezh, Warsaw and
Yekaterinburg [C05][out: src/analyze.py → results/normals.csv]. In 7 of them the
share of white New Year's Eves fell. Kazan, Nizhny Novgorod and Yekaterinburg were white every year in both
periods, so at a 1 cm threshold they had no room to show a fall or a rise
[C05][out: src/text_numbers.py → results/text-numbers.csv]. The largest
drops:

| City | 1961-1990 | 1991-2020 | Change (95% interval) |
|---|---|---|---|
| Kaliningrad | 18 of 29 | 11 of 30 | -25 points (-47 to -0.03) |
| Tallinn | 21 of 30 | 15 of 30 | -20 points (-41 to +5) |
| Saint Petersburg | 27 of 30 | 22 of 30 | -17 points (-36 to +3) |
| Warsaw | 17 of 30 | 12 of 30 | -17 points (-39 to +8) |

[C06][C07][out: src/text_numbers.py → results/text-numbers.csv]

![Change in the share of white years, 1961-1990 to 1991-2020](figures/fig2-normals.png)

*Figure 2. Change in the share of white New Year's Eves from 1961-1990 to
1991-2020 in the 10 cities with at least 24 known years in each period.
The dot is the change, the line its 95% interval; the labels give white
years of known years in each period [C05][out: src/analyze.py →
results/normals.csv]. Drawn by `src/figures.py`.*

A point here is a percentage point. The range in brackets is a 95%
interval: given 30 years per period, the true change is likely inside it.
In years, these drops are 5 to 7 fewer white New Year's Eves out of 30. In Moscow
the drop is the single year 2017. In Brest and Voronezh it is 2 years. Kaliningrad's interval
stops just short of zero, but the exact test gives p = 0.07 for it, and
testing 10 cities at once makes such a result likely by luck. After
allowing for that (Holm's method), p is 0.70. The interval and the test
are different methods and disagree slightly at the edge. Every other interval reaches zero. So no
city's change is clear of chance [C05][out: src/analyze.py →
results/normals.csv]. Kaliningrad is in the table only because of the
values sent by letter. Without them it has 14 known years in 1991-2020,
too few to compare, and the other 9 cities keep the same numbers
[C53][out: src/analyze.py → results/normals.csv]. With a 2 cm threshold every direction stays the same. Warsaw then falls
from 15 to 7 white years of 30 and Saint Petersburg from 27 to 20. For these 2 and Kaliningrad the interval does not reach zero. After
allowing for 10 tests none of the 3 changes holds [C25][out:
src/text_numbers.py → results/text-numbers.csv].

The run of 7 green years in Warsaw and Brest is the most visible thing in
recent data and a coin toss produces such runs often enough. With
Warsaw's odds, a run that long turns up somewhere in 75 years with a
chance of 43%, with Brest's odds 20% (75 known years each). Vienna had its own run of 7 from
1986 to 1992, and Kaliningrad the longest of all, 8 green years from 1987
to 1994, a run its odds produce with a chance of 20% [C28][out:
src/analyze.py → results/green-runs.csv]. 6 of those 8 years come from
the letter. Without it Kaliningrad's longest run is 3 years, 1954-1956
[C53][out: src/analyze.py → results/green-runs-without-letter.csv].

Here is the whole table by decade, white years over years with a value:

| City | 1950s | 1960s | 1970s | 1980s | 1990s | 2000s | 2010s | 2020-25 |
|---|---|---|---|---|---|---|---|---|
| Kazan | 10/10 | 10/10 | 9/9 | 10/10 | 10/10 | 10/10 | 10/10 | 6/6 |
| Yekaterinburg | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 6/6 |
| Nizhny Novgorod | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 5/5 |
| Moscow | 8/9 | 10/10 | 9/9 | 10/10 | 10/10 | 10/10 | 9/10 | 6/6 |
| Astana | 9/9 | 10/10 | 10/10 | 10/10 | (6/6) | (5/5) | . | . |
| Almaty | 10/10 | 8/10 | 10/10 | 9/10 | (6/6) | (5/5) | . | . |
| Voronezh | 9/10 | 8/10 | 10/10 | 7/10 | 10/10 | 8/10 | 6/10 | 5/6 |
| Saint Petersburg | 9/10 | 9/10 | 8/10 | 9/10 | 8/10 | 8/10 | 6/10 | 5/6 |
| Minsk | 9/10 | 10/10 | 6/8 | 8/9 | (4/4) | 5/8 | . | . |
| Kyiv | 8/10 | 9/9 | 7/9 | 5/8 | (2/3) | . | . | . |
| Tallinn | 9/10 | 8/10 | 6/10 | 7/10 | 5/10 | 6/10 | 4/10 | 4/6 |
| Vilnius | 8/10 | 10/10 | 7/10 | 5/9 | (4/4) | . | (0/4) | 2/6 |
| Riga | 5/10 | 9/10 | 6/10 | 5/10 | 7/10 | 5/9 | (0/1) | 2/6 |
| Kaliningrad | 5/10 | 7/9 | 6/10 | 5/10 | 3/10 | 5/10 | 3/10 | 1/6 |
| Brest | 5/9 | 9/10 | 5/10 | 4/10 | 6/10 | 5/10 | 4/10 | 1/6 |
| Warsaw | 3/9 | 7/10 | 5/10 | 5/10 | 4/10 | 4/10 | 4/10 | 1/6 |
| Rostov on Don | 5/10 | 4/10 | (1/5) | 4/8 | (1/4) | 2/7 | 4/9 | 2/6 |
| Vienna | 1/10 | 8/10 | 2/10 | 3/10 | 4/10 | 2/10 | (0/1) | (0/2) |

Brackets mean fewer than 7 years with a value in a decade (4 in
2020-2025), too few for a share. A dot means no station value. Grodno, Gomel,
Mogilev and Vitebsk have no row because they have no national station
series. What their raw reports show from 2000 on is in the next section [C23][out:
src/analyze.py → results/table-decades-stations.md].

The gaps are probably not random. The copies of the Obninsk archive
(ECA&D and NSIDC) lack 8 Kaliningrad years between 1987 and 1998, and
all 8 turned out green when the letter filled them [C53][out:
results/merged.csv]. If other copies also drop snowless days more often
than snowy ones, the cells with gaps lean white.

Some cells come from a different place or instrument. ECA&D fills 29 of
the Brest years from Terespol, the Polish station across the border. In
the 24 of them where the Belarusian station also has a value, the 2 agree
every time [C24][out: src/text_numbers.py → results/text-numbers.csv]. Riga from 2019
is a station in the city centre, about 4 km from the old one. Vilnius from
2016 is an automatic sensor read at 06:00 UTC. On 31 December 2018 it showed 0 cm at 06:00 and 07:00. In the hours
around them it showed 2 to 4 cm, so that year may be green by accident [C30][out: src/fetch.py →
data/raw/lhmt/; data/stations.csv]. Rostov on Don changed stations over
time, as the Obninsk centre warned. All its values from 2011 on come from
the letter, under a different station number from the NSIDC set [C33][out:
src/rihmi_letter.py → results/rihmi-letter.csv].

## Where the stations go quiet

For 4 cities the open station series end early: Kyiv in 1992, Almaty
and Astana in 2005, Minsk in 2007 [C23][out: src/text_numbers.py →
results/text-numbers.csv]. Kaliningrad and Rostov on Don had the same gap until
the Obninsk centre sent their 31 December values up to 2025 on request.
These values fill only years that no other source has. My first merge
put them ahead of the other sources and changed 2 years, Kyiv 1988 and
Rostov 1954, from 0 to 1 cm. Correcting the order restored the earlier
0 cm in both [C51].
Rostov still lacks 17 years: 1970-1972, 1975-1976, 1988-1995 and
2007-2010. For the last 2 stretches the letter says the station made no
observation [C23][C51][out: src/text_numbers.py → results/text-numbers.csv]. For the 4 Belarusian regional centres (Grodno, Gomel,
Mogilev, Vitebsk) I found no national series at all [C13][out:
src/merge.py → results/merged.csv].

I expected GHCN to fill the gap, since its files for most of these cities
run into recent years. It did not. GHCN often has no depth on a day with snow.
I held the GHCN files of
17 stations against the national archives year by year. Only Brest and
Warsaw passed [C01][out: src/merge.py → results/ghcn-validation.csv]. 14 of the failing stations had a white year to compare. GHCN has no
value for 6% to 68% of their white New Year's Eves [C02][out: src/merge.py →
results/ghcn-validation.csv]. So a gap in GHCN cannot be read as "no
snow" and I did not use it that way. Even for Brest and Warsaw, GHCN had no year
that the national series lacked, so no GHCN value entered the tables [C31][out: src/merge.py → results/merged.csv].

The reports themselves keep more than GHCN does. The OGIMET archive
stores them as sent, and in the report of 06:00 UTC a station in this
region gives the snow depth in a group of its own. I read that group for
31 December 2000-2025. At 5 nearby stations with a national archive
(Saint Petersburg, Brest, Vilnius, Riga, Tallinn) it agrees with the
archive in 49 of 51 city years [C41][out: src/ogimet_calibrate.py →
results/ogimet-calibration.csv]. GHCN has a depth for only 4 of the 11
New Year's Eves on which the Grodno report had snow, and for 3 of 12 in
Mogilev [C43][out: src/text_numbers.py → results/text-numbers.csv]. So
the reports have the values and GHCN loses them.

A report without the snow group is harder to read. At the same 5
stations the national value was below 1 cm in 41 of 45 such cases. I had
set 95% in advance as the bar for reading silence as bare ground, and all
4 misses were in the Baltic states (Tallinn 2023 and 2025, Riga 2000,
Vilnius 2025). So a silent report counts as unknown [C41][out:
src/text_numbers.py → results/text-numbers.csv].

That gives the Belarusian regional centres a station record of their
white years. From 2000 to 2025 the reports show
snow on New Year's morning 20 times in Vitebsk, 17 in Mogilev, 13 in
Gomel and 11 in Grodno. Bare ground or patchy snow, neither counted as
white, is reported 1 to 3 times per city. The other years are silent: 5
in Vitebsk, 7 in Mogilev and Grodno, 11 in Gomel. Grodno has also sent no
reports under its number since 2021, 5 more years. Minsk, whose station series ends in 2007, was white in 13 of
the 18 years after that [C42][out: src/belarus_synop.py →
results/belarus-synop.csv]. I give counts only. At the 5
stations used for the check above most silent years were green, so a share over the
years the reports decide would come out too white.
At 3 stations with an Obninsk archive (Saint Petersburg, Brest,
Voronezh), silence also mostly meant bare ground, though not every time:
24 of 26 silent reports had less than 1 cm at the station, a count I made after
the fact. One of the 2 others was Voronezh in 2001, silent with 42 cm on
the ground [C44][out: src/synop_cities.py → results/synop-overlap.csv].

The same reports fill some of the other gaps. On 35 more city years with
a station value (Voronezh, Almaty, Astana, Kaliningrad, Rostov on Don,
counted before the Obninsk values for the last 2 arrived) the
snow group agreed with the station every time [C44][out:
src/synop_cities.py → results/synop-overlap.csv]. Astana reported snow on
all 21 New Year's mornings its station series lacks, 2000 and 2006-2025.
Almaty did so in 19 of the same 21. In 2000 it reported patches and in
2006 it was silent. Vilnius fills its gap of 2000-2015 with 13 white
years, 2 green and 1 silent. Kyiv has no station value after 1992. Its
reports give 12 white years from 2000 to 2025, 8 green or patchy and 6
silent, and 4 of the 5 New Year's mornings of 2020-2024 were green
[C45][out: src/synop_cities.py → results/synop-cities.csv].

For Riga the reports add little: 2 white years in 2009-2018, 7
silent and 1 without a report. For Kaliningrad and Rostov on Don the station values now show what the
silent reports meant. Kaliningrad's 4 white reports of
2009-2019 give the same depth as the station, and its 7 silent years all
had 0 cm. Rostov's report was silent in every year from 2006 to 2017,
and in 2014, 2015 and 2016 the station had 1, 17 and 8 cm [C45][C51][out:
src/text_numbers.py → results/text-numbers.csv].

That leaves the ERA5-Land model. It puts too much snow on the ground.
Over the 1183 city years where model and station both have a value, the
station was green 315 times. The model showed snow in 157 of them
[C11][out: src/text_numbers.py → results/text-numbers.csv]. It missed snow
in 7 of the 868 white years. Cheng and colleagues (2024, in the journal Atmosphere) found the same
overestimate for snow depth across Eurasia [C20][S07]. For the 4
Belarusian centres in 2020-2025, the model has Gomel white in 5 of 6
years, Mogilev 5, Vitebsk 6 and Grodno 2 [C13][out: src/text_numbers.py →
results/text-numbers.csv]. The reports confirm snow in 3 of those years in
Gomel and 4 each in Mogilev and Vitebsk. Over all years in the 4 centres
where a report decides, the model agrees with it in 60 of 69. In the 30
silent years it shows snow 16 times [C42][out: src/text_numbers.py →
results/text-numbers.csv]. So the model counts for the 4 centres are likely too
high.

Between the 2 climate periods the model has 13 of the 22 cities greener
and none whiter. None of these changes survives the correction for
testing 22 cities. 6 of the 9 with no change sit at 100% white in both
periods [C10][out: src/text_numbers.py → results/text-numbers.csv].

The IMS satellite map records snow cover, not depth. It is closer to the
stations: it showed snow in 39 of 130 green station years and missed it in
12 of 229 white ones [C12][out: src/text_numbers.py →
results/text-numbers.csv].

## A bug in a public archive

Nizhny Novgorod looked odd when I put the sources side by side. In the ECA&D copy of its series, 20 winters between 1977 and 2003 have 0
cm on every day from November to March. Each of those values is marked as
valid. For the
same winters the original archive in Obninsk has snow on 114 to 151 days
and 7 to 48 cm on 31 December [C16][out: src/series.py →
data/national-winters.csv; results/disagreements.csv]. 2 more years, 1978
and 1995, have an ECA&D zero on 31 December against 27 and 31 cm in the
original [C16][out: src/analyze.py → results/disagreements.csv]. Taken at
face value, the copy would make Nizhny Novgorod white only 16 times in 30
in 1961-1990, against 30 of 30 in the original [C17][out: src/text_numbers.py →
results/text-numbers.csv].

I added 2 rules after finding this. Where the ECA&D value is a copy of the
Obninsk archive, the original is used first: the archive itself or the
older NSIDC set taken from it, which also covers Kyiv, Vilnius and
Kaliningrad. The second concerns winters of at least 60 valid days without a single
day of snow. A zero from such a winter counts only if the satellite map also shows no
snow. Before 1997 there is no map, so such a zero is unknown. The second rule found 7 such winters in
Rostov on Don, which are now unknown. It kept Warsaw 2019 and Vienna 2024, whose whole winters were snowless
while the satellite map was clear too [C22][out: src/merge.py →
results/zero-winters.csv]. Without both rules, Nizhny Novgorod and Rostov on Don change. So do 3 single
years where the copy and the original disagree: Kaliningrad 1977, Kyiv 1988 and
Vilnius 1983, each 0 cm in one and 1 cm in the other [C18][out: src/analyze.py →
results/decades.csv]. Nizhny Novgorod would then be the one city in the
comparison that got whiter, from 16 to 22 white years of 30 [C17][C18][out:
src/text_numbers.py → results/text-numbers.csv].

The 7 Rostov on Don winters look like the same fault. Its ECA&D copy has 0 cm on every day from
1 November 1992 to 20 December 1996, and again from 11 March 2006 until the
copy stops in December 2008. Nowhere else since 1911 does a run of zeros
in that series last longer than 337 days [C33][out: src/check_rostov.py →
results/rostov-zero-runs.csv]. The GHCN file of the same station shows
ordinary winters in those years. Each winter from 1992/93 to 1995/96 had 40
to 68 days that stayed below freezing all day and 14 to 24 days with
precipitation and no thaw. That is about as many as in the next 10 winters, when the copy has snow on 42 to 86 days.
The satellite map shows snow at the station on 31 December 2006, 2007 and
2008 [C33][out: src/text_numbers.py → results/text-numbers.csv]. The
original, sent later from Obninsk for 31 December only, settles most of
it. On 31 December 1992-1995, 2007 and 2008 it has no observation at all,
where the copy has 0 cm. On 31 December 2006 the original also has 0 cm,
against the satellite map, and that year now counts as green. The rule
for snowless winters would have made such a zero unknown, but it needs a
whole winter and the letter gives one day a year [C33][C51][out:
src/rihmi_letter.py → results/rihmi-letter.csv].

Since 1990 the other disagreements between independent sources are small.
There are 6 such years: Saint Petersburg 1994, Tallinn 2018, Vilnius 2018
and 2022, Voronezh 2015 and 2024. Each time a national record of 0 cm
stands against 1 or 2 cm in the GHCN file. The national value was used, so all 6 count as green
[C27][out: src/analyze.py → results/disagreements.csv].

## The morning of 1 January

People celebrate at midnight, so the morning after is a fair question
too. I repeated the count for the morning of 1 January with the same
rules. The rules for 1 January were written down before the counts they
govern; the one for nights when the snow left was written after I had
seen the list of those nights [C70][out: CRITERIA.md, sections of 16 and
17 December 2026]. The night keeps its name, so the morning of 1 January
2018 still belongs to New Year's Eve 2017. "Overnight" below means the
24 hours between the 2 morning readings.

The Obninsk centre sent its values for 1 January on request as well, for
the same 4 stations, and I folded them in by the rule I had written down
before opening the file. Where another source already had the day, they
agree every time, in 169 of 169 years; that source is the same archive,
so this checks my reading of the file. They add 28 years to Kaliningrad
and 16 to Rostov on Don, so Kaliningrad has 75 known years on 1 January,
as on 31 December, and Rostov on Don 62 [C68][out: src/rihmi_letter.py →
results/jan1/rihmi-letter-summary.csv].

In 1162 city years the station series has both mornings. In 1100 of them
the 2 mornings agree: white on both 834 times, green on both 266 times.
The snow was gone by morning 20 times and came overnight 42 times
[C54][out: src/jan1_compare.py → results/jan1/dec31-vs-jan1.csv]. In 5
of the 42 another record already had snow on 31 December, so these may
be differences between records rather than new snow [C54][out:
src/new_year_night.py → results/jan1/snow-arrived-overnight.csv]. At
1 cm, then, 1 January is a little whiter than 31 December, and the
article mostly stands. Kazan, Yekaterinburg, Nizhny Novgorod and Astana
were white on every known 1 January as well. 17 of the 18 cities with a station series keep their
place among "always white", "mostly white" (at least 2 of 3 known years)
and "often green". Tallinn moves from often green to mostly white, from
49 to 55 white years of 76, a move of 2 years across the line of 2 in 3 known years, because
there snow came overnight 8 times and left 2 times [C55][out:
src/jan1_compare.py → results/jan1/conclusions.csv].

The comparison of 1961-1990 with 1991-2020 is weaker on 1 January. Of
the same 10 cities, 5 had a lower share of white years (Brest,
Kaliningrad, Moscow, Saint Petersburg and Warsaw), 5 had the same and none
had more. Tallinn, the second largest drop on 31 December, has 21 white
years of 30 in both periods on 1 January. The difference is 6 years of
1991-2020 in which a thin layer, mostly 1 or 2 cm, fell between the 2
readings; in 1 of them, 2018, another record already had 1 cm on 31 December. Voronezh has 26 in both. Kaliningrad falls as much as on
31 December, from 17 of 29 to 10 of 30, but its interval now reaches zero
by a hair. 18 of its 30 years in 1991-2020 come from the values sent
by letter, 2 of them white, against 8 white of the other 12. No interval
excludes zero, at 1 cm or at 2 cm [C56][C57][out: src/analyze.py →
results/jan1/normals.csv]. At 10 cm, enough snow for a sledge, Brest on
31 December fell from 12 to 4 white years of 30 and its interval excluded
zero, though not after the correction for 10 cities. On 1 January it
falls from 9 to 4 and the interval includes zero. I compared the 2 periods at 3
depths on 2 mornings, so this is 1 of 60 comparisons [C56][out:
src/jan1_compare.py → results/jan1/conclusions.csv].

On 1 January the green runs are longer. Brest and Warsaw both had 10
green mornings in a row, 2015 to 2024 (1 January 2016 to 2025), since the snow of 31 December 2017
was gone by the morning in both cities [C57][C66][out:
src/text_numbers_jan1.py → results/jan1/text-numbers.csv]. Kaliningrad had
14, from 2011 to 2024 (the mornings of 1 January 2012 to 2025), all of them from the values sent by letter. The
run needs 2014 and 2017 to be green, 2 mornings when only the letter
records that the snow of 31 December was gone [C57][C66]. If the years
were independent, a run that long turns up by chance with probability
0.004 for Kaliningrad, 0.007 for Brest and 0.096 for Warsaw [C57][out:
src/analyze.py → results/jan1/green-runs.csv]. But I looked at 18 cities
on 2 mornings. The chance that at least 1 of those 36 runs is as unlikely
as Kaliningrad's is about 0.15, and as Brest's about 0.22, so neither is
rare. I also checked the Brest and Warsaw runs because I already knew the
ones of 31 December, and neighbouring winters are not independent. All 3
cities were white again on 1 January 2026 [C57][out:
src/text_numbers_jan1.py → results/jan1/text-numbers.csv].

### Belhydromet's list for Minsk

Belhydromet, the Belarusian weather service, lists 11 years since 1975
when Minsk met the New Year with no snow cover at all, the latest of them
2024 and 2025 [S10][S11]. Its years are those of 1 January, so its 2018
is my New Year's Eve 2017. Its rule is stricter than mine, since patches
and traces of snow count as snow. I read my sources by that rule. Of the
51 years from 1975 to 2025, 41 can be read, and 39 agree with the list
[C58][out: src/belhydromet.py → results/jan1/belhydromet-minsk.csv]. Most
of the agreement is snowy years, though. Of the 11 listed years only 5
agree, 3 of them by a depth of 0 cm alone, which cannot show traces, and
5 cannot be read, among them the 4 recent ones, 1 January 2014, 2018, 2024 and 2025 [C58].

2 years disagree. For 1 January 1981 Belhydromet had snow, while the
Obninsk original records no snow cover that morning and ECA&D has 0 cm.
ECA&D has 1 cm on 2 January, so a reading of the whole day of 1 January
could explain it. For 1 January 1985 Belhydromet had no snow, while the
original and ECA&D have 16 cm, the original with the ground fully covered, and 16 cm the
morning before as well (the NSIDC copy has 7 cm then). I asked the
Obninsk centre about 1985, and it answered that by the archive the depth
was 16 cm [C58]. I cannot explain this one [C58][out: src/belhydromet.py →
results/jan1/belhydromet-minsk.csv].

Belhydromet also writes that Minsk has more than 15 cm on 1 January about
once in 4 years, and not since 2012 [S11]. The station, with the morning reports after 2007, has it in 13 of 65
known years, about 1 in 5. The last was 1 January 2011 with 33 cm, and
since 2012 the most was 12 cm, on 1 January 2019, so on "not since 2012" both
agree [C59][out: src/belhydromet.py → results/jan1/belhydromet-quotes.csv].

After the comparison I found that from 2001 to 2025 the morning report from
Minsk has no snow group on 1 January in exactly the 6 years of
Belhydromet's list, and a snow depth in the other 19 [C60][out:
src/belarus_synop.py → results/jan1/belarus-synop.csv]. Belhydromet very
likely uses the same station, so the list may simply follow the
report. Elsewhere silence did not always mean bare
ground: on 1 January 2002 Saint Petersburg and Voronezh sent silent
reports with 32 and 40 cm on the ground, so I still count silence as
unknown [C69][out: src/synop_cities.py → results/jan1/synop-overlap.csv].

### Other channels on 1 January

For 31 December I had also set the station against photos and news of
the New Year night, forum posts and weather service reviews, and NOAA
ISD, the hourly weather records that NOAA keeps; FINDINGS.md has those
checks. The photos and news were collected for the whole night, so I set the same labels against the station on 1 January. They
agree in 76 of 83 city years, against 78 of 86 on 31 December [C61][C37][out:
src/indirect_check.py → results/jan1/indirect-agreement.csv]. 3 misses of
31 December, Warsaw 2011 and 2017 and Tallinn 2022, were nights when the
snow left before the morning, and on 1 January they agree. There are 3
new misses. In Tallinn 2017 and 2024 the streets were bare around
midnight and the station had 3 and 8 cm in the morning; the hourly
reports show snow starting after the photos were taken. Brest 2017 is
the other way round: the photo is white because it was taken on the
morning of 31 December, before the snow left [C61][out: src/indirect_check.py →
results/jan1/indirect-agreement.csv]. Where no station or report answers,
ERA5-Land again shows snow where photos show bare ground (13 of 45) and
never the reverse [C62][out: src/indirect_check.py →
results/jan1/indirect-agreement.csv].

NOAA ISD gives the depth of 1 January in the same group of the report.
It agrees with the station in 357 of 375 city years, which passes the
bar of 90% set in advance. Of the 80 open city years from 2000 that it
covers, years where neither a station value nor a report answers, it
answers only 7, among them Vilnius 2003 with 20 cm and Vitebsk
2002 with 19 cm [C64][out: src/isd_check.py →
results/jan1/isd-calibration.csv]. The forum posts and service reviews I
had collected were all written on 31 December or 2 January, so they say
nothing about 1 January [C65][out: data/forum-review-items.csv]. Moscow's
weather service speaks of a single snowless New Year in 90 years, 2017.
The station is consistent with it on 1 January: 2017 is the one green
1 January in 73 known years [C63][out: src/people_check.py →
results/jan1/people-check.csv]. The raw reports show snow on the mornings
of 1 January 2001 to 2026 in Minsk 20 times out of 26, in Vitebsk 19,
Mogilev 17, Gomel 13 and Grodno 10 [C69][out: src/belarus_synop.py →
results/jan1/belarus-synop.csv].

### Snow gone by morning

20 times a city had snow on the morning of 31 December and none on the
morning of 1 January. In 12 of them a second record of the same morning
shows it too. These are copies of the same observation, so they rule out
a slip in copying, but a bad reading at the station would be in both. In
the other 8 only the main series has it, among them Kaliningrad 2014 and
2017 from the values sent by letter [C66][out: src/new_year_night.py →
results/jan1/snow-gone-overnight.csv]. 18 of the 19 nights with a weather
record (Warsaw 1965 has none) were a thaw, with a day above freezing or rain in the night. By the
same mark 39% of the city years when
the snow stayed were a thaw too, and 69% of those when it came; the mark spans 2 days and
any rain in the night. So a thaw
goes with the snow leaving far more often than with it staying [C66][out: src/new_year_night.py →
results/jan1/thaw-base-rate.csv]. In Rostov on Don in 1979 the only
sign of a thaw is the maximum of 1 January, which may have come after
the reading. The night without a thaw is Rostov on Don in 2014, 1 cm with the ground
30% covered on 31 December and none the next morning, in frost below
-4 °C all day. The satellite map kept snow on both mornings, so this
one may be a reading at the edge of 1 cm. At least 6 times the snow
lay only on the morning of 31 December, with bare ground on 30 December
as well as on 1 January: Brest 2017,
Kyiv 1964, Tallinn 1980, Vienna 1977 and Warsaw 2011 and 2017 [C66][out:
src/text_numbers_jan1.py → results/jan1/text-numbers.csv].

17 of the 20 were thin layers of 1 to 4 cm. The largest was Kaliningrad
in 1964, where 11 cm went to nothing with 4.6 and 4.9 °C at the warmest on
the 2 days and 5.3 mm of precipitation on 1 January. ERA5-Land keeps 2 cm
there, and both records of the station come from the same archive, so I would
not lean on this case alone [C66]. Sometimes one warm night took the snow
from several cities: in 1958 from Minsk and Vilnius, in 1964 from
Kaliningrad and Kyiv, in 1982 from Kaliningrad and Riga as well as Warsaw.
In 2017 it took 5 cm from Kaliningrad, where 1 January reached 9.4 °C, and
the last snow of Brest and Warsaw, where it was up to 9 °C in the night
with rain [C66][out: src/new_year_night.py →
results/jan1/snow-gone-overnight.csv].

At 10 cm the snow fell below the line 28 times. Mostly it only settled a
little: the median drop is 4 cm, and in 13 cases it was 1 to 3 cm. 5 of
these cases are doubtful: another record has 10 cm or more that morning,
or the depth is back the next morning without new snow [C67][out:
src/new_year_night.py → results/jan1/snow-gone-overnight.csv]. Snow came
up to 10 cm 21 times, 3 of them doubtful, so at that depth 1 January is a
little less white than 31 December [C54][out: src/text_numbers_jan1.py →
results/jan1/text-numbers.csv].

## What this does not show

A station is one point. A white morning at a station on the edge of town does not mean a
white street in the centre and the reverse. Some stations moved and some
switched from manual snow stakes to sensors. Observation hours and the
city around a site may have changed as well. I can name such changes in
the few cases above but cannot measure what they did to the counts.

In Warsaw and Brest, 5 of the last 6 New Year's Eves were green [C08][out:
src/text_numbers.py → results/text-numbers.csv]. That is 6 years, too few to tell a
trend from a run like the one Vienna had in 1986-1992 [C28][out:
src/analyze.py → results/green-runs.csv].

The 1 January comparison takes 2 morning readings 24 hours apart, so a
change between them is not always a change of the night. Kaliningrad's
1 January years after 2007 rest on one source, the values sent by letter
(its morning reports of 1 January 2012 to 2025 are silent or missing),
and its 14 green years in a row need 2 mornings that only that source
records [C57][C66]. The recent years of Belhydromet's list for Minsk,
2014 to 2025, have no measured value I can read, only silent reports
[C58][C60].

## Conclusions

- Snow on New Year's Eve has probably become somewhat rarer in the
  western and Baltic cities. Of the 10 cities that can be compared between
  1961-1990 and 1991-2020, 7 had fewer white New Year's Eves and none had
  more [C05][out: src/analyze.py → results/normals.csv]. The ERA5-Land
  model points the same way in 13 of 22 cities, with none the other way
  [C10][out: src/analyze.py → results/era5land-normals.csv]. These cities
  share their winters, so the directions are not independent, and no
  single city's change is clear of chance [C05][out: src/analyze.py →
  results/normals.csv].
- In the east almost nothing changed. Kazan was white in all 75 known
  years and Yekaterinburg in all 76; so was Nizhny Novgorod in its 75.
  Moscow was green only in 1951 and 2017 [C03][C04][out: src/text_numbers.py →
  results/text-numbers.csv].
- In the west and south a green New Year's Eve was always common. Of the
  known years, 32% were white in Vienna, 39% in Rostov on Don, 44% in
  Warsaw and 52% in Brest [C29][out: src/text_numbers.py →
  results/text-numbers.csv]. A childhood memory of snowy New Year's Eves
  fits the east; in Warsaw and Brest green ones were common in the 1950s
  as well [C23][out: src/analyze.py → results/table-decades-stations.md].
- The 7 green years in a row in Warsaw and Brest, 2018 to 2024, are their
  longest run since 1950. A run that long turns up by chance with
  probability 0.43 for Warsaw and 0.20 for Brest [C08][C28][out:
  src/analyze.py → results/green-runs.csv].
- On the morning of 1 January the east looks the same and the change in
  the west looks weaker. The 2 mornings agree in 1100 of 1162 city years.
  Of the 10 cities that can be compared, 5 had a lower share of white
  1 Januaries and none a higher one; Tallinn shows no drop, by 6 thin
  snowfalls between the 2 readings. Kaliningrad had 14 green 1 Januaries
  in a row, 2011 to 2024, all from the values sent by letter, and Brest
  and Warsaw 10, 2015 to 2024. With 18 cities on 2 mornings, runs this
  long are not rare by chance [C54][C56][C57][out:
  src/jan1_compare.py → results/jan1/conclusions.csv].
- The ECA&D copy of Nizhny Novgorod shows 20 snowless winters in
  1977-2003 that the original archive does not have. Anyone who counts
  snow from that copy will find a fall that did not happen [C16][out:
  src/merge.py → results/zero-winters.csv].

## Data and code

All scripts, the merged series and every table are in this repository
(`src/`, `results/`). The providers of the raw data, their terms and the
required notices are listed in `data/README.md`.

## References

1. GeoSphere Austria (2025). White or green Christmas 2025.
   https://geosphere.at/en/news-and-events/news/white%20or%20green%20christmas%202025
2. lenta.ru (29 December 2025). Weather for New Year 2026 in Moscow (in
   Russian). https://lenta.ru/articles/2025/12/29/pogoda-na-novyy-god-v-moskve/
3. mentoday.ru (1 December 2026), quoting the Central weather service of
   Moscow (in Russian).
   https://www.mentoday.ru/life/news/01-12-2026/anomalnyh-morozov-mojno-ne-jdat-raskryt-prognoz-pogody-v-moskve-na-novogodnyuyu-noch/
4. Cheng K., Wei Z., Li X., Ma L. (2024). Multi-Source Dataset Assessment
   and Variation Characteristics of Snow Depth in Eurasia from 1980 to
   2018. Atmosphere 15(5), 530. doi:10.3390/atmos15050530
5. RIHMI-WDC. Snow cover characteristics (daily data), data set
   description (in Russian). http://meteo.ru/data/snow-cover/

Data sources and their terms: `SOURCES.md` and `data/README.md`.
