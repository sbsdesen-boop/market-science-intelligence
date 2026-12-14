# Momentum Radar — Günlük OKX Snapshot Raporu
**Gözlem zamanı:** 2026-12-14 10:00–10:23 UTC (rankings sayfasının tarayıcı tarafından “today” olarak alınma zamanı kesin timestamp vermiyor; BTC raw ticker ise 10:00:47.523 UTC).
**Araştırma aşaması:** Phase 1 aktif; Phase 0.3, proje sahibinin 2026-12-09 kararıyla CLOSED.

## 1. Devamlılık ve kaynak kontrolü
- 2026-12-13 OKX raporu ve continuation kaydı okundu; önceki bulgu: PONS 12 Aralık UTC close-to-close +20% doğrulanmış (Spot/SWAP/FUTURES ayrı), TNSR/BARD intraday spike-giveback WATCH; pre-breakout Radar tespiti kanıtlanmamış.
- Issue #34 (Context Keeper), Issue #35 (MR-19 HYPOTHESIS/PROPOSED), açık WF-MR-002 ve Phase 1 işleri kontrol edildi.
- Master Research Roadmap v2.0 (2026-11-23) ve SIX_SCIENTIFIC_RESEARCH_LAYERS_METHODOLOGY_v1.0 (SHA 3ae893bb054601b1d2e757dfdff38af9073997ac) referans alındı. Founder doctrine dosyası main dalda yok; PR #30 taslak/unmerged olarak kalıyor.
- Erişilebilir Library araması bu turda yeni, işlenmemiş video/transkript göstermedi. Yerel SQLite/worker çıktıları bu çalışma ortamında erişilebilir değil; WF-MR-002 bağımsız doğrulaması yapılmadı.

## 2. Kapsam ve veri kalitesi
**Kısmi ranking snapshot taraması; tam evren taraması değildir.** OKX global Spot ranking, OKX US Spot ranking, OKX TR Spot ranking ve OKX Europe Futures ranking incelendi. OKX resmi toplu ticker endpointleri açıldı ancak SPOT/SWAP/FUTURES toplu JSON gövdesi araç tarafından ayrıştırılabilir sunulmadı. PROMPT/NES/ACT için tekil ticker/candle endpointleri de bu turda erişim hatası verdi. Bu nedenle bunlara raw OHLCV, RVOL, EMA/RSI/MACD veya spread değeri atanmamıştır.
- OKX Spot global ranking 24h değişim ve turnover gösteriyor; sayfa snapshot timestamp'ini açıklamıyor.
- OKX US ve TR/Europe locale sayfaları aynı varlıkların yönünde/değerinde fark gösterebiliyor. Bu sayılar tek senkronize borsa gözlemi gibi birleştirilmedi.
- UTC gün kapanışı için gerekli 1Dutc kapanmış mumlar bu turda alınamadı. Rolling 24h ranking yüzdesi, UTC daily close-to-close etiketi yerine kullanılmadı.

## 3. Piyasa rejimi
- OKX BTC-USDT raw ticker: last 46,867.6; open24h 48,115; high24h 48,165.7; low24h 46,762.4; rolling24h yaklaşık **−2.59%**; sodUtc0 47,599.7'ye göre UTC gün içi yaklaşık **−1.54%**. Snapshot ts: 2026-12-14 10:00:47.523 UTC. 24h quote volume yaklaşık 297.87M USDT.
- Global Spot ranking BTC 46,848.90 ve −2.30% gösterdi; aynı pencere kesinliği yok.
- Rejim tanımı: BTC zayıf/negatif. Dominans, toplam piyasa hacmi, altcoin breadth ve aday beta/korelasyon hesaplanmadı.

## 4. Spot — doğrudan gözlenen ranking adayları
| Varlık | OKX Global Spot 24h | Turnover | Arşiv durumu | Veri statüsü |
|---|---:|---:|---|---|
| NES-USDT | +29.56% | $1.24M | Önceden izlenen NES; yeni kayıt açılmadı | Ranking snapshot; raw ticker/OHLCV yok |
| PROMPT-USDT | +25.21% | $1.33M | Önceki aday havuzunda PROMPT adı mevcut; timeline doğrulaması gerekli | Ranking snapshot; raw ticker/OHLCV yok |
| ACT-USDT | +17.18% | $1.01M | Bu turda arşivde eşleşen vaka doğrulanmadı | Yeni ranking-only gözlem |
| WOO-USDT | +9.94% | $599.84K | Bu turda vaka doğrulaması yok | Ranking-only |
| MON-USDT | +9.63% | $5.16M | Önceki raporlarda aday geçmişi olabilir; arşivde vaka satırı doğrulanmadı | Ranking-only |

**Karşılaştırma uyarısı:** OKX TR sayfasında PROMPT −16.51%, NES −10.13% görünürken global sayfada sırasıyla +25.21% ve +29.56% gösterildi. Bu önemli locale/snapshot uyuşmazlığıdır; güncel raw ticker ile çözülemedi. PROMPT/NES değerlerini doğrulanmış rolling24h hareketi olarak kabul etmiyoruz.

## 5. SWAP ve FUTURES — ayrı görünüm
- **SWAP:** bu turda doğrulanmış tekil SWAP aday verisi yok; toplu endpoint gövdesi okunamadı.
- **FUTURES ranking (OKX Europe, USD UM):** OUSD +31.75% (turnover €53.27K; funding +0.005%), NESUSD +27.17% (turnover €282.97K; funding −0.115%), ACTUSD +18.50% (turnover €204.65K; funding +0.005%). OI alanı boş gösterildi.
- Bu satırlarda tam instrument ID, settlement/contract subtype ve raw OHLCV doğrulanmadı. “USD UM” etiketi tek başına kesin instId/subtype kanıtı sayılmadı; spot ile hacimler birleştirilmedi.

