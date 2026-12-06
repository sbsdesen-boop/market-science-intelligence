# Historical OHLCV and Google Trends Overlap Plan — WF-2026-001

**Plan ID:** MSI-MARKET-OVERLAP-PLAN-001  
**Version:** 0.2  
**Prepared:** 2026-12-06 UTC  
**Status:** DESIGN COMPLETE / EMPIRICAL OVERLAP NOT YET VERIFIED / ARCHIVE TERMS REVIEW REQUIRED  
**Primary feasibility asset:** Bitcoin  
**Primary market candidate:** Binance Spot BTCUSDT, UTC daily klines  
**Attention candidate:** Google Trends UI CSV, one frozen Bitcoin Topic or Search term

## 1. Decision summary

A narrow Bitcoin feasibility study appears technically plausible over the approximate five-year Google Trends rolling window because Binance Spot BTCUSDT daily klines were retrieved for sample dates in December 2021 and December 2026. This is not yet a verified continuous overlap: no Google Trends CSV has been exported, the actual Trends chart interval is unknown, and no complete daily OHLCV span has been downloaded or quality-checked.

Massive is a documented alternate provider and current-date comparison source, but the current Massive plan did not authorize tested BTCUSD historical aggregate requests for 2016, 2017, 2018 and 2020. A 2024 request returned a rate-limit warning, which is inconclusive rather than evidence of entitlement. Massive cannot currently be treated as a proven source for the full five-year overlap or the 2016–2026 historical objective.

**Current readiness:** GO for bounded BTC data-coverage feasibility design; STOP for modeling, broad-market claims, or historical predictive claims.

## 2. Evidence observed on 2026-12-06

### Google Trends
- Proposed UI query: one Bitcoin Topic if the exact Topic is unambiguous; otherwise the literal Search term Bitcoin.
- Proposed filters: Worldwide, Web Search, All categories, Past 5 years.
- The five-year window is rolling. On the preparation date its approximate start is 2021-12-06, but the actual first observation date and chart granularity must come from the downloaded CSV.
- No UI export, CSV parse, three-vintage repeatability test, or terms review has been completed.
- Trends is normalized and query/range-relative, not absolute search volume. Historical export retrieval now does not prove point-in-time availability at the historical observation date.

### Binance Spot
Small connector probes retrieved BTCUSDT 1d klines with UTC timezone explicitly requested for:
- 2017-08-17 through 2017-08-21: 5 rows;
- 2021-12-01 through 2021-12-05: 5 rows;
- 2026-12-01 through 2026-12-05: 5 rows.

A 2016-01-01 through 2016-01-05 BTCUSDT request returned an empty result. This is consistent with the pair not yet being listed, but the probe alone is not a full listing-history audit. The 2021 sample is adjacent to the approximate start of the proposed Trends window; it does not prove complete coverage from 2021-12-06 onward.

Binance kline records expose UTC open time, OHLC, base volume, close time, quote volume, trade count, taker-buy base/quote volume and an additional trailing field. Preserve original raw arrays and their field meaning; do not reduce raw responses to close-only data.

### Massive
Documented crypto paths:
- Custom OHLCV bars: /v2/aggs/ticker/{cryptoTicker}/range/{multiplier}/{timespan}/{from}/{to}. Its t field is the Unix millisecond timestamp for the start of the aggregate window; fields include OHLC, v, vw and n.
- Grouped daily crypto summary: /v2/aggs/grouped/locale/global/market/crypto/{date}. Its t field is the Unix millisecond timestamp for the end of the daily aggregate window; fields include ticker, OHLC, v, vw and n.
- Crypto ticker reference: /v3/reference/tickers, with active/date filters and pagination.

Observed plan/access results:
- BTCUSD daily custom bars for 2016, 2017, 2018 and 2020 returned NOT_ENTITLED.
- BTCUSD daily custom bars for 2024 returned RATE_LIMIT; entitlement remains unknown for that request.
- Grouped daily crypto summary for 2016 returned NOT_ENTITLED.
- Grouped daily crypto summary for 2026-12-05 returned records.
- A current BTCUSD ticker-reference lookup returned one record. A historical reference query for 2016 returned empty. A broad active=false query returned empty in the tested call; this does not prove no delisted instruments exist.
- Current ticker discovery is paginated and must not be described as complete until all pages are collected and reconciled.

