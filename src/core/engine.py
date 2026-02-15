from __future__ import annotations

from typing import List, Optional

from src.core.events import MarketEvent, SignalEvent
from src.data.handler import MarketDataHandler
from src.strategies.base import Strategy


class BacktestEngine:
    """
    Minimal event-driven backtest engine:
    MarketDataHandler -> Strategy -> SignalEvents
    """

    def __init__(self, data_handler: MarketDataHandler, strategy: Strategy):
        self.data_handler = data_handler
        self.strategy = strategy
        self.signals: List[SignalEvent] = []

    def run(self, max_steps: Optional[int] = None) -> List[SignalEvent]:
        """
        Runs the backtest until market data is exhausted (or max_steps reached).
        """
        steps = 0

        while True:
            market_event: Optional[MarketEvent] = self.data_handler.get_next_event()
            if market_event is None:
                break

            signal = self.strategy.on_market_event(market_event)
            if signal is not None:
                self.signals.append(signal)

            steps += 1
            if max_steps is not None and steps >= max_steps:
                break

        return self.signals
