# Momentum Radar — Günlük OKX Araştırma Raporu
**Gözlem:** 2026-12-12 10:11 UTC (OKX ranking sayfalarının iç snapshot zamanı açıklanmıyor; crawl: bugün)
**Kapsam:** Kısmi public ranking gözlemi. Spot ve USD-margined Futures ranking ayrı. Tam aktif enstrüman evreni taranmadı. SWAP için bağımsız ranking/ham enstrüman listesi yok.

## 1. Veri erişimi ve kalite
- OKX Spot global ve US locale gainers/rankings sayfaları okundu.
- OKX Europe Futures gainers/rankings sayfası okundu; sayfa enstrümanları `USD UM` olarak etiketliyor. Bu görünüm SWAP veya delivery FUTURES olarak yeniden adlandırılmadı; exact `instId`/contract metadata alınmadı.
- OKX public REST ticker/instruments/candle JSON bu çalıştırmada alınamadı. Dolayısıyla raw OHLCV, UTC günlük kapanışlar, 5m/15m/1h/4h, order book, spread/depth ve işlem akışı ölçülmedi.
- Ranking sayfalarının ortak kesin snapshot timestamp'i yok; farklı locale değerleri ve fiyat/turnover alanları farklılaşabiliyor. 24h yüzdeleri rolling snapshot olarak ele alındı.
- İlk Radar tespit timestamp'i/fiyatı bu çalıştırmada da üretilmedi; ranking gözlemi Radar alarmı değildir.

## 2. Piyasa rejimi
OKX US spot ranking BTC/USDT yaklaşık 47,483.50 ve +1.40%; global Spot sayfası yaklaşık 47,616.40 ve +2.56% gösterdi. BTC/ETH/SOL majors aynı sayfalarda düşük-tek-haneli pozitif rolling hareket gösteriyor. Bağımsız günlük piyasa özetlerinden biri BTC için -1.32%, bir diğeri +1.77% bildirdi; zaman/venue/aggregation eşitlenmediğinden tek rejim rakamı seçilmedi. Sonuç: **karışık/belirsiz rejim; BTC yönü ve piyasa genişliği kesinleştirilmedi.** BTC dominansı, korelasyon/beta bu çalışmada hesaplanmadı.

## 3. OKX Spot — ayrı aday havuzu
| Varlık | Fiyat | Rolling 24h | Turnover | Sınıf / kalite |
|---|---:|---:|---:|---|
| BARD/USDT | 0.089–0.092 | +55.53%–+60.63% | $1.88M (ranking) / $37.89M (gainers sayfası) | Güçlü rolling snapshot; turnover ve sayfa farkı büyük |
| PONS/USDT | ~0.13 | +22.67%–+24.98% | ~$10.49M–$10.59M | Güçlü rolling snapshot; mevcut PONS kaydıyla birleştir, yeni vaka açma |
| JOE/USDT | 0.020–0.023 | +18.35%–+29.36% | $62.57K–$141.48K | Sayfa/snapshot uyuşmazlığı; eşik sınıfı belirsiz |
| PROS/USDT | ~0.72–0.73 | +13.52%–+17.15% | ~$14.05M | Gelişen snapshot |
| SPK/USDT | ~0.012 | +12.94%–+13.33% | ~$0.57M–$0.61M | Gelişen snapshot |
| ALLO/USDT | ~0.13–0.14 | +10.60%–+17.50% | ~$1.30M–$1.35M | Gelişen; mevcut ALLO gözlemleriyle timeline devamı |
| WIN/USDT | ~0.000060–0.000061 | +9.14%–+9.83% | $0.33M (bir sayfa) / $56.51M (gainers sayfası) | Mevcut WIN watch; turnover tutarsız |

Aşağı yönlü spot gözlemleri: KITE yaklaşık -36.6% ila -38.2%; BABY -14.7% ila -23.2%; NES -13.4% ila -16.5%; BLUR -8.6% ila -11.3%; SPACE -8.0%. Bunlar 24h ranking snapshots; fiyat yolu olmadan failed-spike statüsü verilmez.

## 4. OKX türev ranking — Spot'tan ayrı
| Sayfa enstrüman etiketi | Fiyat | Rolling 24h | Turnover | Veri notu |
|---|---:|---:|---:|---|
| PONSUSD UM | ~0.122–0.123 EUR karşılığı | +22.91%–+24.40% | €543K–€623K | USD UM etiketi; exact contract metadata yok |
| CAPUSD UM | ~0.117–0.118 EUR karşılığı | +21.68%–+23.61% | ~€2.52M–€2.53M | USD UM; subtype/instId teyitsiz |
| MUUUSD UM | ~12.95–12.99 EUR karşılığı | +17.59%–+20.63% | ~€41K | Eşik çevresi; sayfa farkı |
| PROSUSD UM | ~0.65–0.70 EUR karşılığı | +15.49%–+19.89% | ~€282K–€307K | Gelişen |
| SOXLUSD UM | ~31.74–31.76 EUR karşılığı | +17.54%–+17.55% | ~€5.97M–€5.98M | Gelişen |
| CASHCATUSD UM | ~0.0518 EUR | +12.01% | ~€21K | Watch |
| KITEUSD UM | ~0.0676 EUR | -35.80% | ~€55.9K | Downside snapshot |

**SWAP:** Ayrı ve doğrulanmış SWAP evreni elde edilemedi. Yukarıdaki Futures sayfası satırları SWAP olarak etiketlenmedi.

