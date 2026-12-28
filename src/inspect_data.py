from pathlib import Path
import pandas as pd

file_path = Path("data/raw/data.csv")

df = pd.read_csv(
    file_path,
    sep=";",
    encoding="utf-8-sig",
    decimal=","
)

print("Dataset dimensions:", df.shape)
print("\nColumn names:", df.columns.tolist())
print("\nFirst records:")
print(df.head(5))
print("\nData types:")
print(df.dtypes)
print("\nMissing values by column:")
print(df.isna().sum())

print("\nNumber of monitoring stations:")
print(df["codEstacao"].nunique())

print("\nDuplicate station-timestamp pairs:")
print(
    df.duplicated(
        subset=["codEstacao", "datahora"]
    ).sum()
)
df["timestamp"] = pd.to_datetime(
    df["datahora"],
    errors="coerce"
)

print("\nInvalid timestamps:")
print(df["timestamp"].isna().sum())

print("\nFirst timestamp:")
print(df["timestamp"].min())

print("\nLast timestamp:")
print(df["timestamp"].max())
print("\nRecords per monitoring station:")

print(
    df.groupby(["codEstacao", "nomeEstacao"])
    .size()
    .sort_values(ascending=False)
)
print("\nStation coverage:")

coverage = (
    df.groupby(["codEstacao", "nomeEstacao"])["timestamp"]
    .agg(["min", "max", "count"])
)

print(coverage)
ordered = df.sort_values(
    ["codEstacao", "timestamp"]
).copy()

ordered["interval_minutes"] = (
    ordered.groupby("codEstacao")["timestamp"]
    .diff()
    .dt.total_seconds()
    / 60
)

print("\nIntervals between measurements:")

print(
    ordered.groupby(
        ["codEstacao", "nomeEstacao"]
    )["interval_minutes"].agg(
        ["min", "median", "max"]
    )
)

print("\nMost common intervals:")

print(
    ordered["interval_minutes"]
    .value_counts()
    .head(10)
)
gaps = ordered.loc[
    ordered["interval_minutes"] > 60
].copy()

print("\nIntervals longer than 60 minutes:")
print(
    gaps.groupby("nomeEstacao")
    .size()
    .sort_values(ascending=False)
)

print("\nLargest reporting gaps:")
print(
    gaps.nlargest(10, "interval_minutes")[
        ["nomeEstacao", "timestamp", "interval_minutes"]
    ].to_string(index=False)
)
rainfall = df["valorMedida"]

print("\nRainfall measurement statistics:")
print(rainfall.describe())

print("\nMeasurement categories:")
print("Negative:", (rainfall < 0).sum())
print("Zero:", (rainfall == 0).sum())
print("Positive:", (rainfall > 0).sum())

print("\nRainfall measurements by station:")

print(
    df.groupby("nomeEstacao")["valorMedida"]
    .agg(
        records="count",
        minimum="min",
        median="median",
        maximum="max"
    )
)
positive = df.loc[df["valorMedida"] > 0].copy()

print("\nPositive rainfall records by station:")

print(
    positive.groupby("nomeEstacao")
    .size()
    .sort_values(ascending=False)
)

print("\nTop 10 positive measurements:")

print(
    positive.nlargest(10, "valorMedida")[
        ["nomeEstacao", "timestamp", "valorMedida"]
    ].to_string(index=False)
)   