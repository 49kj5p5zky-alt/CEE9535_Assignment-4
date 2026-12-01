
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from scipy.stats import theilslopes

from a4_compare import (
    bias_table,
    eligible_years,
    bootstrap_bias_by_year,
    gumbel_quantile,
    mann_kendall,
    summary_lines
)

SEED = 9535
ROOT = Path(__file__).resolve().parents[1]

RAW = ROOT / "data/raw"
FIG = ROOT / "figures"
RES = ROOT / "results"


def main():

    FIG.mkdir(exist_ok=True)
    RES.mkdir(exist_ok=True)

    # 1. Import retrieved datasets

    dm = pd.read_csv(
        RAW / "daymet_43.033_-81.151_1991_2020.csv"
    )

    ec = pd.read_csv(
        RAW / "eccc_daily_6144475_1991_2020.csv"
    )

    # 2. Standardize dates and precipitation

    dm["date"] = (
        pd.to_datetime(dm["year"].astype(str), format="%Y")
        + pd.to_timedelta(dm["yday"] - 1, unit="D")
    )

    ec["date"] = pd.to_datetime(ec["LOCAL_DATE"])

    dm["grid"] = pd.to_numeric(dm["prcp"], errors="coerce")

    ec["obs"] = pd.to_numeric(
        ec["TOTAL_PRECIPITATION"], errors="coerce"
    )

    # Negative precipitation is invalid

    dm.loc[dm["grid"] < 0, "grid"] = np.nan
    ec.loc[ec["obs"] < 0, "obs"] = np.nan

    # 3. Align daily observations

    daily = pd.merge(
        ec[["date", "obs"]],
        dm[["date", "grid"]],
        on="date",
        how="outer",
        validate="one_to_one"
    ).sort_values("date")

    daily["year"] = daily["date"].dt.year

    # 4. Apply the 90% completeness rule

    years = eligible_years(
        daily,
        cols=("obs", "grid"),
        min_frac=0.90
    )

    print("Eligible years:", years)
    print("Number of eligible years:", len(years))

    daily = daily[
        daily["year"].isin(years)
    ].dropna(subset=["obs", "grid"])

    # 5. Annual maximum daily precipitation

    annual = daily.groupby("year")[["obs", "grid"]].max()

    assert len(annual) >= 5, "Fewer than five common years"

    annual.to_csv(RES / "annual_maxima.csv")

    # 6. Statistical comparisons

    bt = bias_table(annual["obs"], annual["grid"])

    ci = bootstrap_bias_by_year(
        annual.reset_index(),
        B=2000,
        seed=SEED
    )

    q10_obs = gumbel_quantile(annual["obs"], 10)
    q10_grid = gumbel_quantile(annual["grid"], 10)

    mk_obs = mann_kendall(annual["obs"])
    mk_grid = mann_kendall(annual["grid"])

    # Sen's slopes using actual calendar years

    mk_obs["sen_slope"] = theilslopes(
        annual["obs"], annual.index
    ).slope

    mk_grid["sen_slope"] = theilslopes(
        annual["grid"], annual.index
    ).slope

    # 7. Results table

    table = pd.DataFrame({
        "Common years": bt["n"],
        "First year": annual.index.min(),
        "Last year": annual.index.max(),
        "Mean ECCC (mm)": bt["mean_obs"],
        "Mean Daymet (mm)": bt["mean_grid"],
        "Bias (mm)": bt["bias"],
        "Lower 95% CI (mm)": ci[1],
        "Upper 95% CI (mm)": ci[2],
        "Ratio of means": bt["ratio"],
        "Pearson correlation": bt["pearson"],
        "Spearman correlation": bt["spearman"],
        "RMSE (mm)": bt["rmse"],
        "Gumbel 10-year ECCC (mm)": q10_obs,
        "Gumbel 10-year Daymet (mm)": q10_grid,
        "MK Z ECCC": mk_obs["Z"],
        "MK Z Daymet": mk_grid["Z"],
        "MK p-value ECCC": mk_obs["p"],
        "MK p-value Daymet": mk_grid["p"],
        "Sen slope ECCC (mm/year)": mk_obs["sen_slope"],
        "Sen slope Daymet (mm/year)": mk_grid["sen_slope"]
    }, index=["Value"]).T

    assert np.isfinite(table.to_numpy(dtype=float)).all()

    table.round(4).to_csv(RES / "compare_table.csv")

    print("\nSTATISTICAL RESULTS")
    print(table.round(4))

    # 8. Comparison figure

    fig, ax = plt.subplots(1, 2, figsize=(12, 5))

    ax[0].plot(
        annual.index, annual["obs"],
        "o-", label="ECCC London Airport"
    )

    ax[0].plot(
        annual.index, annual["grid"],
        "s-", label="Daymet single pixel"
    )

    ax[0].set_xlabel("Year")
    ax[0].set_ylabel("Annual maximum precipitation (mm)")
    ax[0].set_title("Annual Maximum Daily Precipitation")
    ax[0].legend()
    ax[0].grid(alpha=0.3)

    m = annual.max().max() * 1.05

    ax[1].scatter(annual["obs"], annual["grid"])

    ax[1].plot(
        [0, m], [0, m],
        "k--", label="1:1 line"
    )

    ax[1].set_xlabel("ECCC annual maximum (mm)")
    ax[1].set_ylabel("Daymet annual maximum (mm)")
    ax[1].set_title("Daymet vs. ECCC")
    ax[1].legend()
    ax[1].grid(alpha=0.3)

    fig.tight_layout()
    fig.savefig(FIG / "compare.png", dpi=300)
    plt.close(fig)

    # 9. Report summary

    print("\nREPORT SUMMARY")

    for line in summary_lines(
        "ECCC London Airport",
        "Daymet",
        bt, ci,
        q10_obs, q10_grid,
        mk_obs, mk_grid
    ):
        print(line)

    print("\nAnalysis completed successfully.")


if __name__ == "__main__":
    main()
