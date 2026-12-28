
"""Run basic validation checks on a Cemaden rainfall dataset."""

import argparse
from pathlib import Path

import pandas as pd

from src.data_loader import load_rainfall_csv
from src.data_validation import (
    validate_required_columns,
    validate_timestamps,
    validate_rainfall_values,
)


def validate_dataset(file_path: Path) -> pd.DataFrame:
    """Load and validate a rainfall dataset without modifying it."""

    df = load_rainfall_csv(file_path)

    validate_required_columns(df)
    validate_timestamps(df)
    validate_rainfall_values(df)

    return df


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Validate a Cemaden rainfall CSV file."
    )

    parser.add_argument(
        "file",
        type=Path,
        nargs="?",
        default=Path("data/raw/data.csv"),
        help="Path to the rainfall CSV file.",
    )

    args = parser.parse_args()

    try:
        df = validate_dataset(args.file)
    except (FileNotFoundError, ValueError, pd.errors.ParserError) as error:
        parser.exit(
            status=1,
            message=f"Validation failed: {error}\n",
        )

    print("\nRainWatch Brasil | Data Validation")
    print("-----------------------------------")
    print(f"Source file: {args.file}")
    print(f"Records: {len(df)}")
    print(f"Monitoring stations: {df['codEstacao'].nunique()}")

    print("\nBasic validation checks passed:")
    print("[PASS] Required columns")
    print("[PASS] Measurement timestamps")
    print("[PASS] Rainfall values")

    print("\nDataset validation completed successfully.")


if __name__ == "__main__":
    main()
