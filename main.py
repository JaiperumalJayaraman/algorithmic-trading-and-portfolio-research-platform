from src.trading_platform.data import generate_price_data
from src.trading_platform.research import run_research
from src.trading_platform.strategies import buy_and_hold_signal, mean_reversion_signal, momentum_signal


def main() -> None:
    data = generate_price_data()
    prices = data["price"]
    strategies = {
        "Momentum": momentum_signal(prices),
        "Mean Reversion": mean_reversion_signal(prices),
        "Buy & Hold": buy_and_hold_signal(prices),
    }
    report = run_research(prices, strategies)
    print("\nResearch Results\n")
    print(report.round(4).to_string())
    print("\nSaved outputs/equity_curve.png and outputs/research_report.csv")


if __name__ == "__main__":
    main()
