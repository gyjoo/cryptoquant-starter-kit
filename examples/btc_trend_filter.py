from cq_starter.backtest import performance_summary, run_backtest
from cq_starter.data import fetch_ohlcv
from cq_starter.features import moving_average


def main() -> None:
    ohlcv = fetch_ohlcv(symbol="BTC/USDT", timeframe="1d", since="2021-01-01")
    close = ohlcv["close"]
    ma_50 = moving_average(close, 50)
    ma_200 = moving_average(close, 200)
    signal = (ma_50 > ma_200).astype(int)

    result = run_backtest(close, signal, fee_bps=5)
    summary = performance_summary(result["strategy_return"])

    print("BTC trend filter")
    for key, value in summary.items():
        print(f"{key:>16}: {value:.4f}")


if __name__ == "__main__":
    main()