## 6. Sınıflandırma
- **Erken momentum / gelişen momentum:** bu turda timestamp'li fiyat aralıkları ve öncesi hacim serisi olmadığı için doğrulanmış sınıflandırma yok.
- **Rolling24h güçlü hareket adayları:** NES ve PROMPT (Spot ranking-only); OUSD ve NESUSD (Futures ranking-only). Global/locale farkı ve raw ticker eksikliği nedeniyle aday statüsünde.
- **UTC günlük close-to-close ≥20%:** bugün yeni doğrulama yok; 14 Aralık günlük mum kapanmadı ve 1Dutc seri alınamadı.
- **Intraday ≥20%:** bugün için OHLC high/close zaman serisi doğrulanmadı.
- **Başarısız spike / giveback:** yeni etiket yok. Önceki BARD/TNSR WATCH takibi arşivden devam etmeli; bugünkü ranking snapshot tek başına sonuçlandırmaz.

## 7. Bugün Radar büyük yükselişten ÖNCE aday belirledi mi?
**Hayır / doğrulanamıyor.** Bu çalıştırmada Radar'ın olaydan önce kaydettiği first-detection UTC timestamp + fiyat kaydı yok. Ranking sayfasındaki mevcut 24h yüzde değişimleri pre-breakout tespiti değildir. Yeni bir erken yakalama iddiası kurulmadı.

## 8. Hipotez uyumu / inceleme önceliği (skor değil)
- NES ve PROMPT için ilk kontrol: global/locale uyuşmazlığını çözmek üzere tekil raw ticker + 1Dutc/4h/1h/15m/5m kapanmış mumları, ardından olay öncesi range/RVOL ve BTC-relative strength. Bu veriler olmadan sessiz birikim/öncül dizi hakkında çıkarım yok.
- ACT yeni ranking gözlemi olarak kalır; arşiv kimliği ve raw market verisi doğrulanmadan vaka statüsü yok.
- Futures NESUSD funding değeri ranking tablosunda negatif görünüyor; ölçüm zamanı, kontrat kimliği ve OI doğrulanmadığı için yalnızca kaynağın gösterdiği ham ranking alanı olarak not edildi, türev konumlanma çıkarımı yapılmadı.

## 9. Katalizör / sosyal kanıt
Bu turda NES/PROMPT/ACT için timestamp'li birincil katalizör doğrulaması yapılmadı. X, Reddit, Telegram ve Discord canlı akışları alınmadı; sosyal ivme skoru üretilmedi. Piyasa haberlerinde BTC için 14 Aralık'ta satış baskısı ve likidasyonlar konuşuluyor; bunlar ikincil haber anlatılarıdır ve OKX BTC raw ticker düşüşüyle nedensellik kanıtlamaz.

## 10. Early Capture Infrastructure Progress
| Katman | Bugünkü durum | 13 Ara raporuna göre |
|---|---|---|
| Pre-breakout özellik tespiti | Yeni timestamp'li özellik ölçümü yok | Değişmedi |
| Veri toplama / zaman damgası | BTC tekil ticker ts elde edildi; adayların ticker/candle çağrıları başarısız; full manifest yok | Sınırlı, aday serileri bakımından gerileme/erişim boşluğu |
| Tarihsel backtest / OOS | Yapılmadı | Değişmedi |
| False-positive / precision | Ölçülmedi | Değişmedi |
| MFE/MAE / continuation | Yeni Radar entry timestamp yok | Değişmedi |
| MRE-19 | Issue #35 HYPOTHESIS/PROPOSED | Değişmedi |

## 11. Sonraki tek öncelik
OKX public REST'e tekrar erişilebildiğinde **NES-USDT ve PROMPT-USDT için** raw ticker + 1Dutc/4h/1h/15m/5m kapanmış mumlarını aynı UTC retrieval penceresinde al; her ham yanıtı sakla, retrieval timestamp ve SHA-256 üret, sonra ranking locale farkını ve olay öncesi hareket dizisini denetle. Yeni aday evreni genişletme veya eşik üretme yok.

## Kaynaklar
- [OKX Global Spot rankings](https://www.okx.com/markets/rankings/spot) — global ranking snapshot.
- [OKX US Spot rankings](https://www.okx.com/en-us/markets/rankings/spot) — locale karşılaştırması.
- [OKX TR Spot rankings](https://tr.okx.com/en/markets/rankings/spot) — locale karşılaştırması.
- [OKX Europe Futures rankings](https://www.okx.com/en-eu/markets/rankings/futures/gainers-losers) — USD UM ranking, funding/OI alanları.
- [OKX BTC-USDT ticker raw API](https://www.okx.com/api/v5/market/ticker?instId=BTC-USDT) — ts 2026-12-14 10:00:47.523 UTC.
- [OKX API documentation](https://www.okx.com/docs-v5/en/) — ticker schema and volume/time semantics.
- [crypto.news, 14 Dec 2026](https://crypto.news/why-bitcoin-price-down-open-interest-capitulation/) — BTC selling/liquidation context, secondary reporting.
- [Investing.com/Reuters, 14 Dec 2026](https://za.investing.com/news/cryptocurrency-news/bitcoin-stalls-at-47k-as-rates-security-jitters-persist-4626442) — macro/market context, not causal proof.

Research only. No trading signals or automated orders. No paid services. OKX CryptoScalp Pro remains untouched.
