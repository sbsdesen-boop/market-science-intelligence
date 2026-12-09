# Momentum Radar — Günlük OKX gözlem raporu
**Tarih:** 2026-12-09  
**Gözlem/retrieval kesiti:** yaklaşık 09:36 UTC (web ranking sonuçları “today”; farklı sayfaların yenileme zamanları eşit değil)  
**Kapsam:** OKX Spot ranking + USDT-margined Futures ranking; kısmi snapshot. Tam evren taraması yapılmadı.

## 1. Veri erişimi ve sınırlar
OKX Spot ranking:
- [US Spot ranking](https://www.okx.com/en-us/markets/rankings/spot): BTC/USDT yaklaşık $47,610, +0.63%; gainers KAT +32.89% ($1.19M turnover), ZETA +32.55% ($26.96M), ENA +18.71% ($13.28M), ACE +17.13%, NMR +16.00%, WIN +12.93%.
- [US Spot gainers](https://www.okx.com/en-us/markets/rankings/spot/gainers-losers): KAT +37.72% ($10.44M), ZETA +21.04% ($163.48M), ENA +18.14%, SLX +11.57%, ACE +10.28%, WIN +9.57%.
- [UK Spot ranking](https://www.okx.com/en-gb/markets/rankings/spot): ZETA +32.55%, ACE +17.13%, NMR +16.00%, WIN +17.11%, farklı turnover birimi GBP.

**Kalite notu:** KAT ve ZETA için aynı gün OKX sayfaları arasında hem yüzde hem turnover farkı var. Bunları tek bir kesin 24h değerine indirgemiyorum; locale, yenileme zamanı ve snapshot farkı çözülmedi. xSOXS kripto varlık olmayan hisse/ETF bağlantılı ürün olduğundan aday havuzuna alınmadı.

OKX Futures:
- [USDT-margined Futures ranking](https://www.okx.com/en-ar/markets/rankings/futures): EDEN +91.79%, TRUST +55.00%, RLS +39.66%, KAT +27.50%, ENA +18.86%, OPG +18.23%.
- [Futures gainers (Spanish locale)](https://www.okx.com/es-la/markets/rankings/futures/gainers-losers): EDEN +111.02%, TRUST +60.04%, RLS +29.38%, ENA +23.77%, RIVER +21.02%, INIT +19.62%.
- [Futures gainers (Europe)](https://www.okx.com/en-eu/markets/rankings/futures/gainers-losers): RLSUSD UM +39.43%, ENAUSD UM +19.05%, SLXUSD UM +15.82%.

Futures sayfaları farklı bölgesel snapshot'lar; quote/turnover ve kontrat alt türü tam eşlenmedi. Bu nedenle SWAP ve delivery FUTURES ayrı ayrı enstrüman kimliğiyle doğrulanmış değil; yalnızca Futures ranking havuzu olarak raporlanıyor. Spot ile kesinlikle birleştirilmedi.

**Ham veri eksikleri:** OKX resmi REST instruments/tickers/candles/order-book JSON payload'ları, tam aktif enstrüman listesi ve 5m/15m/1h/4h/1d OHLCV bu turda alınamadı. İlk Radar tespit timestamp'i ve o andaki fiyat yok. EMA/RSI/MACD/ATR/RVOL/spread/OI/funding/CVD ölçülmedi.

## 2. Piyasa rejimi
OKX Spot BTC snapshot'ları yaklaşık $47.5–47.6k; 24h değişim farklı sayfalarda -0.09% ile +0.63% arasında. Dış kaynak Coinlib 9 Dec için toplam piyasa değerini ~$1.72T, BTC dominance %55.5, hacmi ~$61.9B verirken FKRadar ~$1.75T, dominance %54.48 ve 24h toplam piyasa değişimini -%2.45 raporluyor. Sağlayıcılar arası fark nedeniyle rejim **karışık/zayıf risk iştahı bağlamı** olarak not edildi; bu OKX'e özgü ölçüm değil. [Coinlib](https://coinlib.io/global-crypto-charts) · [FKRadar](https://fkradar.com/en/crypto/market/)

## 3. Spot adayları
| Sınıf | Varlık | Snapshot bulgusu | İlk Radar zamanı/fiyatı | Durum |
|---|---|---|---|---|
| Rolling24h güçlü | KAT/USDT | +32.89%–+37.72%; turnover $1.19M–$10.44M | Yok | Ranking-only; sayfa farkı |
| Rolling24h güçlü | ZETA/USDT | +21.04%–+32.55%; turnover $26.00M–$163.48M | Yok | Ranking-only; ciddi sayfa farkı |
| Gelişen | ENA/USDT | +18.14%–+18.71% | Yok | Ranking-only |
| Gelişen | ACE/USDT | +10.28%–+17.13% | Yok | Önceki ACE kaydıyla timeline birleştir; yeni vaka açma |
| İzleme | NMR, WIN, SLX | yaklaşık +9.57%–+17.11% | Yok | Ranking-only |

## 4. Türev adayları — ayrı havuz
| Sınıf | Kontrat snapshot'ı | 24h değişim | Turnover | Veri notu |
|---|---|---:|---:|---|
| Güçlü hareket | EDENUSDT | +91.79%–+111.02% | $252M–$353M | Bölgesel sayfa farkı |
| Güçlü hareket | TRUSTUSDT | +55.00%–+60.04% | $18.95M–$25.05M | Bölgesel fark |
| Güçlü hareket | RLSUSDT | +29.38%–+39.66% | $1.64M–$10.51M | Bölgesel fark |
| Güçlü hareket | KATUSDT | +27.50%–+30.63% | $6.78M–$16.77M | Bölgesel fark |
| Gelişen / eşik üstü snapshot | ENAUSDT | +18.86%–+23.77% | $106M–$132M | Sayfaya göre +20 üstü/altı |
| Gelişen | RIVERUSDT, INITUSDT | +19.62%–+21.02% | değişken | Bölgesel snapshot |

Bunlar UTC günlük kapanış vakası değildir; rolling-24h ranking yüzdeleridir. Funding bazı sayfalarda görünür, fakat OI alanı boş/eksik; türev pozisyonlanma analizi yapılmadı. SWAP vs delivery FUTURES enstrüman sınıfı kesinleştirilmedi.

## 5. Olay sınıfları
- **Erken momentum:** doğrulanmış aday yok; sıkışma/öncül davranış verisi yok.
- **Gelişen momentum:** Spot ENA/ACE; Futures ENA/RIVER/INIT.
- **Rolling24h güçlü hareket:** Spot KAT/ZETA; Futures EDEN/TRUST/RLS/KAT.
- **UTC daily close-to-close ≥20%:** doğrulanmış yeni vaka yok.
- **Intraday ≥20%:** ham OHLC yüksek/düşük ve zaman serisi yok; doğrulanmadı.
- **Başarısız spike:** yeni timeline doğrulaması yok.

## 6. Büyük yükselişten önce aday bulundu mu?
**Hayır / doğrulanamıyor.** Ranking snapshot'ı, Radar'ın hareket öncesinde kaydettiği zaman damgalı aday ve fiyat kanıtı değildir. Büyük hareket yaşayan varlıkların snapshot'ta görülmesi erken yakalama sayılmaz.

## 7. Vaka devamlılığı
- NES: önceki rolling24h aday; bugünkü Spot loser snapshot'ında yaklaşık -20.64% (başka sayfada -23.79%) görünüyor. Bu, olası giveback/ters hareket incelemesini hak ediyor ancak olay yolu/ilk aday zamanı ve ham mumlar yok; başarısız spike statüsüne yükseltilmedi.
- ACE: eski adayla tek kayıt altında tutulmalı; sayfa değişkenliği sürüyor.
- INIT: Futures ranking yaklaşık +15.35%–+19.62%; Spot INIT kaydıyla karıştırılmamalı.
- SPACE, YB, MMT, SSV, SENT, WIN, BLUR, BIGTIME, MOVE ve diğer geçmiş kayıtlar: yeni zaman damgalı ham veri yok; önceki statüler korunuyor, yeni etiket verilmedi.

## 8. Doğrulanmış / hipotez / veri boşluğu
**Gözlenen:** OKX ranking sayfalarında yukarıdaki rolling-24h snapshot yüzdeleri ve turnover değerleri gösteriliyor; sayfalar arasında maddi fark var.

**Hipotez:** KAT/ZETA ve Futures EDEN/TRUST/RLS hareketlerinin öncesinde hacim/fiyat sıkışması veya akış değişimi bulunmuş olabilir. Mevcut snapshot bunu test etmez.

**Eksik:** Radar timestamp'i, pre-event 24h/6h/1h/15m/5m, post-event 24h/48h/72h/7d, RVOL, EMA/RSI/MACD/ATR, order book, spread, market-relative strength, BTC beta, MFE/MAE, ücret/kayma, kontrol örnekleri.

## 9. Haber ve sosyal katalizörler
Bu turda varlık bazlı birincil duyuru zaman çizelgesi kurulmadı. X/Reddit/Telegram/Discord örneklemi yok; sosyal ivme puanı üretilmedi. Fiyat hareketine nedensellik atfedilmiyor.

## 10. Başarısız spike ve kâr koruma
NES'in sert negatif ranking snapshot'ı yalnızca mevcut fiyat durumudur; önceden kaydedilmiş tepe, MFE/MAE ve exit timestamp olmadan giveback oranı hesaplanamaz. MMT/BIGTIME/MOVE/BLUR takip etiketleri değişmedi. Dinamik çıkış ve re-entry hipotezleri için bu tur yeni test yok.

## 11. Early Capture Infrastructure Progress
| Katman | Önceki durum | Bugün |
|---|---|---|
| Pre-breakout özellik tespiti | Tanımlı, doğrulanmış değil | Değişmedi |
| UTC timestamp / ham veri kapsamı | Bounded Binance/Kraken kayıtları; OKX raw eksik | OKX ranking snapshot eklendi; timestamp problemi çözülmedi |
| Tarihsel replay / OOS | Başlamadı | Değişmedi |
| False-positive / precision | Ölçülmedi | Değişmedi |
| MFE/MAE/continuation | Yapılandırılmış giriş/çıkış metrikleri yok | Değişmedi |

Phase 1 pilotu ve continuous lifecycle protokolü araştırma tanımıdır; tahmin başarısı veya işlem kuralı değildir. MR-19 Market Response Efficiency & Asymmetry HYPOTHESIS/PROPOSED statüsünde; ölçülmedi.

## 12. Sonraki tek öncelik
İzinli mevcut Binance Spot 10-sembol kohortundan 1d/4h/1h/15m/5m movement panelini oluşturmak; veri kökeni, UTC, hacim semantiği ve missingness kontrolleriyle ilk dar replay örneğini hazırlamak. Yeni bir OKX ranking snapshot'ını pre-breakout etiketi olarak kullanma.

**Güvenlik:** Araştırma amaçlıdır; trade signal değildir. Emir yok. OKX CryptoScalp Pro kodu, parametreleri, logları ve testleri değiştirilmedi.
