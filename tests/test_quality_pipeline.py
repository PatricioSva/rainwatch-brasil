
"""Integration tests for the station quality pipeline."""

import pandas as pd
import pytest

from src.quality_pipeline import generate_quality_report


def test_pipeline_exports_station_report(tmp_path):
    source = tmp_path / "rainfall.csv"
    destination = tmp_path / "processed" / "report.csv"

    source.write_text(
        "municipio;codEstacao;uf;nomeEstacao;latitude;"
        "longitude;datahora;valorMedida\n"
        "JOAO PESSOA;001;PB;Teste;-7,166;-34,882;"
        "2025-11-01 00:00:00;0,00\n"
        "JOAO PESSOA;001;PB;Teste;-7,166;-34,882;"
        "2025-11-01 01:00:00;1,20\n"
        "JOAO PESSOA;001;PB;Teste;-7,166;-34,882;"
        "2025-11-01 03:00:00;0,00\n",
        encoding="utf-8-sig",
    )

    report = generate_quality_report(source, destination)

    assert destination.is_file()
    assert report.loc[0, "records"] == 3
    assert report.loc[0, "gaps_over_60_min"] == 1
    assert report.loc[0, "largest_gap_minutes"] == 120.0

    saved_report = pd.read_csv(destination)

    assert len(saved_report) == 1
    assert saved_report.loc[0, "gaps_over_60_min"] == 1


def test_pipeline_rejects_invalid_dataset(tmp_path):
    source = tmp_path / "invalid.csv"
    destination = tmp_path / "processed" / "report.csv"

    source.write_text(
        "municipio;codEstacao;uf;nomeEstacao;latitude;"
        "longitude;datahora\n"
        "JOAO PESSOA;001;PB;Teste;-7,166;-34,882;"
        "2025-11-01 00:00:00\n",
        encoding="utf-8-sig",
    )

    with pytest.raises(ValueError, match="valorMedida"):
        generate_quality_report(source, destination)

    assert not destination.exists()
