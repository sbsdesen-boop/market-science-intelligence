# Kraken BTC/USD — source, archive integrity and comparison gate

**Record date:** 2026-12-08  
**Research phase:** Phase 0.3 — source/data-quality gate  
**Status:** PARTIAL / NOT YET CLEARED FOR CANDLE ANALYSIS  
**Primary scope:** Kraken BTC/USD Spot, with explicitly separated cross-venue BTC series

## 1. Why this record exists

This record incorporates (a) the owner-supplied Kraken BTC/USD verification report dated 2026-12-08 and (b) a review of the uploaded `hatırlatma.rar` package. It supersedes older Kraken source-assessment statements only where newer evidence is explicitly recorded below. It does not claim access to the owner's Windows files or direct verification of local archive bytes.

## 2. Evidence status — archive and checksums

### Officially documented / owner-reported against official manifest

- Kraken's downloadable OHLCVT archive is described as five parts, `part00` through `part04`, to be concatenated in that order.
- Expected SHA-256 of the assembled ZIP, as supplied in the owner report: `bc273e9027470b07d790a7fa4df9bb43f0dfc527c20c6ecae48402e123e7b1c7`.
- Owner report says the locally reported digest strings for `part00`, `part01`, and `part02` match Kraken's official checksum list.
- The report does not include the literal five per-part digest strings, so this repository record does not reconstruct or invent them.

### Local state remains unresolved

| Part | Manifest comparison in owner report | Local file existence / actual bytes independently inspected here |
|---|---|---|
| part00 | Reported match | Not inspected by assistant |
| part01 | Reported match | Not inspected by assistant |
| part02 | Reported match | Not inspected by assistant |
| part03 | No local verification | Not inspected by assistant |
| part04 | No local verification | Not inspected by assistant |

**Gate decision: NOT CLEARED.** Do not concatenate, extract, or process the five parts until the owner has confirmed all five local files exist and all five local SHA-256 digests match the official manifest. After that, verify the assembled ZIP SHA-256 against the expected value above. Preserve the original parts, manifest, and assembled archive; no overwrite or deletion.

The assistant has not computed local hashes and has not accessed the owner's Windows filesystem.

## 3. BTC/USD OHLCVT archive format

The owner-supplied report records the following Kraken documentation details:

- Headerless CSV with seven fields, in order: `timestamp, open, high, low, close, volume, trades`.
- Timestamp is Unix/POSIX epoch time.
- OHLC prices are denominated in the quote asset; for BTC/USD, USD.
- Volume is the base-asset amount; for BTC/USD, BTC.
- `trades` is the trade count.
- A 1440-minute interval is available.
- Downloadable archive files omit intervals in which no trade occurred; an omitted row is not a zero-volume candle and must not automatically be treated as missing data corruption.

The report cites Kraken's downloadable historical OHLCVT documentation:
https://support.kraken.com/in/articles/360047124832-downloadable-historical-ohlcvt-open-high-low-close-volume-trades-data

## 4. UTC alignment and scope limitation

The owner reports that Kraken Support ticket **#23755644** states BTC/USD 1440-minute candles are aligned to UTC calendar days.

Evidence treatment:
- **SUPPORTED (owner-provided support correspondence):** BTC/USD 1440-minute UTC-day alignment.
- The sender identity has not been independently authenticated in this record.
- This statement is scoped only to BTC/USD 1440-minute candles. Do not generalize it to other pairs, intervals, or market types without separate evidence.

## 5. Public REST OHLC — distinct behavior from downloadable archive

The owner-supplied report records the following documented API behavior for Kraken Get OHLC Data:

- `interval=1440` is supported.
- Candle timestamps are Unix seconds.
- The endpoint returns up to 720 completed candles plus the always-present current, incomplete candle.
- `since` is a polling cursor; it does not bypass the 720-completed-candle limit to retrieve arbitrarily old history.
- The response's `last` value can be used as the next polling cursor.
- No-trade intervals are represented in REST with `count=0`, OHLC equal to the previous close, and zero VWAP/volume.

API documentation:
https://docs.kraken.com/api/docs/rest-api/get-ohlc-data/

**Normalization rule:** keep downloadable-archive observations and REST observations distinguishable. The archive omits no-trade rows; REST may explicitly encode them as zero-volume candles. Any analytical calendar expansion must be a derived layer with a provenance flag, never a silent rewrite of raw archive data.

**Not tested:** no live REST BTC/USD sample was saved or used as a research dataset in the supplied report. Documentation behavior is not a substitute for testing actual returned rows.

## 6. Five BTC comparison series — keep separate

The planned comparison universe is five separate series:

1. Kraken BTC/USD Spot
2. Binance BTCUSDT Spot
3. Binance BTCUSDT USDⓈ-M perpetual
4. Binance BTCUSD_PERP COIN-M perpetual
5. Massive X:BTCUSD

Comparison rules:
- Compare only matching completed UTC daily closes on overlapping dates.
- Keep Spot, USDⓈ-M perpetual, COIN-M perpetual, and Massive aggregate as distinct series.
- Preserve venue, instrument identity, market type, quote currency, contract type, timestamp convention and source lineage.
- Do not assume volume fields share a common unit or methodology. Kraken BTC/USD archive volume is BTC base-asset quantity; each other source's volume semantics must be separately documented.
- Do not report close differences, correlation, basis, or volume superiority until the aligned sample is actually collected and checked.

