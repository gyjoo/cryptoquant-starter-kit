# 01 Price Data

Use this as the first notebook outline.

```python
from cq_starter.data import fetch_ohlcv

ohlcv = fetch_ohlcv("binance", "BTC/USDT", "1d", since="2021-01-01")
ohlcv.tail()
```

Questions to explore:

- Are timestamps continuous?
- Are there missing candles?
- How large are daily returns?
- Does volume have obvious outliers?

