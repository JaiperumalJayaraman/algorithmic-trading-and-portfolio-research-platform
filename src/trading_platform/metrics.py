from __future__ import annotations

import numpy as np
import pandas as pd


def performance_metrics(strategy_returns: pd.Series) -> dict[str, float]:
    """Return standard annualized performance and risk statistics."""
    r = strategy_returns.dropna()
    if len(r) == 0:
        return {"total_return": 0.0, "annualized_return": 0.0, "annualized_volatility": 0.0, "sharpe_ratio": 0.0, "max_drawdown": 0.0, "calmar_ratio": 0.0}

    equity = (1 + r).cumprod()
    total_return = float(equity.iloc[-1] - 1)
    years = len(r) / 252
    annualized_return = float(equity.iloc[-1] ** (1 / years) - 1) if years > 0 else 0.0
    volatility = float(r.std(ddof=1) * np.sqrt(252))
    sharpe = float((r.mean() / r.std(ddof=1)) * np.sqrt(252)) if r.std(ddof=1) > 0 else 0.0
    drawdown = equity / equity.cummax() - 1
    max_drawdown = float(drawdown.min())
    calmar = float(annualized_return / abs(max_drawdown)) if max_drawdown < 0 else 0.0

    return {
        "total_return": total_return,
        "annualized_return": annualized_return,
        "annualized_volatility": volatility,
        "sharpe_ratio": sharpe,
        "max_drawdown": max_drawdown,
        "calmar_ratio": calmar,
    }
