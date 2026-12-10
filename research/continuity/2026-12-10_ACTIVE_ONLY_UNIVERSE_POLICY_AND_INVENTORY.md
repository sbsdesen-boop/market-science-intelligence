# Momentum Radar — Active-Only Universe Policy and Live Inventory Snapshot
**Date:** 2026-12-10  
**Status:** Scope decision accepted; metadata-only inventory evidence  
**Rule:** Delisted / inactive assets are out of scope by user instruction. Do not build a delisted-asset research stream.

## 1. User scope decision
The research universe will focus on assets currently active/tradable in the selected provider/venue snapshots. Delisted or inactive assets will not be researched, backfilled, or added as a separate cohort. This is an explicit scope choice, not an assertion that survivorship bias is absent. All conclusions must be worded as applying to the active-asset universe and its observable history, not the full historical crypto market.

The former 10-symbol Binance Spot cohort is not the main universe; it remains only a technical pilot reference.

## 2. Binance live metadata snapshot
Three Binance metadata endpoints were queried on 2026-12-10. Returned server timestamps differ and must not be represented as one synchronized snapshot.

| Market | Returned symbols/contracts | Status breakdown | Additional detail |
|---|---:|---|---|
| Spot | 1,391 | Request filtered to TRADING | 540 distinct base assets; all quote assets retained |
| Spot Margin | 816 | Margin-enabled subset | Subset of Spot; never add to Spot total |
| USDⓈ-M | 965 | 826 TRADING; 138 SETTLING; 1 PENDING_TRADING | 568 TRADING COIN-underlying; other underlying types include equity/index/commodity/etc. |
| COIN-M | 30 | 30 TRADING | Separate contract market |

Spot quote counts returned:
BTC 26; ETH 12; USDT 539; BNB 5; USDC 256; XRP 1; TRY 307; EUR 29; ZAR 1; BRL 18; ARS 4; FDUSD 29; JPY 27; MXN 5; COP 1; EURI 1; SOL 1; USD1 31; USD 7; IDR 29; U 48; RLUSD 1; USDS 2; KZT 1; AED 1; THB 9.

Server times:
- Spot: 2026-12-10T10:57:15.184Z
- USDⓈ-M: 2026-12-10T06:52:44.909Z
- COIN-M: 2026-12-10T06:52:44.911Z
These endpoints were not synchronized; repeat for a same-window inventory later.

## 3. Massive active crypto reference snapshot
Massive /v3/reference/tickers queried with market=crypto, active=true, limit=1000, sorted by ticker. The connector stored 625 returned rows:
- 625 ticker rows
- 598 distinct base currency symbols
- 6 quote currencies: USD 599; EUR 16; AUD 4; BTC 3; GBP 2; JPY 1

This is the returned active-filtered result set, not yet a completeness-certified universe. Confirm pagination / provider coverage before calling it exhaustive. Massive tickers are provider pair identifiers (X: prefix), not fungible with Binance symbols. Quote currencies and provider methodology remain separate.

Massive endpoint documentation identifies:
- All Tickers /v3/reference/tickers, with active and date filters.
- Crypto custom OHLCV bars /v2/aggs/ticker/{cryptoTicker}/range/{multiplier}/{timespan}/{from}/{to}.
- Grouped daily crypto summaries /v2/aggs/grouped/locale/global/market/crypto/{date}.
Custom bars are trade-derived aggregates; empty intervals can occur when no qualifying trades exist. Do not synthesize missing bars.

## 4. Evidence and interpretation limits
- Metadata rows do not prove historical OHLCV depth, entitlement, or terms for bulk retention.
- Binance Spot, USDⓈ-M, COIN-M and Massive pair data remain distinct market/provider series.
- Spot Margin is a permission subset, not an additive market.
- Binance's 568 TRADING COIN-underlying USDⓈ-M contracts are a subset of 826 total TRADING contracts; non-crypto underlying types must not be treated as crypto assets.
- Active-only scope creates survivorship/selection limitations. Explicitly state these in reports; do not generalize findings to delisted assets or all assets that existed historically.
- No price-event, indicator, entropy, MI/CMI, profitability or signal result is established by this inventory.

## 5. Next work order
1. Normalize and retain active Binance Spot, USDⓈ-M crypto-underlying and COIN-M contract manifests separately, with provider server time and retrieval time.
2. Verify Massive active ticker pagination/completeness and document the account's available historical OHLCV entitlement before bulk retrieval.
3. Build a symbol/pair × market × quote/contract × interval × date coverage matrix for active-universe history only.
4. Start broad OHLCV panel construction only after coverage and rights checks; use closed UTC bars, preserve empty intervals and quality flags.
5. Compare movement episodes, failed attempts and ordinary control periods within this active-only universe.
6. Test entropy, MI and CMI only after the panel, event labels, baselines and multiple-testing plan are frozen.

## 6. Project boundaries
- Daily UTC close-to-close >=20% remains a historical event-classification criterion, not an early-warning or trading threshold.
- Smaller moves, weakening, pullbacks and re-acceleration remain separate lifecycle observations/hypotheses.
- OKX CryptoScalp Pro remains separate and untouched.
