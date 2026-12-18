US wildfires now burn more than twice the area they did in the late 1980s, about 7 million acres a year on average, yet fires are no more common. How many wildfires the US has each year and how much land they burn, since 1983: the official national count from the National Interagency Fire Center (NIFC).

Updated annually when NIFC publishes the year's figures (see Upkeep).

## What stands out

- **Bigger fires, not more of them.** From 1985 to 1994 the US averaged 73,000 wildfires and 3.0 million acres burned a year. From 2016 to 2025 it averaged 63,000 fires and 7.1 million acres: fewer fires, more than twice the area.
- **The worst years are all recent.** All six years in which more than 9 million acres burned came after 2005: 2006, 2007, 2012, 2015, 2017 and 2020. The record is 10.1 million acres, in 2015.
- **2025** saw 78,000 fires burn 5.1 million acres.

## Data

### data/us-wildfires.csv

One row per year, 1983-2025 (43 rows).

- `year`
- `fires`: wildland fires reported nationally, by all federal, state and other agencies.
- `acres`: acres burned.
- `acres_per_fire`: acres divided by fires (our calculation).
- `note`: NIFC's footnote for the year: 2004 excludes North Carolina state lands.

Values are copied from NIFC's table, with thousands separators removed.

## Caveats

- **1983 and 1984 look incomplete.** They record about 20,000 fires against 83,000 in 1985 and between 48,000 and 96,000 a year since, which suggests not all agencies reported in the first years. Comparisons here start in 1985.
- **Nothing before 1983.** NIFC says the federal agencies did not track official wildfire data with current reporting processes before 1983, so it posts no earlier figures. Older series that show far larger areas in the 1920s and 1930s count fires differently and are not comparable.

## Source and licence

Source: National Interagency Fire Center, "Total Wildland Fires and Acres (1983-2025)", source National Interagency Coordination Center, https://www.nifc.gov/fire-information/statistics/wildfires, retrieved 19 December 2026. `archive/` holds the page as downloaded and `sources.json` (URL, size, sha256).

Licence: public domain. The figures are a work of the US federal government and are not subject to copyright in the United States. Please credit the National Interagency Fire Center.

## Upkeep

Living: a GitHub Actions workflow (`.github/workflows/update.yml`) re-reads the NIFC page six times a year (10 January, February, March, April, July and October) and rebuilds `data/`. When the data changed and passes the data gate it is committed to main, and an issue asks an agent to update the figures quoted here. The build stops if the table's title or layout changes or a year is missing. To refresh by hand, run `python3 scripts/fetch.py` and `python3 scripts/build.py`.
