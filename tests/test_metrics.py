import pandas as pd

from src.trading_platform.metrics import performance_metrics


def test_metrics_are_computed():
    returns = pd.Series([0.01, -0.005, 0.02, 0.0])
    metrics = performance_metrics(returns)
    assert metrics["total_return"] > 0
    assert "sharpe_ratio" in metrics
    assert "max_drawdown" in metrics
