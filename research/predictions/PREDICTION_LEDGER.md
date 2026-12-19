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


## 2026-12-16 13:10 UTC — outcome observation and new conditional scenario

### Outcome observations for 01:39:16 UTC forecasts
Source: Binance Spot 15m klines queried with startTime 2026-12-16T01:39:16Z (first returned open 01:45 UTC); current ticker snapshot closeTime around 13:10 UTC. 34 bars per asset; last fully closed bar available in the response ends around 12:54 UTC. These are sparse interval OHLC observations, not tick-by-tick execution data.

| ID | Asset | Reference | Observed max high | Observed min low | Latest close | MFE high | MAE low | Interim outcome |
|---|---|---:|---:|---:|---:|---:|---:|---|
| MR-PRED-20261216-001 | PUMP/USDT Spot | 0.002329 | 0.002366 | 0.002278 | 0.002318 | +1.59% | -2.19% | +2% target not touched in observed bars; invalidation 0.002216 not touched; OPEN until 12h cutoff |
| MR-PRED-20261216-002 | TRX/USDT Spot | 0.2801 | 0.2831 | 0.2794 | 0.2818 | +1.07% | -0.25% | Conditional 0.2806 acceptance observed; +2% target 0.285702 not touched; OPEN until 12h cutoff |

Do not infer the maximum path outside the queried bar interval or claim exact tick execution. Forecast horizon at +12h is 13:39:16 UTC; this observation is approximately 11h30 after forecast time.

### MR-PRED-20261216-003 — CFX conditional continuation vs rejection
- Forecast timestamp: 2026-12-16 13:10 UTC; source snapshot closeTime approximately 13:10:28 UTC.
- Venue/market: Binance Spot CFX/USDT; USDⓈ-M CFXUSDT used only as a separate cross-market context.
- Reference: Spot last 0.03144; USDⓈ-M last 0.03131.
- Observed: Spot rolling24h +12.406%, range 0.02795–0.03208, quote turnover ~$3.53M, bid 0.03139 / ask 0.03143 (spread ~12.7 bps). USDⓈ-M rolling24h +12.748%, quote turnover ~$16.59M. Futures/spot turnover ratio ~4.7x is not OI or directional positioning.
- Conditional upside scenario: if price maintains acceptance above the current 0.0310 area and BTC does not accelerate lower, retest of 0.03208 and a +2% level 0.0320688 within +4h to +12h.
- Competing downside/failure scenario: rejection around the 24h high and loss of 0.0310 increases the chance of retracement; -2% reference level is 0.0308112.
- Invalidation: a confirmed 1h close below 0.0308 invalidates the conditional continuation thesis. This is a research condition, not a trading stop.
- Qualitative confidence: low. This is already-developed momentum (12.4% rolling24h), not a pre-breakout/quiet-accumulation call. No calibrated probability.
- Evidence gaps: no 5m/15m/1h volume baseline, RVOL, EMA/RSI/MACD, order-book depth, OI/funding, news/social catalyst, or OKX cross-venue observation was used for this forecast.
- Status: OPEN / prospective, not confirmed.

## Source/coverage notes for 13:10 UTC refresh
- Binance Spot full 24h ticker response: 543 non-zero USDT-quoted symbols after stale/zero closeTime filtering; not all spot pairs or a verified full active universe.
- Binance USDⓈ-M Futures full 24h ticker response: 774 USDT-quoted contracts; separate market universe.
- Spot 15m/1h OHLCV pilot: BTC, TRX, VTHO, BARD, ARK, DODO, CFX, 100 bars per symbol/interval; forecast-window 15m subset for BTC/PUMP/TRX. Raw API payloads were not persisted to the repository, so no raw-response hash is available.
- OKX direct public ticker endpoint returned an unparsed/empty JSON view through the available browser; no OKX values are claimed.
- Historical OHLCV is permitted only within the 2026-12-16 owner authorization scope; this is a bounded Binance feasibility pilot, not full-universe acquisition or validation.


## 2026-12-17 09:56 UTC — prior forecast horizon closures

Source: Binance Spot 15m klines, UTC. Windows are the frozen forecast intervals; first returned candle opens at the next 15m boundary. OHLC extremes are observed candle extrema, not executable tick prices.

