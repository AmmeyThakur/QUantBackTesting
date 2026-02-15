from abc import ABC, abstractmethod
from typing import Optional

from src.core.events import MarketEvent, SignalEvent


class Strategy(ABC):
    """
    Abstract base class for all trading strategies.
    Strategies consume MarketEvents and produce SignalEvents.
    """

    @abstractmethod
    def on_market_event(self, event: MarketEvent) -> Optional[SignalEvent]:
        """
        Called whenever a new MarketEvent is received.

        Parameters
        ----------
        event : MarketEvent
            The latest market data event

        Returns
        -------
        Optional[SignalEvent]
            A trading signal or None
        """
        pass
