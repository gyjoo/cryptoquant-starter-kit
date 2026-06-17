import pandas as pd

from cq_starter.backtest import performance_summary


def test_performance_summary_contains_core_metrics() -> None:
    returns = pd.Series([0.01, -0.02, 0.03, 0.01])

    summary = performance_summary(returns, periods_per_year=365)

    assert set(summary) == {
        "total_return",
        "cagr",
        "volatility",
        "sharpe",
        "max_drawdown",
        "win_rate",
    }
    assert summary["max_drawdown"] <= 0

