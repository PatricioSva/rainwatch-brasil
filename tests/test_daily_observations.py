
"""Tests for daily rainfall observation summaries."""

import pandas as pd
import pytest

from src.daily_observations import build_daily_summary


def sample_dataset():
    return pd.DataFrame({
        "municipio": ["JOAO PESSOA"] * 4,
        "codEstacao": ["001", "001", "001", "002"],
        "uf": ["PB"] * 4,
        "nomeEstacao": ["Station A", "Station A", "Station A", "Station B"],
        "latitude": [-7.1] * 4,
        "longitude": [-34.8] * 4,
        "datahora": [
            "2025-11-13 08:00:00",
            "2025-11-13 09:00:00",
            "2025-11-14 08:00:00",
            "2025-11-13 08:00:00",
        ],
        "valorMedida": [0.0, 2.4, 0.0, 1.2],
    })


def test_groups_observations_by_station_and_day():
    df = sample_dataset()

    summary = build_daily_summary(df)

    assert len(summary) == 3

    first_day = summary[
        (summary["codEstacao"] == "001")
        & (summary["date_utc"] == "2025-11-13")
    ].iloc[0]

    assert first_day["records"] == 2
    assert first_day["positive_readings"] == 1
    assert first_day["maximum_reading"] == 2.4


def test_does_not_modify_original_dataframe():
    df = sample_dataset()
    original = df.copy(deep=True)

    build_daily_summary(df)

    pd.testing.assert_frame_equal(df, original)


def test_rejects_negative_measurements():
    df = sample_dataset()
    df.loc[0, "valorMedida"] = -1.0

    with pytest.raises(ValueError, match="Negative rainfall"):
        build_daily_summary(df)
