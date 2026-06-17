import numpy as np
import pandas as pd


def log_returns(price: pd.Series) -> pd.Series:
    return np.log(price).diff().rename("log_return")


def moving_average(price: pd.Series, window: int) -> pd.Series:
    return price.rolling(window).mean().rename(f"ma_{window}")


def realized_volatility(returns: pd.Series, window: int = 30, periods_per_year: int = 365) -> pd.Series:
    return returns.rolling(window).std() * np.sqrt(periods_per_year)


def zscore(series: pd.Series, window: int = 30) -> pd.Series:
    rolling = series.rolling(window)
    return ((series - rolling.mean()) / rolling.std()).rename(f"{series.name or 'value'}_zscore")

