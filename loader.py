import re
import sys
import pandas as pd

REQUIRED_COLUMNS = {
    "category",
    "sub_category",
    "region",
    "segment",
    "sales",
    "profit",
    "discount",
    "order_date",
    "ship_date",
    "ship_mode",
}


def _normalize(name: str) -> str:
    name = name.strip().lower()
    name = re.sub(r"[\s\-/]+", "_", name)
    return name


def load(path: str) -> pd.DataFrame:
    try:
        df = pd.read_excel(path)
    except FileNotFoundError:
        raise FileNotFoundError(f"Dataset not found: {path}")
    except Exception as e:
        raise ValueError(f"Failed to read xlsx: {e}")

    df.columns = [_normalize(c) for c in df.columns]

    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(
            f"Missing required columns after normalization: {sorted(missing)}\n"
            f"Found columns: {sorted(df.columns)}"
        )

    df["order_date"] = pd.to_datetime(df["order_date"])
    df["ship_date"] = pd.to_datetime(df["ship_date"])

    return df


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python loader.py <path/to/SuperStore Data.xlsx>")
        sys.exit(1)

    df = load(sys.argv[1])
    print(f"Loaded {len(df):,} rows x {len(df.columns)} columns")
    print(f"Columns: {list(df.columns)}")
