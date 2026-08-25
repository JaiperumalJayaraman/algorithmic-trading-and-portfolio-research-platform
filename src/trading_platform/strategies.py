from __future__ import annotations

import pandas as pd


def momentum_signal(prices: pd.Series, short: int = 20, long: int = 100) -> pd.Series:
    """Long when short moving average is above long moving average."""
    fast = prices.rolling(short).mean()
    slow = prices.rolling(long).mean()
    return (fast > slow).astype(float)


def mean_reversion_signal(prices: pd.Series, window: int = 20, threshold: float = -0.02) -> pd.Series:
    """Long when price is sufficiently below its rolling mean."""
    mean = prices.rolling(window).mean()
    deviation = prices / mean - 1
    return (deviation < threshold).astype(float)


def buy_and_hold_signal(prices: pd.Series) -> pd.Series:
    """Always hold the asset."""
    return pd.Series(1.0, index=prices.index)
