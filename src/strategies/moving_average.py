from typing import Optional

from src.core.events import MarketEvent, SignalEvent
from src.strategies.base import Strategy


class BuyAndHoldStrategy(Strategy):
    """
    Buys once on the first market event and holds forever.
    """

    def __init__(self):
        self.has_bought = False

    def on_market_event(self, event: MarketEvent) -> Optional[SignalEvent]:
        if not self.has_bought:
            self.has_bought = True
            return SignalEvent(
                timestamp=event.timestamp,
                symbol=event.symbol,
                signal_type="BUY",
            )
        return None
