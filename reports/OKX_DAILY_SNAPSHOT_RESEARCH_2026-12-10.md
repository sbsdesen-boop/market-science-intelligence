# Momentum Radar — Günlük OKX Gözlem ve Hareket Araştırması
**Tarih:** 2026-12-10  
**Gözlem zamanı:** 2026-12-10 10:20:41 UTC  
**Kapsam:** OKX Spot ve USDT-margined Futures ranking snapshot'ları; ayrıca önceden tanımlı 10 sembollük Binance Spot kohortunda 1d ve 15m kapanmış mum paneli. Tam aktif market evreni taraması yapılmadı.

## 1. Veri erişimi ve kapsam

### OKX
- Spot: global, US ve İspanyolca bölgesel ranking sayfaları incelendi.
- Futures: USDT-margined Futures ranking sayfası incelendi.
- Resmî `/api/v5/market/tickers?instType=SPOT` ve `/api/v5/public/instruments?instType=SPOT` URL'leri açıldı; web okuyucu JSON gövdesini kullanılabilir şekilde sunmadı. Ham ticker/instrument/candle payload'ı bu turda alınamadı.
- SWAP için bağımsız enstrüman listesi/ticker snapshot'ı elde edilmedi. Futures ranking sayfasındaki satırları SWAP veya delivery FUTURES enstrüman kimliği olarak kesin sınıflandıramıyoruz.
- Ranking sayfaları “today” olarak taranmış olsa da her sayfanın gerçek snapshot zamanı görünmüyor. Farklı locale ve sayfalarda fiyat, yüzde ve turnover değerleri maddi biçimde değişiyor.

