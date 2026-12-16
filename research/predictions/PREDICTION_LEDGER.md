# Momentum Radar — Forward Prediction Ledger
**Rule:** Each forecast is timestamped before its outcome. Do not overwrite the original forecast; append outcome observations with their own timestamps. Predictions are research hypotheses, not trade signals.

## 2026-12-16 01:39:16 UTC — Open forecasts

| ID | Asset / market | Forecast horizon | Forecast | Price reference | Status |
|---|---|---|---|---|---|
| MR-PRED-20261216-001 | PUMP/USDT Spot; Binance USDⓈ-M cross-check | +4h to +12h | +2% to +3% upward retest/extension attempt | Snapshot 0.002329; +2% 0.00237558; +3% 0.00239887; 24h high 0.002415 | OPEN |
| MR-PRED-20261216-002 | TRX/USDT Spot; Binance USDⓈ-M cross-check | +4h to +12h | Conditional +2% to +3% continuation only after acceptance above 0.2806 | Snapshot 0.2801; +2% 0.285702; +3% 0.288503; 24h high 0.2806 | OPEN |

## Evidence frozen at forecast time
- BTC Spot 24h: -2.294%; BTC USDⓈ-M Futures: -2.224%.
- PUMP Spot: +2.374%, quote turnover $9.62M, 24h range 0.002216–0.002415, range position 56.8%, spread 4.29 bps.
- PUMP USDⓈ-M: +2.466%, quote turnover $70.72M. Futures/spot quote-turnover ratio ≈7.35x; not OI and not proof of net buying.
- TRX Spot: +0.647%, quote turnover $33.08M, 24h range 0.2765–0.2806, range position 87.8%, spread 3.57 bps.
- TRX USDⓈ-M: +0.644%, quote turnover $48.50M.
- Snapshot time: 2026-12-16 01:39:16 UTC; ticker closeTime fields around 01:39:10–01:39:32 UTC.

## Outcome protocol
At +4h and +12h, record:
1. observed price and timestamp;
2. return from forecast reference price;
3. whether +2% and +3% levels were touched (only if timestamped observation supports it);
4. whether conditional trigger occurred for TRX;
5. whether thesis invalidation was observed;
6. forecast label: HIT_2, HIT_3, PARTIAL, FAILED, INVALIDATED, or INSUFFICIENT_OBSERVATION.
Do not claim MFE/MAE from sparse snapshots; use only what the observations can support.

## Limitations
- No 5m/15m/1h/4h candles, RVOL, EMA/RSI/MACD, OI/funding, CVD, or full order book.
- Binance partial USDT universe, not OKX universe.
- Historical Market Data HOLD remains active; no backtest or historical validation.
- No calibrated probability is assigned. Confidence is qualitative only.
