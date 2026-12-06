# Phase 0.3 — Historical Symbol Inventory and Archive Coverage v0.2

**Prepared:** 2026-12-07 UTC  
**Status:** IN PROGRESS — alphabetic Spot namespace inventory completed at folder-name level; USD-M namespace inventory parsed; COIN-M parsed subset captured.  
**Rights gate:** HOLD. No ZIP, CSV, checksum, trade or OHLCV payload was downloaded.

## 1. Method and evidence boundary

Read-only S3-compatible ListObjects queries were made against Binance Vision using alphabetic CommonPrefixes partitioning. The inventory records exact folder names exposed by the listing text. It does not establish official listing/delisting dates, continuous tradability, valid candle rows, checksum integrity, or permitted reuse.

Two Spot packaging paths were compared independently:
- `data/spot/monthly/klines/<SYMBOL>/`
- `data/spot/daily/klines/<SYMBOL>/`

These are archive packaging directories. For daily-candle coverage, the relevant interval child is `1d/`, e.g. `data/spot/monthly/klines/BTCUSDT/1d/`.

## 2. Spot symbol folder master

Alphabetic A-Z prefix extraction yielded:
- Monthly packaging: **3,729** raw symbol folders
- Daily packaging: **3,737** raw symbol folders
- Present in both: **3,716**
- Monthly-only: **13**
- Daily-only: **21**
- Union of distinct raw symbols: **3,750**

The Spot master CSV contains the union with independent monthly/daily presence flags:
`markets/BINANCE_VISION_SPOT_SYMBOL_FOLDER_MASTER_2026-12-07_v0.1.csv`

### Monthly-only folders (13)
`BNBUSDSOLD`, `BTCUSDSOLD`, `OLDSKYBNB`, `OLDSKYBTC`, `OLDSKYETH`, `SKYCOINBNB`, `SKYCOINBTC`, `SKYCOINETH`, `USDSBUSDSOLD`, `USDSOLDPAX`, `USDSOLDTUSD`, `USDSOLDUSDC`, `USDSOLDUSDT`.

### Daily-only folders (21)
`ANTBUSDT`, `ARTYBUSDT`, `EWJBUSDT`, `EWTBUSDT`, `EWZBUSDT`, `EWZSBUSDT`, `FRHCBUSDT`, `IBITBUSDT`, `IGVBUSDT`, `IWMBUSDT`, `MELIBUSDT`, `MINIMAXBUSDT`, `MONTRY`, `MONUSDC`, `MONUSDT`, `NUBUSDT`, `SOXXBUSDT`, `TENCENTBUSDT`, `TTWOBUSDT`, `USDCTHB`, `ZHIPUBUSDT`.

Interpretation: parent-folder mismatches are archive packaging differences, not proof of a market's official listing/delisting status. They must remain separate in the source table.

### Prefix counts (Spot)
The extraction counts by first character are recorded below as monthly / daily:
- A 395 / 397
- B 348 / 346
- C 185 / 185
- D 145 / 145
- E 186 / 190
- F 127 / 128
- G 126 / 126
- H 96 / 96
- I 91 / 94
- J 29 / 29
- K 67 / 67
- L 151 / 151
- M 187 / 192
- N 131 / 132
- O 115 / 112
- P 186 / 186
- Q 34 / 34
- R 154 / 154
- S 329 / 327
- T 181 / 183
- U 110 / 106
- V 60 / 60
- W 103 / 103
- X 111 / 111
- Y 25 / 25
- Z 57 / 58

Coverage note: all A-Z partitions were queried. The present extraction did not retain a formal per-prefix continuation-token audit artifact; therefore the counts are a strong namespace inventory, but the strict pagination audit remains open.

## 3. Spot monthly 1d archive date-range sample

The following ranges were read directly from monthly 1d ZIP key names. ZIP and CHECKSUM payloads were not fetched.

