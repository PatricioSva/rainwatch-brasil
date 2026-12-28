
"""Generate a station-level rainfall data quality report."""

import argparse
from pathlib import Path

import pandas as pd

from src.data_loader import load_rainfall_csv
from src.data_validation import (
    validate_required_columns,
    validate_timestamps,
    validate_rainfall_values,
)
from src.station_quality import build_station_quality_report


def generate_quality_report(
    source: Path,
    destination: Path,
) -> pd.DataFrame:
    """Validate rainfall data and export a station quality report."""

    df = load_rainfall_csv(source)

    validate_required_columns(df)
    validate_timestamps(df)
    validate_rainfall_values(df)

    report = build_station_quality_report(df)

    destination.parent.mkdir(parents=True, exist_ok=True)

    report.to_csv(
        destination,
        index=False,
        encoding="utf-8",
    )

    return report


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate a Cemaden station quality report."
    )

    parser.add_argument(
        "--input",
        type=Path,
        default=Path("data/raw/data.csv"),
    )

    parser.add_argument(
        "--output",
        type=Path,
        default=Path("data/processed/station_quality.csv"),
    )

    args = parser.parse_args()

    try:
        report = generate_quality_report(
            args.input,
            args.output,
        )
    except (OSError, ValueError, pd.errors.ParserError) as error:
        parser.exit(
            status=1,
            message=f"Pipeline failed: {error}\n",
        )

    print("\nRainWatch Brasil | Station Quality Report")
    print("------------------------------------------")
    print(f"Stations analyzed: {len(report)}")
    print(f"Report saved to: {args.output}")

    print("\nStation summary:")
    print(
        report[
            [
                "nomeEstacao",
                "records",
                "gaps_over_60_min",
                "largest_gap_minutes",
            ]
        ].to_string(index=False)
    )


if __name__ == "__main__":
    main()
