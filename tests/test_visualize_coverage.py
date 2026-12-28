
"""Tests for daily reporting visualizations."""

import pandas as pd
import pytest

from src.visualize_coverage import (
    build_reporting_matrix,
    save_coverage_chart,
)


def sample_daily_data():
    return pd.DataFrame({
        "codEstacao": ["001", "001", "002"],
        "nomeEstacao": ["Station A", "Station A", "Station B"],
        "date_utc": [
            "2025-11-01",
            "2025-11-03",
            "2025-11-02",
        ],
        "records": [24, 20, 12],
    })


def test_includes_days_without_records():
    daily = sample_daily_data()

    matrix = build_reporting_matrix(daily)

    assert matrix.shape == (2, 3)

    assert matrix.loc[
        ("001", "Station A"),
        pd.Timestamp("2025-11-02"),
    ] == 0

    assert matrix.loc[
        ("002", "Station B"),
        pd.Timestamp("2025-11-02"),
    ] == 12


def test_rejects_duplicate_station_dates():
    daily = sample_daily_data()

    duplicate = daily.iloc[[0]].copy()

    daily = pd.concat(
        [daily, duplicate],
        ignore_index=True,
    )

    with pytest.raises(ValueError, match="Duplicate station-date"):
        build_reporting_matrix(daily)


def test_creates_png_file(tmp_path):
    daily = sample_daily_data()
    matrix = build_reporting_matrix(daily)

    destination = tmp_path / "figures" / "coverage.png"

    save_coverage_chart(matrix, destination)

    assert destination.is_file()
    assert destination.stat().st_size > 0
