# WF-MR-001 — Source Provenance and Terms Review

**As of:** 2026-12-08 UTC  
**Evidence grade:** E2 for documentation/terms interpretation; file coverage not yet assessed  
**Review status:** Initial Knowledge Agent pass; independent validation pending

## Official sources inspected

1. Binance Public Data repository README  
   https://github.com/binance/binance-public-data/blob/master/README.md  
   Repository describes data.binance.vision as its public historical-data archive, organized into daily/monthly files. It documents Spot, USD-M Futures and COIN-M Futures datasets, file schemas, checksum companions, and a correction/update history.

2. Binance Vision Dataset Terms v1.0  
   https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md  
   Version 1.0, last updated 2026-08-26. Clauses 3.1–3.4 state CC BY-NC-SA 4.0 licensing for datasets unless otherwise designated and exclude commercial licensing absent a separate written enterprise data licence. Clauses 4.1–4.5 limit non-commercial use categories and prohibit live proprietary trading execution, compensated signal distribution, resale, commercial exploitation and integration into commercial financial products.

3. Binance Public Data issue #502 and maintainer response  
   https://github.com/binance/binance-public-data/issues/502  
   A repository maintainer response dated 2026-11-05 states that purely private use by an individual falls within clause 4.1's 'algorithmic historical backtesting for purely personal non-production research'; it also says that use beyond that should be referred to data.license@binance.com. The response distinguishes data.binance.vision from data-api.binance.vision and says to rely only on data.binance.vision and endpoints it lists. This is a maintainer response in a public issue, not a separately executed enterprise licence.

## Technical facts from official README

- Spot data from 2025-01-01 onward uses microsecond timestamps (the README's stated boundary).
- Spot kline schema includes open time, OHLC, base volume, close time, quote asset volume, trade count, taker-buy base and quote volume.
- USD-M Futures and COIN-M Futures have distinct kline schemas and volume semantics; do not merge them with Spot or with each other.
- ZIP files have sibling .CHECKSUM files for integrity checking.
- The repository lists archive corrections/updates, including a 2022-08-08 kline correction package and a 2022-04-21 aggregate-trade update package.
- The README says daily files are published the next day and monthly files at the first Monday of the month. These are publication cadence descriptions, not proof of complete historical coverage.

## Rights classification for this pilot

- Publicly reachable: documented.
- Metadata checked: official README and terms inspected.
- Terms status: terms reviewed for this narrowly defined pilot.
- Permitted scope: private, non-production historical research/backtesting, according to the maintainer's public clarification of clause 4.1.
- Not permitted under the cited terms: live proprietary trading execution using these datasets, commercial order generation, compensated signal distribution, resale or commercial product integration.
- Broader use: NOT APPROVED; obtain written clarification/licence from Binance before any use outside clause 4.1.

## Evidence and limitations
- The official README and terms are first-party repository documents.
- The issue response is a maintainer clarification, not a bespoke contract for this project.
- No legal opinion is offered.
- No file-level object listing, delisted-symbol inventory, per-symbol date coverage, or independent reproduction has been completed.
- A .CHECKSUM verifies file integrity against a supplied digest; it does not establish completeness, correctness of market semantics, or absence of upstream corrections.

## Next handoff
Market Agent: inspect bounded archive index metadata and produce a manifest sample by market type, without downloading ZIP payloads. Independent Validation Agent must review source identity, terms interpretation and technical claims separately.
