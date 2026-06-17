import pandas as pd

from cq_starter.features.returns import zscore


def funding_zscore(funding_rate: pd.Series, window: int = 30) -> pd.Series:
    """Standardize funding rates to make extreme readings easier to compare."""
    funding_rate = funding_rate.rename("funding_rate")
    return zscore(funding_rate, window=window)

