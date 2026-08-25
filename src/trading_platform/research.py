from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from .backtester import backtest
from .metrics import performance_metrics


def run_research(prices: pd.Series, strategies: dict[str, pd.Series], output_dir: str = "outputs") -> pd.DataFrame:
    """Run all strategies and save a compact research report and equity curve."""
    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)
    rows = []
    curves = {}

    for name, signal in strategies.items():
        result = backtest(prices, signal)
        metrics = performance_metrics(result["strategy_returns"])
        metrics["trades"] = int(result["position"].diff().abs().fillna(0).sum())
        metrics["strategy"] = name
        rows.append(metrics)
        curves[name] = result["equity"]

    report = pd.DataFrame(rows).set_index("strategy")
    report.to_csv(output / "research_report.csv")

    plt.figure(figsize=(10, 6))
    for name, curve in curves.items():
        plt.plot(curve.index, curve.values, label=name)
    plt.title("Algorithmic Trading Strategy Equity Curves")
    plt.xlabel("Date")
    plt.ylabel("Portfolio Value")
    plt.legend()
    plt.tight_layout()
    plt.savefig(output / "equity_curve.png", dpi=150)
    plt.close()
    return report
