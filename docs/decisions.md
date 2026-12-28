
# Technical Decisions

## 1. Dataset Overview

RainWatch Brasil uses historical rainfall measurements published by Cemaden (Brazil's National Center for Monitoring and Early Warning of Natural Disasters).

The initial dataset covers João Pessoa, Paraíba, from November 1 to November 30, 2025.

- **Source:** Cemaden — Historical Rainfall Data
- **Source URL:** https://mapainterativo.cemaden.gov.br/
- **Original file:** `data/raw/data.csv`
- **Records:** 2,903
- **Columns:** 8
- **Monitoring stations:** 5

The original dataset is preserved without modifications to maintain traceability and reproducibility.

## 2. Initial Data Quality Assessment

The initial inspection was performed using Python and Pandas.

No missing values, invalid timestamps, negative rainfall measurements, or duplicate station-timestamp pairs were identified.

However, the monitoring stations show differences in reporting frequency and data availability.

### Station Coverage

| Station | Records |
|---|---:|
| Bairro do Cristo | 737 |
| Cuiá | 731 |
| Grotão | 720 |
| Altiplano | 703 |
| Manaíra | 12 |

Manaíra has substantially fewer observations than the other stations, limiting its usefulness for comparisons over the entire month.

## 3. Reporting Intervals

Most consecutive measurements are separated by 60 minutes, although shorter intervals also occur.

The inspection identified 76 intervals longer than 60 minutes:

- Altiplano: 68
- Manaíra: 6
- Bairro do Cristo: 1
- Cuiá: 1

Grotão had no intervals longer than 60 minutes within its available records.

These intervals indicate gaps in the downloaded observations. They do not, by themselves, establish equipment failure or communication problems.

## 4. Rainfall Observations

Of the 2,903 records:

- 2,846 reported zero rainfall.
- 57 reported positive rainfall.
- None contained negative values.

The highest recorded measurement was 6.6 mm at Altiplano.

Several of the largest measurements occurred on November 13 and 14, 2025, across different stations.

These findings are preliminary and require further temporal analysis before identifying individual rainfall events or comparing accumulated precipitation between locations.

## 5. Data Processing Decisions

The following principles will guide development:

1. Preserve original files in `data/raw/`.
2. Keep data loading separate from cleaning and validation.
3. Flag reporting gaps without automatically removing observations.
4. Do not replace missing measurements with zero.
5. Evaluate station coverage before calculating comparative indicators.
6. Preserve original timestamps and apply explicit timezone handling when necessary.
7. Document all transformations and validate them through automated tests.

## 6. Current Limitations

This initial analysis covers only one month and five monitoring stations in João Pessoa.

The dataset does not provide sufficient evidence to determine flood risk or establish reliable long-term rainfall patterns.

Additional historical records, station metadata, and potentially other environmental variables will be needed for more advanced analyses.

## 7. Implemented Workflow and Future Work

The project now includes reusable loading and validation functions, a station quality report, daily observation summaries, and a chart of daily reporting activity. See the README for execution instructions and output locations. The daily summary does not calculate rainfall accumulation.

The source CSV contains timestamps without an explicit timezone. Daily grouping interprets these timestamps as UTC, consistent with the [Cemaden Interactive Map](https://mapainterativo.cemaden.gov.br/). No local-time conversion is performed.

Potential future work includes examining longer periods and additional municipalities. Such comparisons depend on data availability and quality, as well as the source's terms for reuse.
