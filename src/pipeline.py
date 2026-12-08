"""Main pipeline: load raw data, clean it, save processed output."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"


def load(name: str) -> pd.DataFrame:
    return pd.read_csv(RAW / name)


def clean(df: pd.DataFrame) -> pd.DataFrame:
    df = df.drop_duplicates()
    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]
    return df


def main() -> None:
    PROCESSED.mkdir(parents=True, exist_ok=True)
    for f in RAW.glob("*.csv"):
        clean(load(f.name)).to_csv(PROCESSED / f.name, index=False)
        print(f"cleaned {f.name}")


if __name__ == "__main__":
    main()