## 5. Sınıflandırma
- **Erken momentum / precondition:** Bugün doğrulanmış örnek yok; sıkışma, RVOL, range ve öncül timestamp dizisi alınmadı.
- **Gelişen momentum:** Spot PROS, SPK, ALLO; türev MUU, PROS, SOXL.
- **Rolling24h güçlü:** Spot BARD, PONS; JOE bazı sayfalarda +20 üstünde. Türev PONS, CAP; MUU bazı sayfalarda +20 üstünde.
- **UTC günlük close-to-close ≥20%:** Yeni doğrulanmış vaka yok; daily raw candles/UTC closes yok.
- **Intraday ≥20%:** OHLC high/low ve intraday candle yolu yok; doğrulanmadı.
- **Başarısız spike:** Yeni tam olay yolu yok. KITE/NES/BABY/BLUR/SPACE yalnızca downside watch.

## 6. Bugün Radar büyük yükselişten ÖNCE aday belirledi mi?
**Hayır / doğrulanamıyor.** Radar'ın kendi ilk tespit zamanı ve eşzamanlı fiyat kaydı yok. BARD ve PONS'un bugünkü gainers sayfasında görünmesi, önceden tespit kanıtı değildir.

## 7. Mevcut vaka devamlılığı
- **PONS:** Mevcut kayda 12 Aralık Spot +22.67–24.98% ve USD UM Futures +22.91–24.40% rolling snapshot eklenmeli; Spot ve türev ayrı satırlardır. İlk Radar tespit kanıtı yok.
- **WIN:** Watch devam ediyor; +9.14–9.83% snapshot ve turnover alanlarında büyük sayfa farkı.
- **NES / BLUR:** Önceki downside izlemesi devam; bugün de negatif rolling snapshot, ancak olayın tepeye göre geri veriş yolu doğrulanmadı.
- **ALLO:** Önceki güçlü hareketlerden sonra +10.60–17.50% bandı; yalnızca ranking snapshot.
- Diğer eski vakalar için bu çalıştırmada yeni ham veri bulunmadı; statüleri değiştirilmedi.

## 8. Gözlenen bulgular / hipotezler / eksikler
**Doğrudan gözlenen:** OKX Spot ranking sayfalarında BARD ve PONS güçlü rolling-24h; Futures sayfasında PONS ve CAP güçlü rolling-24h. Locale/sayfa farkları ve turnover uyuşmazlığı var.
**Hipotez:** BARD/JOE/PONS için hareket öncesi sıkışma→aktivite artışı→zayıflayan geri çekilme zinciri incelenmeye değer; mevcut snapshot bu dizinin hiçbir basamağını doğrulamıyor.
**Eksik:** 24h/6h/1h/15m/5m ön pencereleri, RVOL ve hacim semantiği, EMA/RSI/MACD/ATR, spread/derinlik, CVD/delta, OI/funding/liquidations, BTC beta, MFE/MAE, +24h/+48h/+72h/+7d takip.

## 9. Haber ve sosyal kanıt
BARD/JOE/PONS/CAP için bu çalıştırmada zaman hizalı birincil katalizör doğrulanmadı. X/Reddit/Telegram/Discord akışları alınmadı; sosyal ivme puanı üretilmedi. Haber-fiyat eşleşmesinden nedensellik çıkarılmadı.

## 10. Başarısız spike ve kâr koruma
MMT/BIGTIME/MOVE/BLUR dahil önceki başarısızlık kontrol seti korunuyor. Yeni MFE/MAE/giveback veya komisyon-kayma sonrası çıkış karşılaştırması yapılamadı; entry timestamp/price ve ham mum serileri yok. Dinamik koruma hipotezleri test edilmedi.

## 11. Yeni araştırma katmanı — MR-19
GitHub Issue #35'teki **Market Response Efficiency & Asymmetry (MRE)** HYPOTHESIS/PROPOSED olarak kaydedildi: benzer uyarılara tepki büyüklüğü, katılım amplifikasyonu, fiyat ilerleme verimliliği, kalıcılık, reversal ve pozitif-negatif tepki asimetrisi. Bugünkü adaylara skor veya filtre olarak uygulanmadı; veri üzerinde hesaplanmadı. Payda sıfır/tanımsızsa ölçüm undefined kalmalı. Olay zamanı ile veri kullanılabilirlik zamanı ayrı tutulmalı; olumlu/olumsuz/etkisiz vakalar ve eşleştirilmiş kontroller birlikte kullanılmalı.

## 12. Early Capture Infrastructure Progress
| Alan | Bugünkü durum | Önceki doğrulanmış kayda göre |
|---|---|---|
| Pre-breakout özellikleri | Hipotez/retrospektif | İlerleme yok |
| Radar timestamp + fiyat | Yok | İlerleme yok |
| OKX universe / raw OHLCV | Kısmi ranking; raw API yok | İlerleme yok |
| Backtest / OOS | Başlamadı | İlerleme yok |
| False-positive / precision | Ölçülmedi | İlerleme yok |
| MFE/MAE/continuation | Yapılandırılmış takip yok | İlerleme yok |
| Binance 10-sembol çoklu TF paneli | 4h/1h/5m eksik; bu turda tamamlanmadı | İlerleme yok |
| WF-MR-002 bağımsız doğrulama | Issue #34'te açık; bağımsız gerçek-veri kontrolü bekliyor | İlerleme yok |

## 13. Öncelik ve sonraki tek adım
**Tek öncelik:** OKX Spot PONS ve BARD için resmi REST enstrüman/ticker ve kapanmış 5m/15m/1h/4h mumlarını ham JSON olarak, instId + timestamp + tüm volume alanlarıyla yakala; ilk Radar timestamp'i mevcut değilse bunu açıkça missing tut. PONS mevcut vaka kaydıyla birleştir; BARD snapshot-only kalmalı.

Research only. No trading signal, no automated order. No paid service. OKX CryptoScalp Pro remains untouched.