| Symbol | First month | Last month | Month keys | Missing months in observed span |
|---|---:|---:|---:|---:|
| BTCUSDT | 2017-08 | 2026-10 | 111 | 0 |
| ETHUSDT | 2017-08 | 2026-10 | 111 | 0 |
| ADAUSDT | 2018-04 | 2026-10 | 103 | 0 |
| AAVEUSDT | 2020-10 | 2026-10 | 73 | 0 |
| ADABIDR | 2021-06 | 2023-09 | 28 | 0 |
| ADAPAX | 2019-03 | 2020-04 | 14 | 0 |
| AAVEUPUSDT | 2020-11 | 2021-11 | 13 | 0 |
| SHIBUSDT | 2021-05 | 2026-10 | 66 | 0 |

Two parent symbol folders from the monthly namespace did not expose any 1d ZIP key in the queried child prefix:
- `BNBUSDSOLD`
- `OLDSKYBNB`

This is an important control: a symbol parent folder does not guarantee a usable 1d archive.

These are 10 targeted samples, not the 3,750-symbol first/last/gap scan. A zero missing-month result means only that the visible monthly key sequence was contiguous; it does not validate the contents of the ZIP or the number of daily candles inside it.

## 4. Derivatives archive namespace inventory

The separate futures master CSV was created:
`markets/BINANCE_VISION_FUTURES_SYMBOL_FOLDER_MASTER_2026-12-07_v0.1.csv`

Parsed folder counts:
- USD-M monthly kline folders: **1,063**
- COIN-M monthly kline folders: **272 confirmed parsed names**
- Combined committed rows: **1,335**

USD-M: all A-Z prefix responses yielded parseable folder names. This is an archive folder count, not a count of unique underlying assets or current active contracts.

COIN-M: 272 exact folder names were parsed. Five alphabet partitions (H, J, P, Q, Y) returned malformed/non-parseable text and were excluded. **272 is a lower bound, not the total.** Expiry-dated contracts (e.g. `BTCUSD_...`) and perpetual contracts (`BTCUSD_PERP`) remain distinct rows.

No per-contract 1d first/last month, expiry calendar, contract multiplier, or settlement metadata was established in this pass.

## 5. Dataset run reconciliation

The earlier TinyFish exploratory dataset `f5457ad8-26e1-443c-9cae-bed758080b28` completed with 70 rows. It is not used as the master inventory: it contains a narrow sample, mixes market families, and some date ranges were read from non-1d intervals. An attempt to extend it directly to 250 rows was refused because the available wallet balance covered only 70 additional rows; no top-up was made. The S3 prefix extraction and committed CSV masters above provide the current evidence base instead.

## 6. Evidence classification

### Verified from listing metadata
- Spot monthly/daily parent-folder counts and their exact set differences as recorded in the master CSV.
- 1d monthly archive first/last months and contiguous month-key spans for the eight positive samples above.
- USD-M archive folder count 1,063.
- COIN-M 272 parsed folder names, with five prefix-query output failures excluded.

### Research hypotheses
- Legacy quote-currency symbols and dated/perpetual futures folder suffixes may identify delisted, migrated, or expired instruments. They are candidates for lifecycle matching only.

### Not yet verified
- Formal pagination/continuation audit for every alphabet partition.
- 1d first/last/gap coverage for every Spot symbol.
- 1d first/last/gap coverage for each USD-M and COIN-M contract.
- Official Binance listing/delisting announcements and alias transitions.
- OHLCV rows, checksums, correction payloads, source rights, or data completeness.

## 7. Rights and project boundaries

Binance Vision acquisition remains on HOLD pending documented use-rights review. This pass used directory/key-name metadata only. It did not retrieve archive payloads or perform market-data calculations. Kraken archive remains unmerged/unextracted. Massive historical entitlement limitations remain separate. CI is frozen after successful Run #12. OKX CryptoScalp Pro remains untouched and separate.

**Gate 1 remains NOT PASSED.** The Spot folder inventory is now materially broader, but the historical market universe and its lifecycle are not yet validated.
