import pandas as pd
from pathlib import Path

REQUIRED_COLUMNS = {"open", "high", "low", "close", "volume"}


COLUMN_MAPPING = {
    "timeopen": "timestamp",
    "priceopen": "open",
    "pricehigh": "high",
    "pricelow": "low",
    "priceclose": "close",
    "volume": "volume",
}


def load_market_data(symbol: str, data_dir: str = "data/raw") -> pd.DataFrame:
    file_path = Path(data_dir) / f"{symbol}.csv"

    if not file_path.exists():
        raise FileNotFoundError(f"Market data file not found: {file_path}")

    df = pd.read_csv(file_path)

    if df.empty:
        raise ValueError("Market data file is empty")

    # Normalize column names
    df.columns = [c.lower() for c in df.columns]

    # Rename to standard OHLCV
    df = df.rename(columns=COLUMN_MAPPING)

    # Validate required columns
    if not REQUIRED_COLUMNS.issubset(df.columns):
        missing = REQUIRED_COLUMNS - set(df.columns)
        raise ValueError(f"Missing required columns: {missing}")

    # Handle timestamp
    if "timestamp" not in df.columns:
        raise ValueError("No timestamp column after mapping")

    df["timestamp"] = pd.to_datetime(df["timestamp"], unit="ms", utc=True)
    df.set_index("timestamp", inplace=True)

    # Sort + clean
    df = df.sort_index()
    df = df[~df.index.duplicated(keep="first")]
    df = df.ffill()

    return df
