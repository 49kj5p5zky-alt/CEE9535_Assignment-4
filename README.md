# CEE 9535 Assignment 4

## 1. Project overview

This project compares Daymet V4 R1 gridded daily precipitation
with ECCC station observations at London International Airport,
Ontario, Canada.

The retrieved period is 1991-2020. A 90% paired daily
completeness threshold was applied, resulting in 11 eligible
years from 1991 to 2001.

## 2. Installation

Create and activate the Python environment:

    conda env create -f environment.yml
    conda activate a4

Alternatively:

    pip install -r requirements.txt

## 3. Data retrieval

    python src/fetch_data.py

Raw data and retrieval records are stored in data/raw/.
Data sources and metadata are documented in DATA_CARD.md.

## 4. Running the analysis

Windows:

    run.bat

Linux or macOS:

    bash run.sh

Alternatively:

    python src/analysis.py

The analysis runs offline using the retrieved CSV files.

## 5. Outputs

- figures/compare.png
- results/compare_table.csv
- results/annual_maxima.csv

The analysis calculates mean bias, bootstrap confidence
intervals, ratio of means, Pearson and Spearman correlations,
RMSE, Gumbel 10-year precipitation estimates, Mann-Kendall
trend statistics and Sen's slopes.

## 6. Main findings

Daymet underestimated mean annual maximum precipitation
by 5.65% and the Gumbel 10-year precipitation estimate
by 6.33%.

Pearson and Spearman correlations were 0.9001 and 0.9545,
respectively. Neither dataset exhibited a statistically
significant trend.

The primary limitation is the short retained record
of 11 years due to missing ECCC observations.

## 7. Data sources and licences

Daymet V4 R1, Thornton et al. (2022).
https://doi.org/10.3334/ORNLDAAC/2129

ECCC Historical Climate Data, station 6144475.
Open Government Licence - Canada.

Code licence: MIT.
