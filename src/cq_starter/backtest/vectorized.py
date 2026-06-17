import pandas as pd


def run_backtest(
    close: pd.Series,
    signal: pd.Series,
    fee_bps: float = 5.0,
) -> pd.DataFrame:
    """Run a long/flat vectorized backtest using next-bar execution."""
    close = close.rename("close").astype(float)
    position = signal.reindex(close.index).fillna(0).clip(lower=0, upper=1).rename("position")
    returns = close.pct_change().fillna(0).rename("asset_return")

    executed_position = position.shift(1).fillna(0).rename("executed_position")
    turnover = executed_position.diff().abs().fillna(executed_position.abs()).rename("turnover")
    fee = turnover * (fee_bps / 10_000)
    strategy_return = (executed_position * returns - fee).rename("strategy_return")
    equity = (1 + strategy_return).cumprod().rename("equity")

    return pd.concat(
        [close, returns, position, executed_position, turnover, strategy_return, equity],
        axis=1,
    )

