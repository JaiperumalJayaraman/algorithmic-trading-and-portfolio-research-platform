import pandas as pd

from src.trading_platform.backtester import backtest


def test_backtest_uses_lagged_position():
    prices = pd.Series([100.0, 110.0, 110.0], index=pd.date_range("2025-01-01", periods=3))
    signal = pd.Series([1.0, 1.0, 0.0], index=prices.index)
    result = backtest(prices, signal, transaction_cost=0.0)
    assert result.loc[prices.index[1], "position"] == 1.0
    assert result.loc[prices.index[0], "strategy_returns"] == 0.0


def test_equity_exists():
    prices = pd.Series([100.0, 101.0, 102.0])
    signal = pd.Series([1.0, 1.0, 1.0])
    result = backtest(prices, signal, transaction_cost=0.0)
    assert result["equity"].iloc[-1] > 1.0
