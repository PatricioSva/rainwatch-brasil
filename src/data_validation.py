
import pandas as pd


REQUIRED_COLUMNS = {
    "municipio",
    "codEstacao",
    "uf",
    "nomeEstacao",
    "latitude",
    "longitude",
    "datahora",
    "valorMedida",
}


def validate_required_columns(df: pd.DataFrame) -> None:
    """Validate the presence of required Cemaden columns."""

    missing_columns = REQUIRED_COLUMNS - set(df.columns)

    if missing_columns:
        missing_names = ", ".join(sorted(missing_columns))

        raise ValueError(
            f"Missing required columns: {missing_names}"
        )


def validate_timestamps(df: pd.DataFrame) -> None:
    """Check for missing or invalid measurement timestamps."""

    timestamps = pd.to_datetime(
        df["datahora"],
        errors="coerce"
    )

    invalid_count = timestamps.isna().sum()

    if invalid_count > 0:
        raise ValueError(
            f"Invalid timestamps found: {invalid_count}"
        )


def validate_rainfall_values(df: pd.DataFrame) -> None:
    """Check for missing, non-numeric or negative rainfall values."""

    rainfall = pd.to_numeric(
        df["valorMedida"],
        errors="coerce"
    )

    invalid_count = rainfall.isna().sum()
    negative_count = (rainfall < 0).sum()

    if invalid_count > 0:
        raise ValueError(
            f"Invalid rainfall values found: {invalid_count}"
        )

    if negative_count > 0:
        raise ValueError(
            f"Negative rainfall values found: {negative_count}"
        )
