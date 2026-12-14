# Local Kraken–Binance cross-check: 2025-03-02 ADA/SOL/XRP episode

## Purpose

Compare the exact UTC candle timestamps available in the user's **local** Kraken OHLCVT archive and Binance Vision Spot kline files for 1–3 March 2025. This utility is for the provisional ADA/USD, SOL/USD and XRP/USD event cluster.

It does not download data, upload data, create synthetic candles, or publish any market data. The script itself may be version-controlled; raw Kraken/Binance Vision files and generated row-level comparison outputs must remain in the private local research workspace under the applicable source terms.

## Instrument identity and semantics

- Kraken: ADA/USD, SOL/USD, XRP/USD.
- Binance: ADAUSDT, SOLUSDT, XRPUSDT.
- USD and USDT are **not** treated as the same quote instrument.
- Kraken OHLCVT CSV has seven headerless columns: Unix timestamp (seconds), open, high, low, close, base volume, trade count.
- Binance Vision Spot kline CSV has the standard 12 columns; open time is Unix milliseconds.
- Base volume and trade count remain venue-specific. Binance quote volume is retained separately for daily rows.
- Kraken archive omits intervals with no trades. Missing timestamps are reported, never zero-filled.
- Matching is exact candle-open timestamp in UTC; no nearest-neighbor matching or interpolation.

## Requirements

Python 3.10+; standard library only.

Extract the required Kraken CSV members from the already verified Kraken archive into a private local folder. Download/extract the corresponding Binance Vision Spot kline ZIPs into another private local folder. For Vision, use the matching symbol and interval; the ZIP should contain exactly one CSV.

## Run

The command accepts repeated `--kraken SYMBOL:INTERVAL=PATH` and `--binance SYMBOL:INTERVAL=PATH` arguments. Supported intervals: `1d`, `1h`, `15m`. Paths may be CSV or a ZIP containing exactly one CSV.

Example (daily files; replace paths with the actual extracted filenames):

```powershell
py .\tools\compare_kraken_binance_2025_03_02.py `
  --kraken ADA:1d="E:\\KrakenPrivate\\ADAUSD_1440.csv" `
  --kraken SOL:1d="E:\\KrakenPrivate\\SOLUSD_1440.csv" `
  --kraken XRP:1d="E:\\KrakenPrivate\\XRPUSD_1440.csv" `
  --binance ADA:1d="E:\\VisionPrivate\\ADAUSDT_1d.zip" `
  --binance SOL:1d="E:\\VisionPrivate\\SOLUSDT_1d.zip" `
  --binance XRP:1d="E:\\VisionPrivate\\XRPUSDT_1d.zip" `
  --out "E:\\MomentumRadarPrivate\\crosscheck_2025-03-02"
```

Repeat the corresponding six arguments for `1h` and `15m` if those files are available. Do not substitute an instrument or timeframe merely to fill a gap.

## Outputs

- `matched_rows.csv`: matched venue rows, OHLC, close ratio, source-specific base volume/trade counts and close-return differences (percentage points).
- `coverage_summary.json`: row counts, exact timestamp overlap, source-specific missing timestamps and methodological limitations.

Daily close-to-close returns are calculated on the full loaded series before the 1–3 March window is selected, so the 1 March daily return can use the preceding daily close when present. Intraday returns are candle-to-previous-candle returns and should not be interpreted as the event's daily return.

## Interpretation guardrails

1. A matched close or similar return is bounded cross-venue corroboration for that instrument/time window only.
2. Differences may reflect venue, quote currency, liquidity, market microstructure or source construction; do not average away conflicts.
3. A Kraken missing timestamp is not automatically a data error: the archive records only intervals with trades.
4. A zero matched-row count or absent input file is a coverage limitation, not evidence that the market had no activity.
5. The tool does not independently validate source licensing. The project's source register remains authoritative for use restrictions.
6. Do not commit raw archives, raw Vision ZIPs, generated `matched_rows.csv`, or row-level derived feeds to the public repository.
