import numpy as np
import pandas as pd


def performance_summary(
    strategy_return: pd.Series,
    periods_per_year: int = 365,
) -> dict[str, float]:
    strategy_return = strategy_return.dropna()
    if strategy_return.empty:
        raise ValueError("strategy_return must contain at least one value")

    equity = (1 + strategy_return).cumprod()
    years = len(strategy_return) / periods_per_year
    total_return = equity.iloc[-1] - 1
    cagr = equity.iloc[-1] ** (1 / years) - 1 if years > 0 else np.nan
    volatility = strategy_return.std() * np.sqrt(periods_per_year)
    sharpe = strategy_return.mean() / strategy_return.std() * np.sqrt(periods_per_year)
    drawdown = equity / equity.cummax() - 1
    win_rate = (strategy_return > 0).mean()

    return {
        "total_return": float(total_return),
        "cagr": float(cagr),
        "volatility": float(volatility),
        "sharpe": float(sharpe) if np.isfinite(sharpe) else np.nan,
        "max_drawdown": float(drawdown.min()),
        "win_rate": float(win_rate),
    }

