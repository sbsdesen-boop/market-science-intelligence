# BTC cross-provider extension with Kraken — 2026-12-09

## Scope and retrieval
Read-only retrieval on 2026-12-09. Compared completed UTC daily bars for BTC across Binance Spot BTCUSDT, Binance USDⓈ-M Futures BTCUSDT, Binance COIN-M BTCUSD_PERP, Kraken Spot XBT/USD (public OHLC, interval=1440), and Massive Crypto X:BTCUSD (custom 1-day aggregates). The 2026-12-09 bar was excluded because it was not a completed UTC daily bar at retrieval. This is one BTC instrument family, not a market-wide scan.

## 2026-12-07 → 2026-12-08 completed UTC close-to-close return
| Feed | 2026-12-07 close | 2026-12-08 close | Return |
|---|---:|---:|---:|
| Binance Spot BTCUSDT | 47,428.06 USDT | 47,328.08 USDT | -0.210803% |
| Binance USDⓈ-M BTCUSDT | 47,394.50 USDT | 47,306.50 USDT | -0.185676% |
| Binance COIN-M BTCUSD_PERP | 47,368.50 | 47,260.50 | -0.2279996% |
| Kraken Spot XBT/USD | 47,400.00 USD | 47,285.00 USD | -0.242616% |
| Massive X:BTCUSD | 47,399.07 USD | 47,422.00 USD | +0.048376% |

Massive differs in sign from all four exchange-specific feeds on this transition. Binance Spot vs Massive spread is about 0.25918 percentage points; Kraken vs Massive is about 0.29100 percentage points. These are descriptive return differences, not causal explanations.

## Kraken archive checksum verification
The official Kraken checksum list at https://assets.kraken.com/marketing/institutions/OHLCVT_Full_PARTS_SHA256SUMS.txt was retrieved successfully. All five user-reported part hashes match the published values exactly:
- part00: 12ce809a0cc12c421f9bb871434f71eca8b3c258cb194efae258318a683b9491
- part01: 7086e1915e79b5157fae05978ca9603da7f918a091652b5fdedda7d7a53d03ee
- part02: 880fcf84e177e50ca946f3f5cb6d57c721a4950853ca1bf6bdde526896013cc1
- part03: 3fa1fdfbb94c5a3cc861068a11b5c309502a8ac8da0f4c6f091c5a2968451157
- part04: db2c8b80c92a2e09b3f71f464b0b55574bd56c645d2560169dbbe4887b9c00eb

This verifies the reported part hashes against Kraken's published checksum list; it does NOT independently hash the user's local files in this execution environment or verify the merged archive here.

## API and volume notes
Kraken public OHLC returned pair key XXBTZUSD and 1440-minute bars with timestamp, OHLC, VWAP, base volume and trade count. The API result's last timestamp was 2026-12-09 00:00 UTC, so that in-progress bar was excluded. A cursor-based request from 2026-12-01 returned the requested recent rows. Do not generalize Kraken Support ticket #23755644's UTC-alignment statement to other pairs.
Binance Spot base volume and quote volume, USDⓈ-M contract-market volumes, COIN-M volume/base-volume and Kraken XBT base volume remain distinct. Massive volume and trade count are separate aggregate fields. No volume equivalence or pooled turnover comparison is claimed.

## Evidence classification
- CONFIRMED (source response observed): the five returned feeds disagree on the sign of the 2026-12-07 → 2026-12-08 return; Massive is slightly positive while Spot/derivatives/Kraken are negative.
- CONFIRMED (published checksum list): all five reported part SHA256 strings match Kraken's official published checksum file.
- SUPPORTED / bounded: recent Kraken 1440-minute OHLC API data uses UTC epoch timestamps and provides OHLC, VWAP, base volume and trade count fields in the returned schema.
- NOT TESTED: independent local file hashing, merged archive checksum, broad historical replication, all-pair coverage, predictive value, trading edge, causal explanation, and raw-payload reproducibility from committed source payloads.

## Next work
1. Extend the overlap comparison to a longer common date range, preserving all feed identities.
2. Investigate Massive aggregation/trade-eligibility and symbol construction against exchange feed close definitions; no explanation is selected yet.
3. Verify the Kraken archive MANIFEST and reconcile the documented 30-minute interval discrepancy with actual member inventory.
4. Preserve source payloads or deterministic compact raw extracts plus checksums so results can be independently reproduced.
5. Keep BTC-only findings separate from market-wide candidate discovery.

No paid data access, trades, account changes, redistribution, Momentum Radar signal threshold, or OKX CryptoScalp Pro change was made.
