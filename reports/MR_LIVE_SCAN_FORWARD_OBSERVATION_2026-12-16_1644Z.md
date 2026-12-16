# Momentum Radar — Canlı Tarama / İlk İleriye Dönük Gözlem
**Kayıt zamanı:** 2026-12-16 16:44 UTC (Binance server clock: 2026-12-16T16:43:28.712Z; son tekil ticker kapanış zamanları yaklaşık 16:44 UTC)  
**Durum:** SINIRLI KAPSAMLI MANUEL GÖZLEM — TAM PİYASA TARAMASI DEĞİL  
**Kapsam:** Yalnızca bu GitHub deposundaki MSI/Momentum Radar metodolojisi kullanıldı. Geçmiş veri, backtest, replay veya OKX botu kullanılmadı.

## 1. GitHub ana metodolojiye bağlı çalışma ilkeleri
README ve `research/methodology/MEASUREMENT_SPEC_AND_FALSE_SIGNAL_CONTROL_PROTOCOL_2026-12-15.md` esas alındı:
- Ham gözlem, doğrulanmış ölçüm, betimleyici düzenlilik, öngörü ilişkisi ve operasyonel fayda ayrı kanıt seviyeleridir.
- Bir özellik ölçülebilir diye öngörücü sayılmaz; bir gözlem nedensellik veya işlem sinyali değildir.
- Evren, zaman, kaynak, payda, kullanılabilirlik zamanı, yanlış pozitifler ve veri eksikleri açıkça kaydedilir.
- Ajanlar üretim ortamında çalışan otonom sistem olarak varsayılmaz.

## 2. Canlı veri erişimi ve kapsam
**Binance Spot exchangeInfo:** 2026-12-16 16:43:28.712 UTC sunucu zamanı. SPOT izniyle TRADING durumundaki USDT kotasyonlu parite sayısı: **542**.

Tüm 542 sembolün 24 saatlik ticker verisini 100'lük gruplarla alma denemesi, bağlayıcı/API tarafında `Duplicate values for parameter 'symbols'` hatasıyla başarısız oldu. Bu nedenle 542 paritenin tamamı için fiyat değişimi ölçülemedi. Tekil sembol sorguları çalıştı. Ayrıca Binance hot-coin/Top Player Moves listeleri keşif amaçlı kullanıldı; bu listeler tam piyasa evreni değildir.

**Massive:** Tam piyasa kripto snapshot endpoint'i denendi; hesap planı `NOT_ENTITLED` döndürdü. Massive verisi kullanılmadı. Plan kapsamı dışında kalan veri başka bir kaynaktan alınmış gibi sunulmadı.

**Hak/izin notu:** Depodaki önceki kaynak matrisi Binance Spot API erişimini HOLD, Massive erişimini NO-GO olarak işaretliyordu. Kullanıcının bu oturumdaki açık canlı-veri talebi manuel, salt-okunur sorgu için kullanıcı onayıdır; sağlayıcı sözleşmesi/lisans koşullarını kendiliğinden değiştirmez. Bu tarama bir veri-hakkı onayı veya kalıcı/bulk veri edinme izni olarak yorumlanmamalıdır. Sonraki geniş ölçekli ve sürekli tarama öncesinde bu kapı ayrıca kapatılmalıdır.

## 3. Piyasa bağlamı — Binance Spot, USDT
| Sembol | Son fiyat | Rolling 24h değişim | Quote hacmi (USDT) | İşlem sayısı |
|---|---:|---:|---:|---:|
| BTCUSDT | 42,717.29 | -4.994% | 1,464,253,697 | 5,738,567 |
| ETHUSDT | 1,313.40 | -5.061% | 496,693,117 | 2,415,717 |
| SOLUSDT | 53.65 | -3.194% | 166,538,886 | 454,581 |

Bu üç büyük varlıkta eşzamanlı negatif 24h hareket, altcoin yükselişlerini genel piyasa desteğiyle açıklamayı güçleştirir. Bu yalnızca sınırlı piyasa bağlamıdır; piyasa geneli rejim testi değildir.

## 4. İlk aday havuzu — keşif ve ileriye dönük gözlem
Binance hot-coin listesi ve ardından tekil USDT ticker sorguları ile seçilen semboller. 24h değişimler rolling penceredir; UTC günlük kapanıştan kapanışa olay etiketi değildir.

| Sembol | Rolling 24h | Quote hacmi (USDT) | Son 10 mumdan ölçülen pencere | İlk değerlendirme |
|---|---:|---:|---|---|
| FFUSDT | +24.951% | 7,417,903 | 15m örnek penceresi +10.98%; 1h +18.26%; 4h +22.37% | **Yüksek ivme, yüksek uzama/geri verme riski.** Hot-coin ayrıntısında büyük/aktif katılımcıların 15m–24h akışında satış baskısı raporlandı. Yeni erken sinyal değil; hareket zaten başlamış. |
| GENIUSUSDT | +6.692% | 1,234,078 | 15m +0.52%; 1h +6.83%; 4h +8.84% | **İzleme adayı.** Hot-coin ayrıntısında üst düzey trader alım oranı 1h/4h/24h pencerelerinde yüksek. 15m ivme daha sakin; devam teyidi yok. |
| FLOKIUSDT | +8.181% | 1,709,571 | 15m +1.71%; 1h +5.41%; 4h +9.53% | **İzleme adayı, akış çelişkili.** Hot-coin görünümünde holder ve trader yönleri birbiriyle uyumlu değil; tek başına yükseliş tahmini için yeterli değil. |
| MUBUSDT | +2.282% | 5,815,323 | 15m -0.06%; 1h +2.91%; 4h +4.15% | **Zayıf izleme adayı.** Kısa pencere ivmesi duruluyor; hot-list trader alım oranı çok küçük örneklem/akış hacmiyle yorumlanmalı. |
| AUSDT | +1.916% | 365,482 | 15m +0.95%; 1h -0.75%; 4h +1.14% | **Düşük öncelik.** Zaman pencereleri aynı yönde değil. |

