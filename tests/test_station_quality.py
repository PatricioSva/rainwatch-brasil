
"""Tests for station-level data quality reporting."""

import pandas as pd
import pytest

from src.station_quality import build_station_quality_report


def test_identifies_reporting_gaps():
    df = pd.DataFrame({
        "codEstacao": ["001", "001", "001"],
        "nomeEstacao": ["Test Station"] * 3,
        "datahora": [
            "2025-11-01 00:00:00",
            "2025-11-01 01:00:00",
            "2025-11-01 03:00:00",
        ],
        "valorMedida": [0.0, 1.2, 0.0],
    })

    report = build_station_quality_report(df)

    assert report.loc[0, "records"] == 3
    assert report.loc[0, "gaps_over_60_min"] == 1
    assert report.loc[0, "largest_gap_minutes"] == 120.0


def test_keeps_stations_separate():
    df = pd.DataFrame({
        "codEstacao": ["001", "002"],
        "nomeEstacao": ["Station A", "Station B"],
        "datahora": [
            "2025-11-01 00:00:00",
            "2025-11-01 05:00:00",
        ],
        "valorMedida": [0.0, 2.0],
    })

    report = build_station_quality_report(df)

    assert len(report) == 2
    assert report["gaps_over_60_min"].sum() == 0
    assert report["largest_gap_minutes"].sum() == 0


def test_rejects_empty_dataset():
    df = pd.DataFrame()

    with pytest.raises(ValueError, match="Missing columns"):
        build_station_quality_report(df)
