from dataclasses import dataclass
from datetime import datetime
from typing import Literal


class Event:
    """Base class for all events."""
    pass


@dataclass(frozen=True)
class MarketEvent(Event):
    timestamp: datetime
    symbol: str
    open: float
    high: float
    low: float
    close: float
    volume: float


@dataclass(frozen=True)
class SignalEvent(Event):
    timestamp: datetime
    symbol: str
    signal_type: Literal["BUY", "SELL"]


@dataclass(frozen=True)
class OrderEvent(Event):
    timestamp: datetime
    symbol: str
    side: Literal["BUY", "SELL"]
    quantity: float


@dataclass(frozen=True)
class FillEvent(Event):
    timestamp: datetime
    symbol: str
    side: Literal["BUY", "SELL"]
    quantity: float
    fill_price: float
    fee: float
