# MSI — BTC daily cross-provider comparison (2026-12-07)

**Report date:** 2026-12-07  
**Reported retrieval time:** 2026-12-07 05:14 UTC  
**Phase:** 0.3 — OPEN  
**Evidence grade:** E2, bounded descriptive comparison (as reported by project owner)  
**Status:** Owner-supplied report recorded; underlying raw response files and independent reproduction were not supplied with this record.

## 1. Scope and completed-candle selection

The owner reports retrieving BTC daily candle data from four distinct series:
1. Binance Spot — BTCUSDT
2. Binance USDⓈ-M perpetual — BTCUSDT
3. Binance COIN-M perpetual — BTCUSD_PERP
4. Massive — X:BTCUSD

Only completed UTC daily candles for 4, 5 and 6 December 2026 were included. The 7 December candle was excluded because it was incomplete at retrieval time.

This is a three-day close-level sample supporting only a narrow descriptive comparison. It is not a historical-universe audit, not a full-market scan, and not independent E3 validation.

## 2. Reported close-to-close returns

| UTC close interval | Binance Spot BTCUSDT | Binance USDⓈ-M BTCUSDT | Binance COIN-M BTCUSD_PERP | Massive X:BTCUSD |
|---|---:|---:|---:|---:|
| 4 → 5 Dec 2026 | -5.32% | -5.31% | -5.20% | -5.30% |
| 5 → 6 Dec 2026 | +7.78% | +7.75% | +7.79% | +7.83% |

No BTC close-to-close daily return of +20% or more was reported in these two intervals. This statement applies only to BTC and these two intervals; it says nothing about other assets or the broader market.

Reported Binance Spot versus Massive close-price level differences across the three dates were approximately 0.156%, 0.133%, and 0.082%, respectively. The report characterizes these as close levels in this small sample. These figures do not establish identical venue coverage, identical trades, executable prices, or interchangeable datasets.

**Reproduction caveat:** raw OHLCV responses, exact UTC candle timestamps, exact close values, retrieval payloads, and calculation code were not attached to this record. The numeric observations are therefore recorded as owner-reported E2 evidence, not independently recalculated here.

## 3. Data-source and timestamp semantics

- Binance REST API timestamps are reported as milliseconds by default.
- Binance Vision Spot archive timestamps have a separate microsecond convention for data from 2025-01-01 onward, as stated in the owner report.
- These two Binance data paths must not be mixed without explicit timestamp-unit detection and normalization.
- Massive crypto custom bars are described in the owner report as UTC-based. Provider-specific coverage and trade eligibility remain distinct; UTC labeling alone does not establish equivalent instrument coverage or executable prices.

Source references named in the owner report:
- Binance Developer Docs
- Massive Crypto REST API documentation

No exact source-page snapshots or URLs were included in the supplied report; the references above are retained as named source leads, not as independently re-fetched citations.

## 4. Evidence grading and interpretations

### Confirmed within the bounded owner-reported sample (E2)
- Four distinct BTC series were reportedly retrieved.
- The comparison reportedly used only completed 4, 5 and 6 December UTC daily candles.
- Reported returns are close across the four series over the two completed intervals.
- No +20% BTC daily close-to-close return was reported in those two intervals.
- Spot–Massive close-level differences were reported as approximately 0.156%, 0.133%, and 0.082% across the three dates.

### Not established
- E3 independent validation or broader-period reproducibility.
- Provider equivalence, common underlying venue/trade set, or execution-price interchangeability.
- Any equivalence of volume units or volume methodology.
- Historical archive completeness or historical instrument-universe completeness.
- Market-wide absence/presence of +20% events.
- Any predictive or causal relationship involving social attention.

## 5. Data access and rights status

