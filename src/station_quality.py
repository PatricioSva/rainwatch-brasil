
"""Station-level rainfall data quality assessment."""

import pandas as pd


def build_station_quality_report(df: pd.DataFrame) -> pd.DataFrame:
    """Summarize observation counts and reporting gaps by station."""

    required = {
        "codEstacao",
        "nomeEstacao",
        "datahora",
        "valorMedida",
    }

    missing = required - set(df.columns)

    if missing:
        raise ValueError(
            f"Missing columns: {', '.join(sorted(missing))}"
        )

    if df.empty:
        raise ValueError("The dataset contains no observations.")

    ordered = df.copy()

    ordered["timestamp"] = pd.to_datetime(
        ordered["datahora"],
        errors="raise",
    )

    ordered = ordered.sort_values(
        ["codEstacao", "timestamp"]
    )

    ordered["gap_minutes"] = (
        ordered.groupby("codEstacao")["timestamp"]
        .diff()
        .dt.total_seconds()
        .div(60)
    )

    report = (
        ordered.groupby(
            ["codEstacao", "nomeEstacao"],
            as_index=False,
        )
        .agg(
            records=("timestamp", "size"),
            first_observation=("timestamp", "min"),
            last_observation=("timestamp", "max"),
            gaps_over_60_min=(
                "gap_minutes",
                lambda values: int((values > 60).sum()),
            ),
            largest_gap_minutes=("gap_minutes", "max"),
        )
    )

    report["largest_gap_minutes"] = (
        report["largest_gap_minutes"].fillna(0.0)
    )

    return report.sort_values("codEstacao").reset_index(drop=True)
