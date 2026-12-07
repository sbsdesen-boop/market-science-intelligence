# Momentum Radar — Phase 0.3 Closure & Phase 1 Entry Record

**Record date:** 2026-12-07  
**Project:** Momentum Radar, coordinated under MSI  
**Decision:** Phase 0.3 closed for the bounded initial research setup, with explicit limitations; Phase 1 may begin on the permitted, currently accessible data route.  
**Scope:** Initial Binance Spot USDT candidate cohort and a two-asset Kraken/Binance cross-provider pilot. This is not a full-market validation.

## 1. Decision summary

Phase 0.3 is closed as a bounded infrastructure/readiness phase. It is not a claim that all historical OHLCV data, all ten candidate assets, all venues, or all archive rights have been validated.

Phase 1 starts incrementally. The initial research universe remains a named candidate cohort:
BTCUSDT, ETHUSDT, ADAUSDT, SOLUSDT, XRPUSDT, DOGEUSDT, SHIBUSDT, AAVEUSDT, PEPEUSDT and PARTIUSDT.

Membership is a research snapshot, not a claim that every instrument remains listed or continuously tradable. Capture instrument metadata and status at each acquisition.

## 2. Kraken archive and BTC/ETH structural checks

User-executed local checks reported the following for Kraken 1440-minute files:

| Check | XBT/USD | ETH/USD |
|---|---:|---:|
| Rows | 4,731 | 4,067 |
| First UTC date | 2013-10-06 | 2015-08-07 |
| Last UTC date | 2026-09-30 | 2026-09-30 |
| UTC midnight aligned | Yes | Yes |
| Duplicate timestamps | 0 | 0 |
| Invalid OHLCV rows | 0 | 0 |
| Timestamps sorted | Yes | Yes |
| Non-24h intervals | 11 | 5 |
| Missing daily records implied by gaps | 12 | 6 |

Combined: 8,798 rows, 16 anomalous intervals and 18 missing daily records across the two files. These are asset-record counts, not 18 necessarily unique calendar dates. BTC gaps in the inspected series were in 2013–2014; ETH gaps were in 2015–2018. Kraken's archive documentation says only intervals with trades are included, so gaps must not be silently filled with zero-volume candles. Their exact cause was not individually established.

The assembled archive was reported to match the official SHA-256:
`bc273e9027470b07d790a7fa4df9bb43f0dfc527c20c6ecae48402e123e7b1c7`.
The user also reported that listing the archive yielded 12,352 entries and a full `tar -xOf` read exited with code 0. These are user-reported local results, not independently re-executed by MSI.

## 3. Cross-provider pilot: September 2026

Comparison used 30 matched UTC daily observations per asset, Kraken XBT/USD and ETH/USD against Binance Spot BTCUSDT and ETHUSDT.

| Metric | BTC | ETH |
|---|---:|---:|
| Matched days | 30 | 30 |
| Mean absolute daily-return difference | 0.022364 percentage points | 0.020770 percentage points |
| Maximum absolute daily-return difference | 0.080753 pp | 0.075809 pp |
| Date of maximum difference | 2026-09-15 | 2026-09-15 |
| Mean Kraken/Binance close ratio | 0.9997151782 | 0.9997172270 |
| Minimum close ratio | 0.9991859142 | 0.9992072832 |
| Maximum close ratio | 1.0001962069 | 1.0001710202 |

The combined mean absolute daily-return difference over 60 asset-days is approximately 0.021567 percentage points.

**Interpretation:** Strong observed agreement in this bounded BTC/ETH September sample. The close ratios cluster close to 1.0. This supports use of Kraken as a complementary comparison source for these tested assets and dates; it does not establish universal equivalence, a formal acceptance threshold, or validation of the entire Kraken archive.

**Comparability caveat:** Kraken USD and Binance USDT are different quote instruments. Venue liquidity, quote basis, candle construction and source methodology may differ. Do not merge raw volumes or assume price ratios are exactly interchangeable.

## 4. Data access and rights status

- Kraken public archive integrity/readability checks: reported PASS for the assembled file and inspected BTC/ETH members.
- Kraken archive reuse/licensing review: **PENDING**. Public download and checksum verification do not grant research reuse rights. No bulk extraction or reuse is authorized by this record.
- Binance API: narrow BTC/ETH daily sample retrieval and schema/connectivity checks reported successful. Use only permitted endpoints and comply with applicable terms/rate limits.
- Binance Vision bulk archive terms: remain a separate rights review; do not infer approval from API availability.
- No broad historical bulk acquisition is authorized by this closure record.

## 5. Phase 0.3 exit assessment

