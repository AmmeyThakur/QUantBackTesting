from __future__ import annotations

from dataclasses import asdict
from typing import Iterator, Optional

import pandas as pd

from src.core.events import MarketEvent


class MarketDataHandler:
    """
    Replays historical market data as a stream of MarketEvents.
    Think: "feed one new bar at a time".
    """

    def __init__(self, symbol: str, df: pd.DataFrame):
        if df is None or df.empty:
            raise ValueError("MarketDataHandler requires a non-empty DataFrame")

        self.symbol = symbol
        self.df = df

        # Create an iterator over (timestamp, row)
        self._iter: Iterator = iter(self.df.iterrows())

    def get_next_event(self) -> Optional[MarketEvent]:
        """
        Returns the next MarketEvent, or None when data is exhausted.
        """
        try:
            ts, row = next(self._iter)
        except StopIteration:
            return None

        # row is a pandas Series; access by standardized column names
        return MarketEvent(
            timestamp=ts,
            symbol=self.symbol,
            open=float(row["open"]),
            high=float(row["high"]),
            low=float(row["low"]),
            close=float(row["close"]),
            volume=float(row["volume"]),
        )
