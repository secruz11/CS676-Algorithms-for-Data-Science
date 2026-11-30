from pathlib import Path
import pandas as pd

DATA_PATH = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "bakery_transactions.csv"
)


def load_data(path=DATA_PATH):
    df = pd.read_csv(path)

    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    required = {"transaction", "item", "date_time"}

    if not required.issubset(df.columns):
        raise ValueError(
            f"Expected columns {required}. "
            f"Found: {list(df.columns)}"
        )

    df = df.dropna(
        subset=["transaction", "item", "date_time"]
    ).copy()

    df["item"] = df["item"].astype(str).str.strip()

    df = df[
        ~df["item"].str.lower().isin(["none", ""])
    ].copy()

    df["date_time"] = pd.to_datetime(
        df["date_time"], format="%d-%m-%Y %H:%M", errors="coerce"
    )

    df = df.dropna(subset=["date_time"])

    df["date"] = df["date_time"].dt.normalize()
    df["hour"] = df["date_time"].dt.hour
    df["day"] = df["date_time"].dt.day_name()

    return df.sort_values("date_time").reset_index(drop=True)


if __name__ == "__main__":
    df = load_data()

    print("First five rows:")
    print(df.head())

    print("\nDataset shape:", df.shape)
    print("\nColumns:", df.columns.tolist())
    print("\nTransactions:", df["transaction"].nunique())
    print("\nUnique products:", df["item"].nunique())
    print("\nMissing values:")
    print(df.isna().sum())
    print("\nTop products:")
    print(df["item"].value_counts().head(10))
