
"""Generate daily rainfall observation summaries."""

from pathlib import Path

import pandas as pd

from src.data_loader import load_rainfall_csv
from src.data_validation import (
    validate_required_columns,
    validate_timestamps,
    validate_rainfall_values,
)


def build_daily_summary(df: pd.DataFrame) -> pd.DataFrame:
    """Summarize recorded observations by station and UTC date."""

    validate_required_columns(df)
    validate_timestamps(df)
    validate_rainfall_values(df)

    if df.empty:
        raise ValueError("The dataset contains no observations.")

    observations = df.copy()

    observations["date_utc"] = (
        pd.to_datetime(observations["datahora"], utc=True)
        .dt.strftime("%Y-%m-%d")
    )

    summary = (
        observations.groupby(
            ["codEstacao", "nomeEstacao", "date_utc"],
            as_index=False,
        )
        .agg(
            records=("valorMedida", "size"),
            positive_readings=(
                "valorMedida",
                lambda values: int((values > 0).sum()),
            ),
            maximum_reading=("valorMedida", "max"),
        )
        .sort_values(["codEstacao", "date_utc"])
        .reset_index(drop=True)
    )

    return summary


def main() -> None:
    source = Path("data/raw/data.csv")
    destination = Path("data/processed/daily_observations.csv")

    df = load_rainfall_csv(source)
    summary = build_daily_summary(df)

    destination.parent.mkdir(parents=True, exist_ok=True)
    summary.to_csv(destination, index=False)

    print("\nRainWatch Brasil | Daily Observations")
    print("------------------------------------")
    print(f"Source records: {len(df)}")
    print(f"Station-day records: {len(summary)}")
    print(f"Output: {destination}")

    print("\nDaily summary preview:")
    print(summary.head(10).to_string(index=False))


if __name__ == "__main__":
    main()
