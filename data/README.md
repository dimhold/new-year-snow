# Data: what is here and under which terms

The code in this repository is MIT licensed (`LICENSE`). The data files in
this folder are not: each derives from a source with its own terms, listed
in `../SOURCES.md` (Data). In short:

- values from ECA&D (rows with source `ecad`, `ecad_gts` in
  `snow-dates.csv`): non-commercial research and education only, with the
  acknowledgement Klein Tank, A.M.G. and Coauthors, 2002, Int. J. of
  Climatol., 22, 1441-1453; data and metadata at https://www.ecad.eu.
  This repository and its article are non-commercial and give that
  acknowledgement; ECA&D values appear here only as readings for 31 December
  (24 December and 1 January for the checks), counts of snow days per
  winter, and the counts made from them;
- IMGW-PIB (`imgw`): "Źródłem pochodzenia danych jest Instytut Meteorologii
  i Gospodarki Wodnej – Państwowy Instytut Badawczy"; the data here were
  processed: "Dane Instytutu Meteorologii i Gospodarki Wodnej – Państwowego
  Instytutu Badawczego zostały przetworzone";
- LHMT (`lhmt`): CC BY-SA 4.0, source Lietuvos hidrometeorologijos tarnyba;
- ERA5-Land through Open-Meteo (`era5_land`): CC BY 4.0, Open-Meteo
  (non-commercial API use), contains modified Copernicus Climate Change
  Service information;
- RIHMI-WDC (`rihmi`): data set "Characteristics of snow cover at
  meteorological stations of Russia and the former USSR", Bulygina O.N.,
  Razuvaev V.N., Aleksandrova T.M., database certificate No. 2014621201
  (2014), published in open access on the RIHMI-WDC site;
- RIHMI-WDC by letter (`rihmi_letter`): 31 December values of stations
  26702, 26850, 33345, 34730 sent on request by the RIHMI-WDC department of
  climatology on 2026-12-14; the centre allowed the values to be published
  (email of 2026-12-15); the file itself is not redistributed
  (`raw/rihmi-letter/`, not in git), only the 31 December values with a
  reference to RIHMI-WDC;
- RIHMI-WDC by letter, 1 January (`rihmi_letter` in the 1 January run):
  values of the same 4 stations for 1 January, sent on request by the same
  department on 2026-12-17 (`raw/rihmi-letter/files-0101/`, not in git);
  the values may be published (the owner's confirmation of 2026-12-17);
  the file itself is not redistributed, only the 1 January values with a
  reference to RIHMI-WDC;
- OGIMET (`results/ogimet-*.csv`, `belarus-synop.csv`, `synop-cities.csv`,
  `synop-overlap.csv`): snow depths read from raw SYNOP reports kept at
  https://www.ogimet.com; the coded reports are copyright of each national
  service and fall under WMO Resolution 40 (OGIMET licence page); only
  derived values are given here, raw files are not redistributed;
- NOAA NCEI ISD and GSOD (`results/isd-*.csv`): NOAA National Centers for
  Environmental Information (2001): Global Surface Hourly; Global Summary
  of the Day; no redistribution terms stated beyond a citation; raw
  files are not redistributed;
- H SAF H10 (`results/hsaf-*.csv`): CC BY 4.0 per the H SAF data policy
  given on the order form; the HDF5 files (198 MB) are not in git;
- HSDSD (`hsdsd`): Armstrong, R. 2001, NSIDC, doi:10.7265/N5JW8BS3;
- IMS (`ims`, `ims_jan1`): U.S. National Ice Center 2008, NSIDC,
  doi:10.7265/N52R3PMC;
- GHCN-Daily (`ghcn`): Menne et al. 2012, doi:10.7289/V5D21VHZ, version in
  `raw/ghcn/ghcnd-version.txt` at download;
- city centres (`cities.csv`): GeoNames, CC BY 4.0.

## Files
- `manifest.tsv`: every downloaded file with URL, UTC time, size, sha256.
- `cities.csv`: city centres.
- `stations-<source>.csv`: every station of a source within 25 km of a
  centre; `stations.csv`: the one station per city and source that is used.
- `snow-dates.csv`: city × source × date (31 December; 24 December for
  Vienna; 1 January for Moscow), built by `src/series.py`.
- `ghcn-winters.csv`: SNWD values per GHCN station and winter (input of the
  rule that may read a missing GHCN value as 0 cm, `CRITERIA.md`).

Raw downloads (`raw/`) are not in the repository; `src/fetch.py` downloads
them again and `manifest.tsv` shows whether they changed.
