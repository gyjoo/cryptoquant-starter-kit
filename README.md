# CryptoQuant Starter Kit

A practical Python starter kit for learning crypto quantitative research.

The goal is simple: clone the repo, install dependencies, download BTC market
data, build a basic signal, run a vectorized backtest, and inspect performance
without first building a research stack from scratch.

This project is for education and research only. It is not financial advice.

## What is included

- OHLCV downloader through `ccxt`
- Local CSV cache for repeatable experiments
- Return, volatility, moving average, z-score, and funding helpers
- Vectorized long/flat backtester with transaction costs
- Performance metrics: CAGR, volatility, Sharpe, max drawdown, win rate
- Runnable examples for trend following and funding-style signals
- Pytest coverage for metrics and backtest behavior

## Quickstart

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
python examples/btc_trend_filter.py
```

The example downloads daily BTC/USDT candles from Binance, stores them under
`data/cache`, runs a simple trend filter, and prints summary metrics.

## Project Layout

```text
cryptoquant-starter-kit/
  examples/
    btc_trend_filter.py
    funding_signal.py
  notebooks/
    01_price_data.md
    02_simple_backtest.md
  src/
    cq_starter/
      backtest/
      charts/
      data/
      features/
  tests/
```

## Learning Path

1. Pull OHLCV data with `cq_starter.data.fetch_ohlcv`.
2. Compute returns and rolling features.
3. Convert a feature into a position signal.
4. Run a vectorized backtest with fees.
5. Evaluate drawdown, Sharpe, CAGR, and turnover.
6. Replace the toy signal with funding, open interest, or on-chain metrics.

## Repo Name

`cryptoquant-starter-kit` is intentionally descriptive. It is easier to find,
understand, and trust than a clever name. If you want a brand layer, use
“Vibe Quant” in the README or docs while keeping the GitHub repo title clear.

## Data Notes

Exchange APIs may rate limit, change symbol formats, or return incomplete data.
Always validate timestamps, missing candles, fees, and slippage before treating
a backtest as meaningful.

