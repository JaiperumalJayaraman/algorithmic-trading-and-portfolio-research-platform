from __future__ import annotations

import pandas as pd


def backtest(
    prices: pd.Series,
    signal: pd.Series,
    transaction_cost: float = 0.0005,
) -> pd.DataFrame:
    """Backtest a long/flat strategy with next-day execution and costs."""
    returns = prices.pct_change().fillna(0.0)
    positions = signal.shift(1).fillna(0.0)
    turnover = positions.diff().abs().fillna(positions.abs())
    strategy_returns = positions * returns - turnover * transaction_cost
    equity = (1.0 + strategy_returns).cumprod()
    return pd.DataFrame(
        {
            "price": prices,
            "signal": signal,
            "position": positions,
            "returns": returns,
            "strategy_returns": strategy_returns,
            "equity": equity,
        }
    )
