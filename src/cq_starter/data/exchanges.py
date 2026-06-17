from datetime import datetime, timezone
from pathlib import Path

import ccxt
import pandas as pd

from cq_starter.data.cache import cache_path, read_cache, write_cache


OHLCV_COLUMNS = ["timestamp", "open", "high", "low", "close", "volume"]


def fetch_ohlcv(
    exchange_id: str = "binance",
    symbol: str = "BTC/USDT",
    timeframe: str = "1d",
    since: str | datetime | None = "2021-01-01",
    limit: int = 1000,
    cache_dir: str | Path = "data/cache",
    refresh: bool = False,
) -> pd.DataFrame:
    """Fetch OHLCV candles and cache the result locally."""
    path = cache_path(cache_dir, exchange_id, symbol, timeframe)
    if not refresh:
        cached = read_cache(path)
        if cached is not None:
            return cached

    exchange_class = getattr(ccxt, exchange_id)
    exchange = exchange_class({"enableRateLimit": True})
    since_ms = _to_milliseconds(exchange, since)

    rows = exchange.fetch_ohlcv(symbol, timeframe=timeframe, since=since_ms, limit=limit)
    df = pd.DataFrame(rows, columns=OHLCV_COLUMNS)
    df["timestamp"] = pd.to_datetime(df["timestamp"], unit="ms", utc=True)
    df = df.set_index("timestamp").sort_index()
    df = df.astype(float)
    write_cache(df, path)
    return df


def _to_milliseconds(exchange: ccxt.Exchange, value: str | datetime | None) -> int | None:
    if value is None:
        return None
    if isinstance(value, datetime):
        dt = value if value.tzinfo else value.replace(tzinfo=timezone.utc)
        return int(dt.timestamp() * 1000)
    return exchange.parse8601(value)