### Adayların araştırma sınıfı
- **Öncelikli ileri gözlem:** GENIUSUSDT, FLOKIUSDT.
- **Hareket başladı / kovalamama ve geri verme riski:** FFUSDT.
- **Zayıf/ikincil:** MUBUSDT, AUSDT.
- Bunlar olasılık yüzdesi veya alım önerisi değildir. Sadece sonraki gözlemde sonuçları ölçülecek aday etiketleridir.

## 5. Zaman penceresi ve ölçüm sınırlamaları
Binance Spot kline sorguları 15m, 1h ve 4h için son 10 mumla yapıldı. Buradaki pencere getirileri, dönen ilk mum kapanışı ile son mum kapanışı arasındadır; tam olarak kayan 2.5 saat/10 saat/40 saat getirisi değildir. Son mum kapanışları yaklaşık 16:30 UTC (15m) ve 16:00 UTC (1h/4h). Mum verileri tek venue/tek quote currency'dir.

Rolling 24h ticker ile son 10 mum getirileri farklı zaman pencereleridir. Hacimler de yalnızca Binance Spot USDT quote hacimleridir. Emir defteri/L2, gerçek zamanlı trade imzalı akışı, funding/open interest ve haber doğrulaması bu ilk kayıtta yoktur. RSI/EMA/MACD/RVOL hesaplanmadı; kısa ve eksik pencereden bunları varmış gibi göstermiyoruz.

## 6. İlk 6 saatlik ileriye dönük değerlendirme protokolü
**Karar anı:** 2026-12-16 yaklaşık 16:44 UTC.  
**Değerlendirme hedefi:** 2026-12-16 yaklaşık 22:44 UTC'de, aynı sembollerin Binance Spot USDT fiyat/volume/trade verilerini yeniden sorgulamak.

Her aday için:
1. Başlangıç fiyatı ve 6h sonu fiyatı üzerinden değişim hesaplanacak.
2. +0.5%, +1%, +2% gibi küçük pozitif hareketler ayrı raporlanacak; tek eşik tüm adaylara uygulanmayacak.
3. Negatif/başarısız adaylar silinmeyecek; false-positive olarak tutulacak.
4. BTC/ETH/SOL bağlamı aynı pencerede karşılaştırılacak.
5. Aday sayısı, yükselen aday sayısı ve oranı açık payda ile yazılacak. Küçük örneklemden başarı oranı genellenmeyecek.
6. Başlangıçtaki aday havuzu ve bu rapor sonradan değiştirilmeden korunacak.

Bu ilk kayıt için henüz 6h sonuç yoktur. Sonraki karşılaştırma yapılmadan “kaç tanesi tuttu” denemez.

## 7. Altı saatte bir otomasyon sınırı
Mevcut ChatGPT Automations zamanlama sözleşmesi saatlik/6 saatlik tekrarı desteklemiyor; yalnızca günlük, haftalık ve aylık tekrar seçenekleri sunuyor. Bu nedenle burada 6 saatte bir otomatik taramanın kurulduğu iddia edilmiyor. Manuel oturumda tarama yapılabilir; gerçek 6h sürekli çalışma için ayrı, kalıcı ve denetlenebilir bir scheduler/collector runtime gerekir. Bu runtime şu anda bu depoda üretimde çalışan bir ajan sistemi olarak belgelenmiş değildir.

## 8. Sonuç ve sonraki adım
**Doğrulanmış:** Binance Spot evreninde 542 aktif USDT paritesi bulundu; seçilmiş sembollerde tekil ticker ve mum sorguları çalıştı; Massive snapshot erişimi plan yetkisi nedeniyle başarısız oldu; toplu Binance ticker sorgusu parametre hatası verdi.

**Hipotez:** GENIUSUSDT ve FLOKIUSDT kısa vadeli ileri gözlem için diğer keşif adaylarından daha uygun görünüyor; FFUSDT'de ivme güçlü olsa da hareketin önemli kısmı zaten gerçekleşmiş ve katılımcı akışı satış yönünde raporlanmış.

**Henüz doğrulanmamış:** Adayların 6h ileri getirileri, öngörü başarısı, bütün Binance USDT evrenindeki aday kaçırma oranı, borsalar arası doğrulama, haber/sosyal katalizör ve tekrarlanabilir sinyal değeri.

**Bir sonraki zorunlu iş:** aynı karar anı adaylarını ve piyasa referanslarını yaklaşık 22:44 UTC'de tekrar ölçmek; ayrıca 542 paritenin toplu ticker sorgusu için bağlayıcı hatasını çözmeden Binance Spot USDT evreni tarandı iddiasında bulunmamak.
