# RainWatch Brasil

A Python project for exploring rainfall observations and assessing reporting quality in data from Brazil's [Cemaden Interactive Map](https://mapainterativo.cemaden.gov.br/). The current dataset covers five stations in João Pessoa, Paraíba, in November 2025. This is a historical data analysis project, not a real-time alert or flood prediction system.

![Illustrative photograph of rain on a residential street](docs/images/chuva-ilustrativa.png)

*Illustrative image. The analysis below uses Cemaden observations.*

## Data and results

The analysis shown here uses 2,903 observations from five Cemaden stations in João Pessoa, Paraíba, from 1–30 November 2025. The original CSV is stored locally at `data/raw/data.csv` and is not distributed in this repository. See the [technical decisions](docs/decisions.md) for the initial findings.

The pipeline validates the required columns, timestamps and non-negative numeric rainfall values, then produces:

- `data/processed/station_quality.csv`: observation counts and intervals longer than 60 minutes for each station.
- `data/processed/daily_observations.csv`: daily counts, positive readings and the maximum recorded measurement for each station.
- `reports/figures/daily_coverage.png`: daily reporting activity by station.

The dataset has 123 station-days with records and 27 without, across five stations and 30 days. Manaíra has only 12 observations; differences in reporting coverage limit comparisons. An interval longer than 60 minutes indicates a gap in the downloaded observations, not necessarily an equipment failure.

![Daily reporting activity by station](reports/figures/daily_coverage.png)

## Run locally
Download the rainfall CSV from the [Cemaden Interactive Map](https://mapainterativo.cemaden.gov.br/) for João Pessoa, Paraíba, November 2025. Save it as `data/raw/data.csv` before running the commands below. The raw and generated CSV files are kept locally and are not included in this repository.

Tested with Python 3.12. From the project root:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m src.validate_dataset
python -m src.quality_pipeline
python -m src.daily_observations
python -m src.visualize_coverage
python -m pytest -q
```

On Windows, activate the environment with `.venv\Scripts\activate` instead. The processing commands overwrite the output files listed above. Run them in order: the chart uses the daily summary. To validate another compatible CSV, use `python -m src.validate_dataset path/to/file.csv`; the quality report also accepts `--input` and `--output` arguments. The loader expects a semicolon-separated, UTF-8 CSV with decimal commas in the Cemaden format.

## Project structure

```text
├── data/raw/          # source data
├── data/processed/    # generated CSV reports
├── docs/              # technical decisions and initial findings
├── reports/figures/   # generated chart
├── src/               # loading, validation, reporting and visualization
└── tests/             # automated tests
```

## Limitations

- This sample covers one month in one municipality; it does not establish long-term patterns or flood risk.
- The daily summary counts observations and reports the maximum reading; it does not calculate daily rainfall accumulation. A day without a record is not assumed to have zero rainfall.
- Timestamps in the CSV have no timezone marker. The daily summary interprets them as UTC, consistent with the [Cemaden map's description of its data](https://mapainterativo.cemaden.gov.br/); no conversion to local time is performed.
- Validation checks required columns, timestamps and measurements; it does not reject duplicate station-timestamp pairs or establish the accuracy of measurements. Dependencies are not pinned, so future versions may behave differently.

Potential future work includes studying longer time spans and additional municipalities, subject to data quality and source terms.

## License

The source code and project documentation are licensed under the [MIT License](LICENSE). The illustrative image in `docs/images/` and the figure in `reports/figures/` are excluded from this license. Cemaden source data is not included in this repository.
