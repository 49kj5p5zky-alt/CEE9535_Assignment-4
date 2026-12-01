# Data card: gridded product

| Field | Entry |
|---|---|
| Dataset name and version | Daymet Daily Surface Weather Data on a 1-km Grid for North America, Version 4 R1 |
| Provider and citation (with DOI) | ORNL DAAC; Thornton, M.M., et al. (2022), https://doi.org/10.3334/ORNLDAAC/2129 |
| Variables, units as stated in the metadata | prcp (mm/day), tmax and tmin (°C) |
| Spatial coverage and resolution; the point or box retrieved | North America, 1 km resolution; single pixel at London International Airport (43.033°N, 81.151°W) |
| Temporal coverage and step; the period retrieved | Daily, 365-day calendar; January 1, 1991 to December 31, 2020 retrieved |
| Access route (API, client and client version) | Daymet Single Pixel Extraction API, accessed using urllib.request through Python 3.14.6 (Anaconda). Data processing performed using Pandas 3.0.3 and NumPy 2.4.6. |
| Exact query | https://daymet.ornl.gov/single-pixel/api/data?lat=43.033&lon=-81.151&vars=prcp%2Ctmax%2Ctmin&start=1991-01-01&end=2020-12-31 |
| Date and time of the request (UTC) | November 29, 2026, 20:49:42 UTC |
| Licence, linked, with attribution and redistribution conditions | Public domain under NASA's EOSDIS Data Use Policy. Redistribution is permitted with appropriate acknowledgement of the original dataset. Cite Thornton et al. (2022), https://doi.org/10.3334/ORNLDAAC/2129. Licence: https://www.usa.gov/government-works. |
| Known limitations the provider states | Interpolation from weather stations, spatial averaging at grid-cell scale, and December 31 excluded during leap years. |
| Conversions applied after retrieval | None to precipitation units; year and day-of-year will be converted to calendar dates for alignment. |
| Retrieval checks performed | 10,950 daily records retrieved, matching the expected count. No missing or negative precipitation values. Units verified against the original API metadata. Precipitation on January 2, 1991 was independently re-downloaded through the Daymet Single Pixel Extraction Tool, confirming a matching value of 3.04 mm/day. |

## Observed series used for the comparison
| Field | Entry |
|---|---|
| Station or gauge identifier and name | 6144475, London International Airport, Ontario |
| Provider and licence | Environment and Climate Change Canada (ECCC), MSC GeoMet API. Open Government Licence – Canada. Data may be used and redistributed with appropriate attribution to ECCC. Licence: https://open.canada.ca/en/open-government-licence-canada. |
| Period and completeness | 1991–2020; 10,958 daily records retrieved, of which 4,319 precipitation observations are missing (39.41%). |
| Distance and elevation difference from the gridded point or basin | The Daymet requested point is approximately 11 m from the ECCC station coordinates, with an elevation difference of 4 m. The datasets represent nearly the same geographic location, although Daymet represents a 1 km grid cell rather than a point measurement. |