Massive 2026 BTCUSD daily bars differ from Binance BTCUSDT values in the existing smoke test. Venue, instrument, quote and methodology differences must be reconciled; do not merge raw volume or assume exact price equality.

## 3. Proposed coverage matrix

| Source / series | Expected period | Observed evidence | Current status | Permitted use now |
|---|---|---|---|---|
| Google Trends Bitcoin UI | Rolling five years, approx. 2021-12-06 onward as of preparation date | Protocol only; no export | Unverified | Design only |
| Binance Spot BTCUSDT 1d UTC | Pair history from listing onward; sample available in 2017, 2021, 2026 | 5 rows in each sampled window; 2016 empty | Partially demonstrated | Small feasibility probes; not yet continuous panel |
| Massive Crypto X:BTCUSD 1d custom bars | Provider history subject to plan entitlement | 2026 sample available; 2016/17/18/20 not entitled; 2024 rate limited | Insufficient for five-year history on tested plan | 2026 cross-provider smoke test only |
| Massive grouped crypto daily | Date-specific global ticker summary | 2026-12-05 returned records; 2016 not entitled | Partial / plan-limited | One-day market snapshot only |
| Binance current Spot exchange metadata | Current trading symbols | Prior Phase 0.3 report recorded 1,388 symbols | Current universe only | Current inventory; not historical survivorship universe |
| Binance USDⓈ-M futures metadata | Current futures instruments | Prior Phase 0.3 report recorded 961 symbols, 822 TRADING | Current derivatives universe only | Separate derivatives inventory; not a spot substitute |

The approximate Trends start date is not an observed coverage boundary. Replace it with the actual CSV first date after export.

## 4. Primary pilot architecture

### Stage A — freeze the one-asset market series
- Instrument: Binance Spot BTCUSDT.
- Interval: 1d, explicit UTC timezone.
- Primary market timestamp: kline open time; define bar_start_utc from the open timestamp and bar_end_utc as the next UTC midnight.
- Primary price: raw close; calculate log returns only after duplicate, gap, order and completeness checks.
- Preserve base volume (BTC), quote volume (USDT), trade count, taker-buy base/quote volumes and original raw payload separately.
- Exclude the current incomplete UTC day.
- Record symbol listing start, status and any symbol/quote changes. Do not infer full historical listing state from today's exchangeInfo response.

### Stage B — export and validate Trends
- Follow MSI-DATA-PROTOCOL-GTRENDS-001 v0.1.
- Freeze one Bitcoin Topic or one exact Search term; never switch silently.
- Export timeline chart, save raw CSV, query URL, filters, retrieval timestamp and SHA-256.
- Record actual observation interval and first/last dates.
- Obtain at least three retrieval vintages before accepting series stability.
- Terms and attribution review plus independent preflight review are mandatory before reuse.

### Stage C — choose the common frequency without upsampling
- If Trends returns daily observations, join to Binance UTC daily bars only after verifying date convention and complete-day semantics.
- If Trends returns weekly observations, aggregate Binance daily OHLCV into fixed UTC weeks. Use weekly close-to-close returns and a prespecified weekly realized-volatility calculation; do not interpolate or forward-fill Trends to daily.
- If Trends returns monthly observations, aggregate market data to matching UTC calendar months and reassess whether the sample size is useful.
- If the returned interval is irregular or its timezone cannot be established, classify overlap as inconclusive.
- Never convert a coarser attention series into a higher-frequency predictor by repetition or interpolation.

### Stage D — define usable overlap
The usable interval is the intersection of: actual Trends observation dates after excluding partial endpoints and invalid/suppressed observations; continuous quality-passing Binance BTCUSDT bars; and any preregistered warm-up period required by market controls.

Do not hardcode the approximate 2021-12-06 start as an empirical fact. Report first/last valid Trends observation, first/last valid market bar, intersection start/end, common observation count, exclusions and reasons, actual frequency, and missingness. No model is authorized by this plan. Minimum sample size and statistical design must be predeclared after actual frequency and overlap are known, not selected after inspecting results.

