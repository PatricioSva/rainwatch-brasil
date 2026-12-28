from src.data_loader import load_rainfall_csv


def test_load_rainfall_csv(tmp_path):
    sample_file = tmp_path / "sample.csv"

    sample_file.write_text(
        "municipio;codEstacao;uf;nomeEstacao;latitude;longitude;datahora;valorMedida\n"
        "JOÃO PESSOA;001;PB;Teste;-7,166;-34,882;2025-11-01 00:00:00;0,00\n"
        "JOÃO PESSOA;001;PB;Teste;-7,166;-34,882;2025-11-01 01:00:00;2,40\n",
        encoding="utf-8-sig"
    )

    df = load_rainfall_csv(sample_file)
    assert df.shape == (2, 8)
    assert df.loc[1, "valorMedida"] == 2.4
    # Escreva suas duas verificações aqui.