### Binance Spot — sınırlı kohort paneli
Önceden tanımlı kohort: BTC, ETH, ADA, SOL, XRP, DOGE, SHIB, AAVE, PEPE, PARTI; quote=USDT; timezone=UTC.
- Son 35 adet 1d ve 48 adet 15m mum istendi; açık mumlar dışarıda bırakıldı.
- Kullanılabilir son 1d kapanışı: 2026-12-09 UTC.
- Kullanılabilir son 15m mum: 10:00 UTC açılışlı mum (10:15 UTC'de tamamlandı).
- Bu turda yalnızca 1d ve 15m aralıkları tamamlandı. 4h, 1h ve 5m serileri alınamadı; dolayısıyla tam çoklu-zaman-dilimi paneli henüz yok.
- 15m RVOL20 burada son kapanmış mumun USDT quote hacminin önceki 20 kapanmış mumun medyanına oranıdır. Saat-içi mevsimsellik düzeltilmiş RVOL değildir.

## 2. Piyasa rejimi

OKX global Spot ranking snapshot'ında BTC/USDT yaklaşık $48,623.60 (+2.08%), ETH +3.88%, SOL +2.01%, XRP +3.07%, DOGE +0.68% görünüyordu. US locale sayfasında BTC yaklaşık $50,939.70 (+9.71%) ve ETH +7.06% görünmesi, sayfalar arası zaman/yenileme farkının önemli olduğunu gösteriyor. Bu değerleri tek bir kesin BTC rejimi ölçümüne indirmiyorum.

Dış piyasa bağlamı da uyumsuz: Toscale 10 Aralık raporu BTC dominansını %56.6, toplam piyasa değerini $1.69T ve Fear & Greed'i 57 verirken; Datawallet BTC dominansını %53.44 ve toplam piyasa değerini $1.90T bildiriyor; StreetAlpha dominansı %56.1 ve piyasa değerini $1.78T veriyor. Kaynakların ölçüm zamanı/metodolojisi eşitlenmedi. Sonuç: **rejim belirsiz/karışık; dominans ve risk iştahı için tek değer seçilmedi.** Varlık beta/korelasyon hesabı yapılmadı.

## 3. OKX Spot aday havuzu

| Varlık | Rolling-24h ranking snapshot'ı | Turnover snapshot'ı | Sınıf / veri notu | İlk Radar zamanı ve fiyatı |
|---|---:|---:|---|---|
| STRN/USDT | Global +159.90%; İspanyolca +124.90% | $58.47M / $39.23M | Güçlü hareket; sayfanın “New listings” bölümünde de listeleniyor, listeleme zamanı görünmüyor | Kaydedilmedi |
| ALLO/USDT | Global +32.92%; US +53.44%; İspanyolca +30.91% | $8.73M / $3.21M / $8.13M | Güçlü hareket; ciddi locale/snapshot farkı | Kaydedilmedi |
| PONS/USDT | Global +20.55%; İspanyolca +24.97% | $9.28M / $9.00M | Güçlü rolling24h snapshot; mevcut PONS kaydıyla birleştir, yeni vaka açma | Kaydedilmedi |
| KAT/USDT | US +20.79%; İspanyolca +15.43% | $2.18M / $2.27M | Eşik çevresi; sayfalar arası uyuşmazlık, mevcut KAT gözlemiyle ilişkilendir | Kaydedilmedi |
| OL/USDT | Global +15.99%; US +14.39%; İspanyolca +23.17% | $545.82K / $74.06K / $474.74K | Gelişen / eşik uyuşmazlığı; mevcut OL kaydını güncelle | Kaydedilmedi |
| WET/USDT | US +16.28% | $1.37M | Gelişen snapshot | Kaydedilmedi |
| AERO/USDT | US +13.90% | $707.90K | İzleme snapshot'ı | Kaydedilmedi |

Aşağı yönlü snapshot'lar: ZETA global −67.29% / US −73.75%; NES global −21.65% / US −14.27%; VELO global −10.32% / US −6.60%. Bunlar yalnızca ranking değişimleridir; olay yolu ve önceki tepe mumları olmadan “başarısız spike” etiketi verilmez.

**Aday özellikleri:** OKX ranking sayfaları ilk Radar tespit zamanı/fiyatı sağlamıyor. Sıkışma, 5m/15m/1h/4h getiri dizisi, RVOL, EMA, RSI, MACD, ATR, spread, derinlik ve orderflow ölçülmedi. Bu satırlar yalnızca rolling-24h ranking gözlemidir.

## 4. OKX Futures ranking havuzu — Spot'tan ayrı

| Kontrat etiketi | Rolling-24h snapshot | Turnover | Veri notu |
|---|---:|---:|---|
| ALLOUSDT | +68.63% | $53.94M | USDT-margined Futures ranking; instrument ID/subtype teyitsiz |
| MSTUUSDT | +21.55% | $4.63M | USDT-margined Futures ranking; underlying/kontrat kimliği ayrıca doğrulanmalı |
| RLSUSDT | +20.48% | $13.17M | USDT-margined Futures ranking; instrument ID/subtype teyitsiz |
| CAPUSDT | +19.87% | $10.30M | Gelişen / +20 altı snapshot |
| EDENUSDT | +19.84% | $333.41M | Gelişen / +20 altı snapshot |
| MUUUSDT | +18.99% | $8.23M | Gelişen snapshot |
| OLUSDT | +18.86% | $919.60K | Gelişen snapshot |

Futures sayfasında ZETA −56.45% ve STRN −45.35% de listeleniyor. STRN'nin Spot'ta güçlü artış, Futures ranking'inde sert düşüş göstermesi farklı piyasa/kontrat ve snapshot verilerinin birleştirilemeyeceğini özellikle gösteriyor. SWAP için bağımsız ve doğrulanmış bir tablo yok; Futures ranking'i SWAP diye yeniden etiketlemedim.

## 5. Binance Spot 10 sembol hareket paneli — OKX'ten ayrı

Aşağıdaki günlük getiri, 9 Aralık UTC kapanışının 8 Aralık UTC kapanışına göre değişimidir. 15m sütunu 10:00–10:14:59 UTC mumunun önceki 15m kapanışına göre getirisi ve önceki 20 kapanmış mum medyanına göre quote-volume oranıdır.

| Sembol | 1d close-close % (9 Dec) | Son 15m % | 15m RVOL20 |
|---|---:|---:|---:|
| BTCUSDT | +6.56 | +0.037 | 0.93x |
| ETHUSDT | +5.67 | +0.034 | 1.06x |
| ADAUSDT | +2.35 | +0.233 | 1.01x |
| SOLUSDT | +4.46 | −0.067 | 1.41x |
| XRPUSDT | +3.31 | −0.063 | 0.65x |
| DOGEUSDT | +1.67 | −0.062 | 1.43x |
| SHIBUSDT | +0.61 | −0.304 | 3.77x |
| AAVEUSDT | +4.46 | +0.327 | 0.74x |
| PEPEUSDT | −0.81 | +0.559 | 1.26x |
| PARTIUSDT | −1.65 | −0.355 | 0.83x |

**Yorum sınırı:** SHIB'de son 15m mumda 3.77x RVOL20 ile negatif mum getirisi birlikte görüldü. Bu tek mum, satış baskısı/absorpsiyon ayrımını yapmaz ve birikim kanıtı değildir. 4h/1h/5m, daha uzun 15m tarihçesi, order book ve taker-flow olmadan bu panelden erken yakalama adayı çıkarmıyorum. Bu 10 sembollük Binance kohortu OKX aday evreniyle birleştirilmedi.

## 6. Günlük sınıflandırma

- **Erken momentum:** Doğrulanmış aday yok; öncül sıkışma ve zaman damgalı aktivasyon dizisi ölçülmedi.
- **Gelişen momentum:** Spot OL/WET ve Futures CAP/EDEN/MUU/OL; yalnızca ranking snapshot.
- **Rolling24h güçlü hareket:** Spot STRN, ALLO, PONS; KAT yalnızca bazı bölgesel sayfalarda +20 üstü. Futures ALLO, MSTU, RLS.
- **UTC günlük close-to-close ≥+20% doğrulama adayı:** Bu turda ham günlük mumlarla OKX olay doğrulaması yapılmadı; yeni doğrulanmış vaka yok.
- **Intraday ≥+20%:** Ham OKX OHLC high/low ve zaman serisi yok; doğrulanmadı.
- **Başarısız spike:** Yeni tam fiyat-yolu doğrulaması yok. NES ve ZETA downside watch; STRN Spot/Futures farkı ayrı enstrüman kayıtları olarak kalmalı.

## 7. Büyük yükselişten önce aday bulundu mu?

**Hayır / doğrulanamıyor.** Hiçbir OKX ranking satırında Radar'ın ilk tespit UTC zamanı ve o andaki fiyatı yok. Büyük artışın mevcut ranking sayfasında görünmesi, Radar'ın kırılım öncesi tespit yaptığı anlamına gelmez.

## 8. Vaka devamlılığı

- **PONS:** Mevcut kayıtla ilişkilendir; bugünkü Spot ranking +20.55%–+24.97% snapshot'ını timeline'a ekle. Radar ilk tespiti hâlâ yok.
- **KAT:** 9 Aralık'taki adayın devamı; bugün +20.79% (US) ile +15.43% (İspanyolca) arasında sayfa farkı var.
- **OL:** Mevcut kayıt; +14.39%–+23.17% sayfa aralığı. Yeni vaka değil.
- **NES:** Önceki güçlü rolling24h adayının ardından bugünkü sayfalarda −14.27% ila −21.65% downside snapshot. Fiyat yolu/önceki tepe ve zaman damgası olmadığı için FAILED_MOVE olarak yükseltilmedi.
- **STRN / ALLO:** Yeni günlük snapshot gözlemleri; henüz master case değil. STRN için yeni listeleme zamanı ve kontrat kimliği doğrulanmalı.
- **SPACE, GNS, YB, MMT, SSV, SENT, WIN, BLUR, BIGTIME, MOVE:** Bu turda yeni ham fiyat yolu yok; mevcut statüler değiştirilmedi.

## 9. Doğrulanmış bulgular / hipotezler / veri boşlukları

**Kaynakta doğrudan gözlenen:** OKX bölgesel ranking sayfalarında yukarıdaki yüzdeler/turnover değerleri; Binance Spot kohortunda 1d ve 15m kapanmış mumlar ve hesaplanan getiriler/RVOL20.

**Hipotez:** SHIB son 15m mumundaki hacim artışı, fiyat ilerlemesi olmadan aktivite artışı örneği olabilir; tek mumla yönü veya absorpsiyonu belirlenemez. STRN/ALLO yüksek ranking hareketlerinin öncesinde sıkışma olup olmadığı bilinmiyor.

**Eksik:** OKX tam enstrüman evreni; SWAP listesi; futures instrument IDs; OKX raw OHLCV; OKX 5m/15m/1h/4h; Binance kohortu 4h/1h/5m; EMA/RSI/MACD/ATR; order book/spread/CVD/OI/funding/liquidations; Radar alert timestamp; haber/sosyal zaman çizgisi; olay sonrası 24h/48h/72h/7d; MFE/MAE ve maliyetli replay.

## 10. Haber, sosyal, başarısız spike ve kâr koruma

Bu turda STRN/ALLO/PONS için UTC zaman damgalı birincil katalizör doğrulaması yapılmadı. X, Reddit, Telegram ve Discord akışları toplanmadı; sosyal ivme puanı üretilmedi. Haber eşleşmesi veya ranking hareketinden nedensellik çıkarılmadı.

MFE/MAE, post-peak giveback ve dinamik kâr koruma için Radar zamanlı başlangıç noktası ve ardışık OHLCV yolu yok; yeni sonuç yok. Sabit kâr alma veya takip eden çıkış kuralı önerilmiyor.

## 11. İçerik/doktrin öğrenimleri

Ana dalda erişilebilir `research/doctrine/DOCTRINE_NOTEBOOK_v0.1.md` D-CAND-08–13 aday ilkelerini içeriyor: ACF dönüşümlerinin ayrımı, STL bileşenleri, rejim/dağılım kayması, Hurst/entropi/ARCH proxy'leri, residual diagnostics ve ufuk bazlı tahmin belirsizliği/kalibrasyon. Bunlar henüz kripto örnekleminde test edilmiş bulgular değil. Residual tanıları ve kalibrasyon, günlük aday sıralama filtresi değil; ileride değerlendirme/validasyon katmanına aday olarak tutulmalı. Bu turda Library'de yeni, işlenmemiş video/transkript bulunmadı.

## 12. Early Capture Infrastructure Progress (9 Aralık raporuna göre)

| Alan | Önceki durum | Bu tur |
|---|---|---|
| Pre-breakout özellik tespiti | Radar timestamp'iyle doğrulanmamış | Değişmedi |
| Timestamp'li veri | OKX ranking snapshot; Radar timestamp yok | Binance kohortunda 10 sembol için 1d + 15m mum zamanları elde edildi; OKX Radar timestamp hâlâ yok |
| Tarihsel backtest / OOS | Başlamadı | Değişmedi |
| False-positive / precision | Ölçülmedi | Değişmedi |
| MFE/MAE / continuation | Yapısal kohort yok | Değişmedi |
| Çoklu zaman dilimi paneli | Beklemede | 1d + 15m ilk dilimi tamamlandı; 4h/1h/5m eksik |

Bu, veri toplama kapsamındaki kısmi ilerlemedir; pre-breakout başarı kanıtı değildir.

## 13. Sonraki tek öncelik

Aynı 10 sembollük Binance Spot kohortu için 4h, 1h ve 5m kapanmış mumları tamamla; ardından 1d/4h/1h/15m/5m hareket panelini kronolojik olarak kur ve pozitif örneklerle birlikte sıradan/başarısız kontrol aralıklarını tut. Eşik, birleşik skor veya işlem sinyali üretme.

## Kaynaklar
- OKX global Spot ranking: https://www.okx.com/markets/rankings/spot
- OKX US Spot ranking: https://www.okx.com/en-us/markets/rankings/spot
- OKX İspanyolca Spot ranking: https://www.okx.com/es-ar/markets/rankings/spot
- OKX USDT-margined Futures ranking: https://www.okx.com/en-ar/markets/rankings/futures
- OKX public tickers endpoint: https://www.okx.com/api/v5/market/tickers?instType=SPOT
- OKX public instruments endpoint: https://www.okx.com/api/v5/public/instruments?instType=SPOT
- BTC dominance context: https://toscale.io/weekly-crypto-market ; https://www.datawallet.com/bitcoin-dominance ; https://streetalpha.app/charts/bitcoin-dominance
- Research protocol: https://github.com/sbsdesen-boop/market-science-intelligence/blob/main/research/CONTINUOUS_MOVEMENT_DETECTION_AND_LIFECYCLE_PROTOCOL_2026-12-07.md
- Early movement pilot: https://github.com/sbsdesen-boop/market-science-intelligence/blob/main/research/PHASE1_EARLY_MOVEMENT_AND_WEAKENING_PILOT_2026-12-07.md

**Araştırma amaçlıdır. Alım-satım sinyali değildir. Otomatik emir yoktur. OKX CryptoScalp Pro'ya dokunulmadı.**