## 5. Data quality and anti-leakage rules

### OHLCV
- Unique instrument + interval + bar_start key.
- Strictly increasing UTC timestamps; identify duplicate, missing, out-of-order and partial bars.
- OHLC consistency: high >= max(open, close, low); low <= min(open, close, high); positive prices.
- Do not synthesize missing bars or equate missing bars with zero-volume bars.
- Preserve provider-native volume units. Binance BTC base volume and USDT quote volume are distinct; Massive v is provider-defined and must not be assumed equivalent without documentation.
- Retain raw and transformed values separately with transformation code/version.
- Verify final day is complete before calculating close-to-close returns.

### Attention and timing
- Preserve query object type, selected label, geography, category, search property, requested range, actual interval, export time, timezone and raw checksum.
- Treat 0/low-volume/suppressed values according to source semantics; do not silently convert them to no searches.
- Trends history exported later may be revised and is not automatically a point-in-time vintage.
- Distinguish observation date from retrieval timestamp and from when the value became available to a researcher.
- No same-day predictive claim unless exact availability cutoff is established. Prefer lagged attention features for any future experiment, with lag frozen in advance.
- Test reverse direction (past volatility/returns -> future search interest) as well as attention -> future volatility.

## 6. Universe and expansion policy

The first overlap test is BTC-only. It is not a whole-market scan.

Only after BTC passes:
1. Define a survivorship-aware asset cohort with a predeclared selection date and inclusion rule.
2. Include historical delistings where a reliable source exists; today's active list is not the historical universe.
3. Keep each Google Trends query object as a separate normalized series. Do not compare raw 0–100 levels across assets or requests.
4. Add assets only where an unambiguous Topic or exact Search term can be frozen.
5. Keep Binance Spot, Binance USDⓈ-M, Binance COIN-M, Massive crypto aggregates and other venues as separate datasets.
6. Treat futures funding, open interest and liquidation data as separate extensions, not OHLCV replacements.
7. Cross-check a stratified sample of assets and dates on a second authorized provider before calling data quality validated.

## 7. 2016–2026 objective and source strategy

The 2016–2026 Momentum Radar event archive has a different scope from this Google Trends feasibility pilot. A rolling five-year Trends export in December 2026 cannot support a 2016–2021 attention history.

For the 2016–2026 OHLCV objective:
- Binance Spot BTCUSDT does not cover 2016; its first observed probe is 2017-08-17.
- Massive historical crypto aggregates were not entitled for tested pre-2024 requests on the current account plan.
- A separate source strategy is required for pre-2021 OHLCV and delisted-asset coverage. Candidate exchange archives or licensed historical providers must be evaluated by asset, venue, quote currency, instrument type, terms and exact UTC coverage.
- Do not backfill missing years with a different venue/provider without retaining source identity and a documented source-break indicator.
- Do not claim whole-market coverage from available tests.

## 8. Next execution sequence

1. Complete Google Trends terms and independent preflight review.
2. Perform the first manual BTC Trends export and populate the manifest; no automated scraping.
3. Retrieve a bounded Binance BTCUSDT daily sample covering actual Trends interval, in paginated/chunked requests that respect connector limits.
4. Run raw integrity checks and compute exact common date range.
5. Repeat Trends export on two additional dates and quantify revisions.
6. Compare a small overlapping sample against Massive only where the plan permits; otherwise record entitlement limitation and do not substitute undocumented data.
7. Submit protocol and overlap report to a separate reviewer.
8. Only after acceptance, preregister analysis design and begin modeling.

## 9. Evidence classification

**Verified in this probe**
- Binance Spot BTCUSDT daily kline requests returned data for sampled dates in 2017, 2021 and 2026 with UTC timezone explicitly requested.
- The 2016 BTCUSDT sample request returned no rows.
- Massive 2026 BTCUSD custom daily bars and a 2026 grouped daily crypto response returned data.
- Massive pre-2024 custom aggregate probes (2016, 2017, 2018, 2020) returned NOT_ENTITLED; 2024 returned RATE_LIMIT.
- Massive endpoint documentation distinguishes custom-bar start timestamps from grouped-day end timestamps.

