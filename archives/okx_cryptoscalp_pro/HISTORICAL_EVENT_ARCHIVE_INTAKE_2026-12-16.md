# OKX CryptoScalp Pro — Historical Event Archive Intake (separate workstream)

**Intake date:** 2026-12-16  
**Source:** User-supplied `2016-2026_Kripto_Piyasasi_Tarihsel_Olaylar_Arsivi.docx` (prepared 2026-11-18; stated scope through 2026-11-18).  
**Status:** ARCHIVE INTAKE / SOURCE CLAIMS NOT INDEPENDENTLY VERIFIED  
**Boundary:** This is a reference archive for the separate OKX CryptoScalp Pro workstream. It is not Momentum Radar evidence, a live feed, a trading rule, or authorization to modify the bot.

## 1. What the source contains
- BTC annual performance table for 2016–2026 YTD.
- Selected chronology of crypto-market events from the 2016 halving through 2026 macro, ETF-flow, exchange-security and liquidation developments.
- Selected BTC post-event +30d, +90d and +365d return table.
- Event predictability discussion: scheduled events, expectation surprise, systemic-risk indicators, surprise events and prior pricing.
- Suggested event schema: event ID, UTC publication/event times, category, asset scope, source URL, surprise/sentiment/severity/confidence, pre-event regime, post-event returns, volatility, volume/spread/depth, derivatives, controls and after-cost tradability.
- Suggested evaluation discipline: use only information available before the event, separate horizons, BTC/ETH/altcoins, account for fees/spread/slippage/latency, compare technical-only vs technical-plus-news and preserve untouched out-of-sample periods.

## 2. Evidence classification
### Source-derived content
The chronology, annual-return values, event descriptions and +30/+90/+365 return table are reproduced as claims from the supplied document. They are not independently confirmed by this intake.

### Research hypotheses
- Scheduled events may be partially priced before their official timestamp.
- Surprise relative to consensus may matter more than headline polarity.
- Exchange, stablecoin, leverage and liquidity stress may be useful risk-context variables.
- News may be more appropriate as a regime/risk/avoid-trading context than as a standalone BUY/SELL trigger.

### Unverified / missing
- Exact first-publication UTC timestamp for most events.
- Primary-source verification and independent corroboration for every event.
- Underlying daily BTC price series, UTC cutoff, venue/index definition and calculation script for the return table.
- Whether +30/+90/+365 windows start at event-day close or next close for every row; the document says event-day close, but calculations are not supplied.
- Full methodology for annual returns, 2026 YTD cutoff and price-provider differences.
- Several entries are month-only and cannot support intraday event windows.
- The event list is explicitly selected, not exhaustive.
- Event overlap, prior expectations, macro controls and selection bias have not been resolved.

## 3. Required agent review — separate from Momentum Radar
This is a staged manual review plan, not a claim that autonomous agents have run.

| Role | Assignment | Required artifact |
|---|---|---|
| Archive Curator | Preserve the supplied chronology; normalize event IDs and mark date precision (timestamp/day/month). | Event inventory with immutable source references |
| Source & Fact Auditor | Verify each event against primary sources first; distinguish event, publication, implementation and correction times. | Claim-by-claim source audit |
| Market-Reaction Analyst | Recompute BTC returns only if a clearly identified, permitted price series and calculation inputs are supplied/approved. No data acquisition is authorized here. | Reproducible calculation specification or BLOCKED record |
| Methodology Red-Team | Review event-window definitions, overlap, confounding, look-ahead, survivorship, base rates and selected-event bias. | Challenge report and falsifiers |
| Synthesis Editor | Separate verified facts, hypotheses and unresolved items; do not issue bot changes. | Versioned archive addendum |

## 4. Minimum event record
`event_id`, `event_name`, `event_category`, `asset_scope`, `event_time_utc`, `first_publication_time_utc`, `retrieval_time_utc`, `timestamp_precision`, `primary_source_url`, `corroborating_sources`, `verification_status`, `pre_event_context_cutoff_utc`, `price_series_id`, `venue_or_index`, `quote_currency`, `daily_cutoff_utc`, `return_window_definition`, `calculation_version`, `event_overlap_ids`, `limitations`.

Never fill unknown timestamps with midnight or infer a precise timestamp from a date-only record.

## 5. Separation and safety rules
- Keep this archive in its own `archives/okx_cryptoscalp_pro/` namespace.
- Do not merge it into Momentum Radar case counts, model features or agent doctrine without an explicit crosswalk and provenance review.
- Do not edit OKX code, parameters, thresholds, logs, credentials, tests, deployment or live runtime.
- Do not trigger any exchange data download or historical tracking.
- A historical correlation or post-event return is not evidence of causality or a usable trading edge.

## 6. Initial review priorities
1. Verify the highest-impact event claims and exact primary-source dates.
2. Audit the annual BTC return table and selected +30/+90/+365 return calculations; retain provider/cutoff differences.
3. Split event records into exact-time, date-only and month-only precision classes.
4. Identify duplicate/overlapping events and events whose descriptions contain later interpretation rather than contemporaneous fact.
5. Keep all records at ARCHIVE_ONLY until their evidence status is upgraded by inspectable sources and reproducible calculations.