| Dataset / access path | Reported state | Research handling |
|---|---|---|
| Binance Spot REST BTCUSDT | Four-day API sample reportedly obtained | Bounded sample only |
| Binance USDⓈ-M REST BTCUSDT | Separate sample reportedly obtained | Keep distinct from Spot |
| Binance COIN-M REST BTCUSD_PERP | Separate sample reportedly obtained | Keep distinct from Spot and USDⓈ-M |
| Massive X:BTCUSD | Three-day sample reportedly obtained | Does not prove general historical entitlement |
| Binance Vision archives | Rights/permission gate HOLD; no archive downloaded | Do not download ZIPs or checksum contents until rights gate clears |
| Massive historical access | Three-day successful sample only | Record successful, unauthorized, and rate-limited periods separately; do not infer broad entitlement |
| Social sources (X, Reddit, Google Trends) | Access/permission gates unresolved; no data collected today | No social-attention test |
| Advertising data | `no_accessible_accounts` | Means no accessible account data in this connector context; does not imply the user has no account |

Volume comparison was not performed. Source volume definitions, contract denomination, base/quote units and aggregation methods must be separately inspected before any cross-provider volume statement.

## 6. Historical instrument universe — next Phase 0.3 priority

The next priority is to narrow historical instrument-universe and data-rights uncertainty:

1. Keep Binance Spot, USDⓈ-M and COIN-M historical symbol inventories separate.
2. Resolve missing month/symbol mappings without treating folder names as proof of complete trading history.
3. Investigate FTTUSDT and SNTUSDT as examples where archive-history and official listing/delisting chronology need reconciliation.
4. Keep unresolved COIN-M prefix records explicitly unresolved; do not silently map them to instruments.
5. Do not download Binance Vision ZIPs or checksum contents while its rights/permission gate remains HOLD.
6. Record Massive historical access windows as successful, unauthorized, or rate-limited separately.
7. Only proceed to broad historical +20% case verification after rights, timestamp semantics, historical instrument universe and independent review gates are satisfied.

The earlier Binance Vision metadata inventory (including the reported 3,750 Spot folder names and derivatives folder lists) is a metadata/folder-name inventory only. It is not proof that all folders map to valid historical instruments or that their daily candle files are complete. It must not be presented as a complete historical market universe.

## 7. Hypotheses and causal discipline

- `HYP-2026-001` — social attention and subsequent crypto volatility remains a proposal only, grade E0. No social data was collected and no test was run in this report.
- BTC provider consistency is a descriptive observation from a very small three-date sample. It requires longer historical periods, additional assets and varied liquidity regimes.
- No evidence in this report establishes that social attention precedes price or volatility.
- Temporal association must not be described as causation.

## 8. Project boundary

No changes or integration were made to Momentum Radar trading execution or OKX CryptoScalp Pro. This report does not create a BUY/SELL/SHORT signal, threshold, or trading recommendation.

## 9. Provenance and prior GitHub records

The owner reports that the original comparison report was committed as `16c8466` and the CHANGELOG update as `8d6f30c`. These commit identifiers are recorded as owner-supplied provenance references; this record does not assert that those commits were independently inspected in this operation.

## 10. Next actions

1. Obtain/store the raw four-provider sample payloads, retrieval timestamps, candle open/close timestamps, and exact instrument identifiers.
2. Recalculate the reported returns and Spot–Massive price differences from raw closes; retain a reproducible calculation artifact.
3. Expand matched completed UTC daily-close comparisons over a bounded longer period, preserving all four instrument families separately.
4. Document Binance REST versus Vision timestamp units at the individual dataset level.
5. Keep volume out of cross-provider comparison until semantics are established.
6. Continue Phase 0.3 historical instrument-universe and rights gates, including FTTUSDT/SNTUSDT chronology and COIN-M unresolved prefixes.
7. Keep social-attention hypothesis at E0 until lawful access and a preregistered test dataset exist.

**Phase decision:** Phase 0.3 remains OPEN. The bounded BTC comparison is useful E2 descriptive evidence, not a gate-completion result.
