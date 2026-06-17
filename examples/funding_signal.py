import pandas as pd

from cq_starter.backtest import performance_summary, run_backtest
from cq_starter.features import funding_zscore


def main() -> None:
    dates = pd.date_range("2024-01-01", periods=240, freq="D", tz="UTC")
    close = pd.Series(range(100, 340), index=dates, name="close")
    funding = pd.Series([0.0001, 0.0002, -0.0001, -0.0004] * 60, index=dates)

    signal = (funding_zscore(funding, window=30) < -1).astype(int)
    result = run_backtest(close, signal, fee_bps=5)
    summary = performance_summary(result["strategy_return"])

    print("Toy funding signal")
    for key, value in summary.items():
        print(f"{key:>16}: {value:.4f}")


if __name__ == "__main__":
    main()

