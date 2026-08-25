from __future__ import annotations

import numpy as np
import pandas as pd


def generate_price_data(n: int = 1000, seed: int = 42) -> pd.DataFrame:
    """Generate reproducible synthetic daily prices for local research."""
    rng = np.random.default_rng(seed)
    dates = pd.bdate_range("2022-01-03", periods=n)
    returns = rng.normal(0.0003, 0.012, n)
    prices = 100 * np.exp(np.cumsum(returns))
    return pd.DataFrame({"price": prices}, index=dates)
