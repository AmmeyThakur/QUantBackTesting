from src.data.loader import load_market_data
from src.data.handler import MarketDataHandler
from src.core.engine import BacktestEngine
from src.strategies.moving_average import BuyAndHoldStrategy


if __name__ == "__main__":
    symbol = "BTC-USD"

    df = load_market_data(symbol)
    data_handler = MarketDataHandler(symbol=symbol, df=df)

    strategy = BuyAndHoldStrategy()
    engine = BacktestEngine(data_handler=data_handler, strategy=strategy)

    signals = engine.run()
    print(df.index.min(), df.index.max())


    print(f"Total signals: {len(signals)}")
    if signals:
        print("First signal:", signals[0])
        print("Last signal :", signals[-1])