| ID | Asset | Ref | Window | Max high | Min low | Last close | MFE | MAE | Frozen-rule outcome |
|---|---|---:|---|---:|---:|---:|---:|---:|---|
| MR-PRED-20261216-001 | PUMP/USDT Spot | 0.002329 | 01:39–13:39 UTC | 0.002366 | 0.002278 | 0.002306 | +1.59% | -2.19% | FAILED: +2% target not touched; invalidation 0.002216 not touched |
| MR-PRED-20261216-002 | TRX/USDT Spot | 0.2801 | 01:39–13:39 UTC | 0.2831 | 0.2794 | 0.2814 | +1.07% | -0.25% | FAILED: conditional 0.2806 acceptance occurred; +2% target 0.285702 not touched |
| MR-PRED-20261216-003 | CFX/USDT Spot | 0.03144 | 13:10–2026-12-17 01:10 UTC | 0.03408 | 0.03167 | 0.03192 | +8.40% | +0.73% | HIT_2 / HIT_3: +2% and +3% levels touched; invalidation 0.0308 not observed |

Interpretation: one of three small-sample forecasts reached its stated upside levels. This is not an edge estimate, calibration result, or independent validation. Costs, spread at hypothetical entry/exit, and executable slippage were not replayed. No forecast has been rewritten.

## 2026-12-17 09:56:10 UTC — MR-PRED-20261217-004 (new prospective forecast)

- Asset/market: NOT/USDT Spot, Binance Spot, USDT quote.
- Forecast timestamp: 2026-12-17 09:56:10 UTC (provider ticker closeTime; runtime clock was 09:55:32 UTC, ~38 sec earlier).
- Reference: 0.000335 USDT.
- Context at freeze: rolling24h +50.901%; 24h high 0.000543, low 0.000215; quote turnover ~$19.50M. UTC 17 Dec open 0.000225; current snapshot +48.44% from that open. Price is 38.31% below the reported 24h high. Recent 15m candles show retreat from 0.000394 at 07:15 to 0.000335 at 09:45; the 09:30 candle traded down to 0.000328 with ~$262k quote turnover. Top-of-book bid 0.000334 / ask 0.000335 (~29.9 bps quoted spread); top-level quantities are not full depth.
- Scenario A — distribution/continued retracement: if 0.000328 support fails on a 15m close, monitor 0.00031825 (-5% from reference). A 1h close above 0.000360 would weaken/invalidate this scenario.
- Scenario B — rebound/reclaim: if price reclaims and holds 0.000350, monitor 0.00035175 (+5%) and the 0.000360–0.000378 resistance zone. A fresh move below 0.000328 before acceptance weakens this scenario.
- Intermediate reference levels: +2% 0.00034170; +3% 0.00034505; +5% 0.00035175; -5% 0.00031825.
- Horizon: +4h and +12h; outcome windows begin strictly after forecast timestamp. Record 15m/1h/4h/12h observations, first-touch times, MFE/MAE and invalidation.
- Qualitative confidence: low. No calibrated probability.
- Counter-evidence: very large prior expansion and substantial drawdown from high; current 15m structure remains weak. BTC Spot is +2.507% rolling24h at snapshot, a potentially supportive broad-market context, but NOT's recent weakness diverges from it.
- Missing: NOT 5m/1h indicator set, RVOL baseline, EMA/RSI/MACD, order-book depth, OI/funding, liquidations, CVD, verified news/social catalyst, OKX cross-venue price.
- Classification: late-stage momentum / exhaustion-watch, not pre-breakout.
- Research only; not a trade signal.

## 2026-12-17 market snapshot source note
- Binance Spot 24h ticker endpoint returned 801 USDT-quoted rows; Binance USDⓈ-M 24h ticker returned 779 USDT-quoted contracts. Counts are endpoint-returned rows, not proof of full active exchange universe. Candidates shown in the report are filtered to recent ticker timestamps and meaningful quote turnover.
- Top Spot rolling24h observations include NOT +50.901% ($19.50M quote turnover), INIT +28.409% ($15.73M), SENT +20.141% ($3.78M), EGLD +24.051% ($3.15M). Several returned tickers are tokenized/leveraged non-crypto instruments (e.g. SOXL, SNXXB) and excluded from the crypto candidate table.
- USDⓈ-M top observations include CLO +63.655% ($360.81M), NOT +50.045% ($324.99M), INIT +28.351% ($174.25M), SENT +19.973% ($25.88M), EGLD +20.592% ($16.67M). This is a separate derivatives universe.
- BTC Spot rolling24h +2.507%; last 44,958.92 USDT. BTC 17 Dec UTC open 44,038.32; current daily candle remains incomplete.
- Official UTC daily close-to-close +20% classification is not yet possible for 17 Dec because the UTC daily candle is open. For completed 16 Dec candles, INIT +15.66%, SENT +18.77%, NOT +1.82% close-to-close; none reaches the official +20% threshold.
- Current OKX public REST Spot and SWAP ticker URLs were opened, but the browser returned an unparsed JSON document with no usable rows. No OKX price claims are made. OKX FUTURES delivery-contract endpoint was not verified.
- 15m OHLCV pilot retrieved for CFX, INIT, SENT, NOT and BTC; raw response payloads not persisted, so no raw payload hash is available.


