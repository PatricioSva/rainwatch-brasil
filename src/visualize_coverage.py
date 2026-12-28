
"""Visualize daily rainfall reporting activity by station."""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import numpy as np
import pandas as pd


REQUIRED_COLUMNS = {
    "codEstacao",
    "nomeEstacao",
    "date_utc",
    "records",
}


def build_reporting_matrix(daily: pd.DataFrame) -> pd.DataFrame:
    """Create a station-by-day matrix of observation counts."""

    missing = REQUIRED_COLUMNS - set(daily.columns)

    if missing:
        raise ValueError(
            f"Missing columns: {', '.join(sorted(missing))}"
        )

    if daily.empty:
        raise ValueError("The daily dataset is empty.")

    data = daily.copy()

    data["date_utc"] = pd.to_datetime(
        data["date_utc"],
        errors="coerce",
    )

    if data["date_utc"].isna().any():
        raise ValueError("Invalid dates found.")

    if data.duplicated(
        subset=["codEstacao", "date_utc"]
    ).any():
        raise ValueError("Duplicate station-date records found.")

    if data["records"].isna().any() or (data["records"] <= 0).any():
        raise ValueError("Invalid daily observation counts.")

    all_dates = pd.date_range(
        start=data["date_utc"].min(),
        end=data["date_utc"].max(),
        freq="D",
    )

    matrix = data.pivot(
        index=["codEstacao", "nomeEstacao"],
        columns="date_utc",
        values="records",
    )

    matrix = (
        matrix.reindex(columns=all_dates)
        .fillna(0)
        .astype(int)
    )

    return matrix


def save_coverage_chart(
    matrix: pd.DataFrame,
    destination: Path,
) -> None:
    """Save a heatmap of daily observation counts."""

    values = matrix.to_numpy()
    masked_values = np.ma.masked_where(values == 0, values)

    colormap = plt.colormaps["Blues"].with_extremes(bad="#E5E7EB")

    fig, ax = plt.subplots(figsize=(13, 4.5))

    image = ax.imshow(
        masked_values,
        aspect="auto",
        interpolation="nearest",
        cmap=colormap,
        vmin=1,
    )

    station_names = matrix.index.get_level_values(
        "nomeEstacao"
    )

    ax.set_yticks(range(len(station_names)))
    ax.set_yticklabels(station_names)

    positions = list(
        range(0, len(matrix.columns), max(1, len(matrix.columns) // 10))
    )

    ax.set_xticks(positions)
    ax.set_xticklabels(
        [
            matrix.columns[position].strftime("%d/%m")
            for position in positions
        ],
        rotation=45,
        ha="right",
    )

    ax.set_title(
        "RainWatch Brasil | Daily Reporting Activity",
        pad=18,
    )

    ax.set_xlabel("Date (UTC)")
    ax.set_ylabel("Monitoring station")

    colorbar = fig.colorbar(image, ax=ax, pad=0.02)
    colorbar.set_label("Observations per day")

    ax.legend(
        handles=[Patch(facecolor="#E5E7EB", label="No records")],
        loc="upper right",
        bbox_to_anchor=(1, 1.2),
        frameon=False,
    )

    fig.tight_layout()

    destination.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(destination, dpi=180, bbox_inches="tight")

    plt.close(fig)


def main() -> None:
    source = Path("data/processed/daily_observations.csv")
    destination = Path("reports/figures/daily_coverage.png")

    daily = pd.read_csv(source)

    matrix = build_reporting_matrix(daily)
    save_coverage_chart(matrix, destination)

    print("\nRainWatch Brasil | Daily Coverage")
    print("---------------------------------")
    print(f"Stations: {len(matrix)}")
    print(f"Calendar days: {len(matrix.columns)}")
    print(f"Station-days with records: {(matrix > 0).sum().sum()}")
    print(f"Station-days without records: {(matrix == 0).sum().sum()}")
    print(f"Figure saved to: {destination}")


if __name__ == "__main__":
    main()