| Exit area | Status | Boundary |
|---|---|---|
| Bounded named initial universe | PASS | Ten candidate Spot pairs listed; status must be snapshotted at acquisition |
| UTC/timeframe and missing-candle semantics | PASS | Documented for inspected Kraken 1440 files; provider-specific semantics remain explicit |
| Practical permitted data route | PASS WITH LIMITS | Narrow Binance API route available; no blanket bulk rights claim |
| BTC/ETH pilot structural checks | PASS WITH LIMITS | User-reported checks on two files only |
| Cross-provider pilot | PASS WITH LIMITS | 30 matched September days each for BTC and ETH |
| Full ten-asset historical OHLCV validation | NOT DONE | Phase 1 work item, not a Phase 0.3 blocker |
| Kraken and Binance Vision rights review | OPEN | Source-specific restriction remains |
| Full-market coverage | OUT OF SCOPE | Not required for Phase 1 entry |

The phase closure is therefore **bounded / with limitations**, not a universal data certification.

## 6. Phase 1 initial work plan

1. Freeze the initial ten-symbol candidate universe as a versioned acquisition snapshot.
2. For each symbol, record exchange, market type, symbol/instrument ID, quote asset, listing status, timeframe, UTC convention, source endpoint, retrieval time, raw response hash and coverage window.
3. Start with daily UTC candles using permitted API access. Validate row count, ordering, duplicates, OHLC invariants, missing dates and quote semantics.
4. Identify daily close-to-close returns >=20%; classify intraday-only moves separately.
5. For candidate events, acquire finer intervals only where permitted and needed; preserve event-time versus data-availability-time to prevent look-ahead.
6. Cross-check selected cases with a distinct provider where comparable data is available. Record conflicts; do not average away discrepancies.
7. Measure pre-event 24h, 6h, 1h, 15m and 5m features, then post-event 24h, 48h, 72h and 7d outcomes.
8. Include failed moves and false positives. Do not set predictive thresholds until sample size and validation justify them.

## 7. Evidence labels

**Confirmed within the bounded pilot:** the reported BTC/ETH row counts, UTC alignment, duplicate/invalid-row checks, gaps, and September 2026 cross-provider comparison outputs, subject to the fact that execution outputs were supplied by the user and not independently rerun here.

**Supported interpretation:** close levels and daily returns were closely aligned for the 30 matched days per asset.

**Unknown / not established:** cause of every historical gap; archive-wide correctness; full ten-symbol history; bulk-use rights; full-market coverage; predictive power of any pre-breakout indicator.

## 8. MSI agent handoff plan

These are assignments in the MSI work ledger for supervised execution. They are **not claims that persistent autonomous workers are currently running**.

| Order | MSI role | Task | Deliverable / acceptance |
|---|---|---|---|
| 1 | Research Orchestrator | Open Phase 1 bounded workstream and track dependencies | Versioned task ledger; no hidden blockers |
| 2 | Knowledge Agent | Recheck current provider terms and rights status for each proposed acquisition route | Source/rights register with retrieval date and allowed-use status; no inferred approval |
| 3 | Market Agent | Snapshot and validate the ten candidate Spot instruments, then acquire permitted daily samples incrementally | Per-symbol coverage and OHLCV quality report with immutable provenance |
| 4 | Validation Agent | Independently reproduce the BTC/ETH September comparison from raw inputs when available and review new symbol-level checks | Reproduction log; accept/reject/inconclusive outcome; reviewer distinct from author |
| 5 | News & Event Agent | Only after a price-qualified event exists, build event/publication-time chronology | Source-backed event records; no causal attribution from timing alone |
| 6 | Social Intelligence Agent | Remain queued until a lawful, defined platform/query and collection method is approved | Timestamped aggregate protocol; no collection before access review |
| 7 | Advisor Agent | Synthesize only reviewed event records | Scenario brief with uncertainty and invalidation conditions |

The Science Agent may convert candidate pre-breakout mechanisms into falsifiable hypotheses after a first reproducible event set exists. No agent may promote a hypothesis to a finding without evidence and review.

## 9. Immutable boundaries

- No changes to OKX CryptoScalp Pro code, parameters, thresholds, logs, tests or execution workflows.
- No automatic integration of Momentum Radar findings into the OKX bot.
- No paid access, account changes, external publication or bulk data acquisition without explicit authorization.
- Preserve raw source records and conflicting observations; never silently overwrite them.
- Do not claim production multi-agent execution until a deployed runtime and worker evidence exist.

## 10. Next milestone

**Phase 1 Milestone 1:** produce a reproducible, provenance-complete daily OHLCV quality matrix for the initial ten-symbol candidate cohort using permitted acquisition routes. This is the next deliverable; it is not a new Phase 0.3 gate.
