import pandas as pd

from cq_starter.backtest import run_backtest


def test_backtest_uses_next_bar_execution() -> None:
    close = pd.Series([100, 110, 121], index=pd.date_range("2024-01-01", periods=3))
    signal = pd.Series([1, 1, 1], index=close.index)

    result = run_backtest(close, signal, fee_bps=0)

    assert result["executed_position"].tolist() == [0, 1, 1]
    assert result["strategy_return"].round(4).tolist() == [0, 0.1, 0.1]


def test_backtest_applies_turnover_fee() -> None:
    close = pd.Series([100, 100], index=pd.date_range("2024-01-01", periods=2))
    signal = pd.Series([1, 1], index=close.index)

    result = run_backtest(close, signal, fee_bps=10)

    assert result["strategy_return"].tolist() == [0, -0.001]

