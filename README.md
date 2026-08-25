# Algorithmic Trading & Portfolio Research Platform

A lightweight research platform for testing systematic trading ideas, portfolio construction, and risk metrics on historical market data.

## Problem Statement

Quantitative research often needs a repeatable workflow to turn price data into signals, positions, portfolio returns, and risk statistics. This project provides that workflow in a small, readable codebase without relying on a complicated trading framework.

## Approach

1. Generate or load daily OHLC-style price data.
2. Build trading signals from simple quantitative rules.
3. Convert signals into positions with a one-period execution lag to reduce look-ahead bias.
4. Backtest strategy and benchmark returns.
5. Calculate portfolio performance and risk metrics.
6. Produce a research report and equity-curve plot.

### Strategies

- **Momentum:** long when the short moving average is above the long moving average.
- **Mean Reversion:** long when price falls sufficiently below its rolling mean.
- **Buy & Hold:** benchmark.

### Risk / Performance Metrics

- Total return
- Annualized return
- Annualized volatility
- Sharpe ratio
- Maximum drawdown
- Calmar ratio
- Number of trades

## Key Insights

- Signal generation and portfolio construction are separated, making strategies easy to replace.
- Positions are shifted by one trading day before calculating P&L, explicitly avoiding same-day look-ahead.
- Transaction costs are included in the backtest.
- The portfolio layer makes the project relevant to both quantitative research and production-oriented software engineering.
- Synthetic data is included so the repository runs immediately without API keys.

## Tech Stack

- Python 3.10+
- NumPy
- Pandas
- Matplotlib
- Pytest

## Project Structure

```text
algorithmic-trading-and-portfolio-research-platform/
├── src/
│   └── trading_platform/
│       ├── __init__.py
│       ├── data.py
│       ├── strategies.py
│       ├── backtester.py
│       ├── metrics.py
│       └── research.py
├── tests/
│   ├── test_backtester.py
│   └── test_metrics.py
├── outputs/
├── main.py
├── requirements.txt
└── README.md
```

## How to Run

```bash
git clone https://github.com/JaiperumalJayaraman/algorithmic-trading-and-portfolio-research-platform.git
cd algorithmic-trading-and-portfolio-research-platform
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
python main.py
```

The program prints a research summary and creates:

```text
outputs/equity_curve.png
outputs/research_report.csv
```

## Run Tests

```bash
pytest -q
```

## Example Research Output

The exact numbers depend on the generated price path. The report compares Momentum, Mean Reversion, and Buy & Hold using the same data and transaction-cost assumptions.

## Limitations

This is an educational research/backtesting platform, not a live trading system. It does not provide broker connectivity, real-time execution, market impact modelling, or investment advice.