**Research hypothesis / planning assumption**
- A BTC-only overlap should be feasible over a substantial part of the rolling five-year Trends window using Binance Spot, if UI export returns stable observations and daily market series is complete.

**Unknown / not verified**
- Exact Google Trends first/last dates and actual granularity.
- Continuous Binance BTCUSDT bar completeness across entire overlap.
- Google Trends export reproducibility and use-specific terms.
- Historical delisted-asset coverage.
- Massive historical crypto entitlements beyond tested dates.
- Multi-asset and cross-provider completeness.

## 10. Source references
- Binance Spot API documentation: https://developers.binance.com/docs/binance-spot-api-docs
- Binance Kline/Candlestick endpoint: https://developers.binance.com/docs/binance-spot-api-docs/rest-api/market-data-endpoints#klinecandlestick-data
- Massive Custom Bars (Crypto): https://massive.com/docs/crypto/aggregates/custom-bars
- Massive Grouped Daily (Crypto): https://massive.com/docs/crypto/aggregates/daily-market-summary
- Massive All Tickers: https://massive.com/docs/rest/crypto/tickers/all-tickers
- Google Trends FAQ: https://support.google.com/trends/answer/4365533
- MSI Trends protocol: social-media-intelligence/GOOGLE_TRENDS_UI_CSV_PROTOCOL_v0.1.md
- MSI market data contract: markets/PUBLIC_ATTENTION_MARKET_DATA_CONTRACT.md

Provider documentation and connector probes do not establish rights to bulk-store or redistribute data. Source terms review remains required.


## 11. Binance Vision archive discovery (2026-12-06 addendum, v0.2)

The official Binance Public Data repository documents the Binance Vision archive at https://data.binance.vision/ and states that it distributes public market datasets as daily or monthly files. Its README describes Spot klines as originating from the Spot klines API and provides the 12-column field layout: open time, OHLC, base volume, close time, quote volume, trade count, taker-buy base volume, taker-buy quote volume and ignore. It documents SHA-256 checksum sidecar files and a corrections/update archive. The repository's download helpers include a default historical start date of 2020-01-01; this is a helper default, not proof that older files do not exist. A separate bounded API probe returned BTCUSDT daily klines in August 2017, but archive-file availability for every historical date and symbol still needs direct verification.

### Material terms restriction

The repository's TERMS_AND_CONDITIONS.md, version 1.0 last updated 2026-08-26, says:
- datasets are provided under CC BY-NC-SA 4.0 plus supplemental Vision Dataset Terms;
- permitted use is limited to academic research, non-monetized open educational projects, personal non-production historical backtesting and non-commercial open-source data-science evaluations;
- commercial use is excluded and requires a separate written enterprise data licence;
- live proprietary trading execution, automated commercial order generation, compensated signal distribution and integration into commercial trading-bot platforms are prohibited;
- redistributed derivative works must carry attribution and the same CC BY-NC-SA terms;
- access must respect rate limits and download protocols; circumvention/impairing automation is prohibited.

**MSI gate:** the source is registered as metadata_checked only. No download or reuse is approved. The project owner must review the full current terms and confirm that the intended MSI research/storage/distribution context is non-commercial and compatible before any archive retrieval. This source must not be connected to OKX CryptoScalp Pro or any live/commercial trading system.

### Revised source strategy

- Binance Vision is now a candidate for the 2017-2026 Spot OHLCV history, subject to direct archive-file availability, checksum validation, pair lifecycle coverage and terms review.
- It does not solve the 2016 gap for BTCUSDT and does not automatically provide a complete delisted-asset universe.
- The archive supports separate Spot, USD-M Futures and COIN-M Futures datasets; keep them separate.
- The README notes Spot timestamps from 2025-01-01 onward are in microseconds in the archive. The API probe returned millisecond timestamps. Normalize only in a derived field after detecting source and timestamp unit; preserve original raw values.
- Because Binance Vision can publish corrections to archived files, preserve download vintage, retrieval timestamp, file checksum and any relevant update-file relationship.

### Source references
- Official repository README: https://github.com/binance/binance-public-data/blob/master/README.md
- Official terms: https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md
- Archive: https://data.binance.vision/

