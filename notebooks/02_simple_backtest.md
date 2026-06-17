# 02 Simple Backtest

```python
from cq_starter.backtest import performance_summary, run_backtest
from cq_starter.data import fetch_ohlcv
from cq_starter.features import moving_average

ohlcv = fetch_ohlcv("binance", "BTC/USDT", "1d", since="2021-01-01")
close = ohlcv["close"]
signal = (moving_average(close, 50) > moving_average(close, 200)).astype(int)
result = run_backtest(close, signal, fee_bps=5)
performance_summary(result["strategy_return"])
```

Try changing:

- moving average windows
- fee assumptions
- symbol
- start date

