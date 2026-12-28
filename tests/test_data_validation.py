
import pandas as pd
import pytest

from src.data_validation import validate_required_columns


EXPECTED_COLUMNS = [
    "municipio",
    "codEstacao",
    "uf",
    "nomeEstacao",
    "latitude",
    "longitude",
    "datahora",
    "valorMedida",
]


def test_accepts_valid_columns():
    """A dataset with all required columns should be accepted."""

    df = pd.DataFrame(columns=EXPECTED_COLUMNS)

    validate_required_columns(df)


def test_rejects_missing_columns():
    """A missing required column should raise a ValueError."""

    columns = [
        column for column in EXPECTED_COLUMNS
        if column != "valorMedida"
    ]

    df = pd.DataFrame(columns=columns)

    with pytest.raises(ValueError, match="valorMedida"):
        validate_required_columns(df)