## 2026-12-18 10:27:34 UTC — MR-PRED-20261218-005 (MMT MR-001 follow-up)
- Venue/market: Binance Spot MMT/USDT; USDⓈ-M MMTUSDT separate context. Reference 0.1417 USDT.
- Snapshot: Spot rolling24h +21.945%, quote turnover $7.314M, 24h range 0.1162–0.1418. Futures rolling24h +21.945%, quote turnover $42.56M. Turnover is not OI or net buying.
- Recent 32 Spot 15m bars: range low 0.1306, high 0.1421; latest close 0.1416. Late bars show increased volume, but this short sample is not a robust RVOL baseline.
- Scenario A: 15m acceptance above 0.1421; monitor +2% 0.144534 within +4h/+12h.
- Scenario B: 15m close below 0.1386; monitor -2% 0.138866.
- Invalidation: A weakened by 1h close below 0.1386; B weakened by 1h close above 0.1421. Research conditions, not stops.
- Low qualitative confidence; no calibrated probability. Existing MR-001 follow-up, not a duplicate case and not pre-breakout.
- Counterevidence: BTC Spot rolling24h -2.025%; MMT already expanded materially. Missing: long-window RVOL, EMA/RSI/MACD, full depth, OI/funding/liquidations/CVD, catalysts/social, OKX cross-venue.
- Freeze time 2026-12-18 10:27:34 UTC. Evaluate at +4h and +12h; append outcomes separately.


## 2026-12-19 10:23:25 UTC — MR-PRED-20261218-005 outcome observation
Source: Binance Spot MMTUSDT 15m klines; forecast frozen 2026-12-18 10:27:34 UTC, reference 0.1417. Candle extrema are not executable fills.

| Window | Bars | High | Low | Last close | MFE | MAE | Frozen +2% target 0.144534 |
|---|---:|---:|---:|---:|---:|---:|---|
| +4h | 16 | 0.1497 | 0.1389 | 0.1413 | +5.65% | -1.98% | HIT_2 |
| +12h | 48 | 0.1988 | 0.1389 | 0.1546 | +40.30% | -1.98% | HIT_2 |

Both windows touched +2%. The -2% level 0.138866 was not reached; minimum 0.1389 was narrowly above it. +4h close was -0.28% despite the upside excursion; +12h close +9.10%. Path-dependent/high-volatility, not a clean directional win. Exact +24h cutoff (2026-12-19 10:27:34 UTC) was not complete at retrieval. Later bars through 10:14 UTC show high 0.1988, low 0.1389, last close 0.1774; keep 24h status pending.

## 2026-12-19 10:23:25 UTC — MR-PRED-20261219-006 (BTC conditional range expansion)
- Venue/market: Binance Spot BTC/USDT; reference 46,911.76 USDT; ticker closeTime 2026-12-19 10:23:25 UTC.
- Context: rolling24h +5.954%; range 43,817.80–47,478.00; quote turnover ~$1.251B.
- Scenario A: only after acceptance above 47,478, monitor +2% from reference (47,849.995) within +4h/+12h.
- Scenario B: loss of 46,350 on confirmed 15m close, monitor -2% from reference (45,973.525) within +4h/+12h.
- Invalidation: A weakened by 1h close back below 46,350; B weakened by 1h close back above 47,478.
- Counterevidence: Binance market overview Fear & Greed index 8 (Extreme Fear), despite positive BTC rolling window. Current UTC day incomplete. Low qualitative confidence; no calibrated probability. Market-regime forecast, not early-altcoin capture.
- Outcome windows start after 10:23:25 UTC; record 15m/1h/4h/12h MFE/MAE and first touches. No future bars used as freeze evidence.
