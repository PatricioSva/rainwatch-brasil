from pathlib import Path
import pandas as pd


def load_rainfall_csv(file_path: str | Path) -> pd.DataFrame:
    """Load raw rainfall measurements from a Cemaden CSV file."""
    df = pd.read_csv(
        file_path,
        sep=";",
        encoding="utf-8-sig",
        decimal=","
    )
    return df