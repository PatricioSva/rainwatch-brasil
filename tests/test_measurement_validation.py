
import pandas as pd
import pytest

from src.data_validation import (
    validate_timestamps,
    validate_rainfall_values,
)


def test_accepts_valid_measurements():
    df = pd.DataFrame({
        "datahora": [
            "2025-11-01 00:50:00",
            "2025-11-01 01:50:00",
        ],
        "valorMedida": [0.0, 2.4],
    })

    validate_timestamps(df)
    validate_rainfall_values(df)


def test_rejects_invalid_timestamp():
    df = pd.DataFrame({
        "datahora": ["invalid-date"],
    })

    with pytest.raises(ValueError, match="Invalid timestamps"):
        validate_timestamps(df)


def test_rejects_negative_rainfall():
    df = pd.DataFrame({
        "valorMedida": [0.0, -3.5],
    })

    with pytest.raises(ValueError, match="Negative rainfall"):
        validate_rainfall_values(df)


def test_rejects_non_numeric_rainfall():
    df = pd.DataFrame({
        "valorMedida": [1.2, "unknown"],
    })

    with pytest.raises(ValueError, match="Invalid rainfall"):
        validate_rainfall_values(df)