**Current result:** no five-source aligned daily sample has been assembled in the supplied report. No comparison statistic is available.

## 7. Rights and permitted use

The owner reports that a Kraken Support response authorizes collection, storage in the owner's personal research environment, and analysis for this private research project. Record this as **scope-limited permission evidence supplied by the owner**, not as a general public licence.

This does not establish permission for:
- redistribution of raw archive data;
- public hosting or publication of raw data;
- commercial reuse;
- sublicensing or third-party transfer.

Retain the support correspondence as a source artifact in the owner's controlled archive. Do not broaden the permission beyond the wording actually supplied.

## 8. Review of uploaded reminder package

The uploaded `hatırlatma.rar` was inspected. It contains:
- `Momentum_Radar_Agent_System_v0_2`: ten role prompt files, a workflow JSON, task/evidence schemas, permissions, handoff protocol, project state and report template;
- `Momentum_Radar_Core_Agents_Pilot_2026-12-06`: continuation note, Binance universe snapshot, OHLCV probe matrix and pilot report;
- `Momentum_Radar_Kraken_Source_Assessment_v0.1`: Kraken source assessment and source-candidate matrix.

Relevant durable requirements retained:
- evidence-only handoffs; explicit facts, hypotheses, unknowns, source lineage and UTC;
- separate roles for orchestration, provenance, market data, technical/lifecycle science, news, social, behavioral science, case autopsy, validation and advisor synthesis;
- independent validation must remain blocked/NOT TESTED where no separate reviewer exists;
- raw OHLCV and instrument lifecycle coverage precede feature interpretation;
- no complete-market claim without an auditable universe and coverage matrix;
- no OKX CryptoScalp Pro changes or integration.

### Superseded or stale items in the reminder package

- The package's `WF-MR-001` is titled as a Binance Vision file-level audit. It is a valid historical pilot record, but it is not the current primary Kraken archive workflow.
- Its Kraken source assessment still says rights review and permission are pending. The newer owner-supplied support response updates that status for private personal research only; it does not establish redistribution or commercial rights.
- The package's Binance snapshot is a bounded 2026-12-06 sample, not a historical market universe and not a replacement for the Kraken archive.
- The package describes the MSI agent system as a portable supervised specification/prototype, not deployed autonomous workers. That limitation remains in force.

The package was used as source material for this review; its older workflow and status records were not blindly copied over newer project decisions.

## 9. Gate table

| Gate | Status | Evidence / remaining work |
|---|---|---|
| Official five-part archive structure and order | CONFIRMED in supplied official-source review | Official Kraken archive documentation |
| Expected assembled ZIP SHA-256 | CONFIRMED as supplied official manifest value | `bc273e9027470b07d790a7fa4df9bb43f0dfc527c20c6ecae48402e123e7b1c7` |
| Local part00–part02 digest match | REPORTED MATCH | Actual local bytes not inspected in this session |
| Local part03–part04 digest match | NOT TESTED | Must verify locally |
| All five parts locally present | NOT TESTED | Must verify locally |
| Assembled ZIP hash | NOT TESTED | Only after all five parts pass |
| BTC/USD CSV schema | CONFIRMED from official documentation as recorded | Actual sample rows not parsed here |
| BTC/USD 1440m UTC alignment | SUPPORTED | Owner-provided ticket #23755644; sender identity not independently authenticated |
| Archive no-trade omission semantics | CONFIRMED from official documentation as recorded | Must preserve as distinct from REST |
| REST 720-candle/current-candle behavior | DOCUMENTED; not sample-tested here | No live sample dataset retained |
| Five-source aligned comparison | NOT TESTED | No matched sample exists |
| Private research permission | SUPPORTED, scope-limited | Owner-provided support response; no broader rights inferred |
| Full Kraken universe / pair coverage | NOT TESTED | Requires local inventory and parsed OHLCVT coverage |

## 10. Next execution sequence

1. Local read-only check that all five part files exist; calculate each SHA-256 and compare against Kraken's official manifest.
2. Only if all five pass, concatenate in the official order and verify the assembled ZIP hash. Do not extract yet.
3. Run the already merged and tested Kraken archive inventory tool once against the verified ZIP; preserve its JSON and CSV outputs.
4. Review archive member layout and CSV samples; then design the separate schema-aware OHLCVT coverage pass. The inventory tool is not a candle-coverage proof.
5. For BTC/USD, verify actual parsed rows, timestamp units, daily UTC boundaries, duplicates, malformed OHLC, trade-count and volume behavior, and no-trade gaps.
6. Obtain a bounded live REST sample only as a separate dataset if permitted; retain raw response, retrieval time, cursor and current-candle status.
7. Build the five-source overlapping completed-UTC-day sample; compare prices only after instrument, timestamp and quote definitions align.
8. Update the Phase 0.3 continuation checkpoint and source registry with actual outputs, not anticipated results.

## 11. Project boundaries

- No OKX CryptoScalp Pro code, parameters, thresholds, logs, tests or runtime changes.
- No automated BUY/SELL/SHORT or trade execution instructions.
- No broad market-coverage claim from a BTC/USD-only source check.
- No conversion of missing archive rows into synthetic raw zero-volume candles.
- No claim that the assistant inspected the owner's local archive or calculated local hashes.
