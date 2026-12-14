# Momentum Radar — Özgün Araştırma Doktrini v0.1

**Tarih:** 2026-12-08  
**Durum:** İlk uygulama doktrini; eşikler ve tahmin iddiaları henüz kalibre edilmemiştir.  
**Bağlı ana belge:** Master Research Roadmap v2.1  
**Kapsam:** Mevcut Kraken 1440m OHLCV evreni üzerinde ücretsiz/yerel momentum keşif çalışması.  
**Sınır:** Araştırma amaçlıdır; al-sat talimatı, otomatik emir veya OKX entegrasyonu üretmez.

## 1. Doktrinin amacı

Momentum Radar'ın amacı hazır strateji kopyalamak değil; piyasa hareketlerinin oluşum, güçlenme, zayıflama, başarısız olma ve yeniden güçlenme süreçlerini ham veriden gözlemlemek, ölçmek ve yanlışlanabilir hipotezlerle sınamaktır.

+%20 UTC günlük kapanıştan kapanışa hareket, tarihsel arşivle süreklilik için bir olay etiketi olarak korunur. Keşif için zorunlu alt sınır değildir. +%1, +%5, +%9 veya başka bir hareket büyüklüğü tek başına evrensel sinyal ya da emir eşiği sayılmaz.

## 2. Bilimsel çalışma ilkeleri

1. **Veri önce gelir:** Ham OHLCV değiştirilmez; her türev sonuç kaynak dosyası, sembol, venue, interval ve UTC zamanlarıyla izlenebilir.
2. **Gözlem hipotez değildir:** Bir göstergenin hareket öncesinde görülmesi, tahmin gücünü kanıtlamaz.
3. **Hipotez yanlışlanabilir olmalıdır:** Her hipotez ölçülebilir değişken, zaman ufku, karşılaştırma grubu ve reddetme koşulu içerir.
4. **Kazananlar ve kaybedenler birlikte incelenir:** Başarısız kırılımlar, zayıf devam, sert geri dönüş ve kontrol örnekleri aynı yöntemle etiketlenir.
5. **Eşikler veriden kalibre edilir:** Başlangıçta sabit RSI, RVOL, EMA veya yüzde eşiği doktrin hükmü yapılmaz.
6. **Gelecek bilgi sızdırılmaz:** Bir karar anında yalnızca o ana kadar erişilebilir veri kullanılır; özellik zamanı ile kullanılabilirlik zamanı kaydedilir.
7. **Kapsam dürüstlüğü:** Tarama yalnızca gerçekten mevcut ve denetlenmiş sembol/tarih aralığını kapsar; tam piyasa iddiası kurulmaz.
8. **Piyasa bağlamı korunur:** BTC rejimi, piyasa genişliği, likidite ve volatilite kontrol edilmeden tekil coin hareketi izole yorumlanmaz.
9. **Kaynaklar karıştırılmaz:** Venue, spot/derivative market türü, quote currency, kontrat ve hacim semantiği ayrı tutulur.
10. **Nedensellik iddiası sınırlıdır:** Haber veya sosyal veriyle zaman çakışması neden-sonuç kanıtı değildir.

## 3. Araştırma nesnesi: hareketin yaşam döngüsü

Her aday hareket Reaction Chain v2 ile incelenir:

- **A — PRECONDITION:** Önceki trend, sıkışma, volatilite, likidite, BTC/piyasa rejimi ve temel çizgi.
- **B — ACTIVATION:** Fiyat impulsu, hacim/aktivite anomalisi, aralık dışına çıkış veya akış değişimi.
- **C — REACTION:** Hareketin hızlanması, volatilite genişlemesi, kırılımın kabulü ya da reddi.
- **D — CONTINUATION / PROPAGATION:** Takip hareketi, geri çekilme derinliği, toparlanma kalitesi ve kalıcılık.
- **E — TERMINAL STATE:** Devam, konsolidasyon, ivme kaybı, başarısız hareket, aşağı dönüş, geri çekilme sonrası toparlanma veya bilinmiyor.

Yön ve yaşam döngüsü etiketleri birbirinden ayrı saklanır. Adayın sonraki aşamaya geçmesi geriye dönük olarak ilk aktivasyon anını değiştirmez.

## 4. İlk tarama katmanları

İlk sürümde bileşik skor veya tek sinyal yoktur. Tarama, adayları ayrı gözlem aileleriyle üretir:

### 4.1 Fiyat yapısı
- Çoklu ufuk getirileri ve hız değişimi
- Önceki tepe/dip ve yerel aralık kırılımı
- Mum gövdesi ve fitil oranları
- Kapanışın mum aralığındaki konumu
- Geri çekilme derinliği ve toparlanma süresi

### 4.2 Hacim ve katılım
- Hacmin kendi geçmiş dağılımına göre göreli seviyesi (RVOL aday metriği)
- Hacim artışı ile fiyat ilerlemesinin birlikte/ayrı davranışı
- Sıfır veya çok düşük hacim, hacim birimi ve quote/base ayrımı
- Mümkün değilse emir defteri, taker flow veya gerçek likidite varmış gibi çıkarım yapılmaz.

### 4.3 Volatilite ve sıkışma-genişleme
- Gerçekleşen volatilite ve aralık genişliği
- Sıkışma sonrası genişleme adayları
- Volatilite artışının fiyat yönü ve kapanış kalitesiyle ilişkisi

### 4.4 Trend ve momentum göstergeleri
- EMA eğimi/konumu, RSI, MACD gibi göstergeler yalnızca açıklayıcı özelliklerdir.
- Parametreler sürümlenir; başlangıç ayarları kanıtlanmış optimum kabul edilmez.
- Aynı bilgiyi tekrar eden korelasyonlu göstergeler bağımsız kanıt gibi sayılmaz.

### 4.5 Bağlam
- BTC'nin aynı zaman penceresindeki getirisi/volatilitesi
- Varsa aynı quote evrenindeki piyasa genişliği
- Sembolün kendi geçmiş volatilite ve hacim rejimi
- Veri bulunmayan bağlam alanları açıkça eksik bırakılır.

## 5. İlk yerel tarama sürümünün çıktısı

İlk tarama bir **aday keşif listesi** üretir; sinyal, tahmin veya işlem listesi değildir. Her aday kaydında en az:

- venue=Kraken, market_type, pair/symbol, quote/base
- interval=1440m; kaynak dosya adı ve arşiv kimliği
- event_time_utc, feature_available_utc
- tarama sürümü ve parametre sürümü
- çoklu ufuk fiyat değişimleri
- hacim ve volatilite özellikleri
- fiyat yapısı ve trend özellikleri
- veri kalite bayrakları ve eksik dönem notu
- aday nedeni (hangi bağımsız tarama kuralı tetiklendi)
- sonraki inceleme durumu

İlk tur yalnızca günlük dosyalarla başlar. 1m/5m/15m veriler, günlük adaylar belirlendikten sonra seçilmiş vakalarda daha ayrıntılı otopsi için kullanılır. Böylece ilk tarama daha hızlı ve denetlenebilir kalır.

## 6. Başarı ölçümü ve karşılaştırma

Adaylar için önceden tanımlı sonuç pencereleri kullanılır: +24h, +48h, +72h, +7d. Uygun intraday veri bulunduğunda daha kısa ufuklar ayrıca incelenir.

- **MFE:** aday başlangıcından sonra lehte maksimum hareket.
- **MAE:** aynı ufukta aleyhte maksimum hareket.
- Tepe sonrası geri çekilme, toparlanma süresi ve terminal durum.
- Aday olmayan zamanlardan eşleştirilmiş kontrol örnekleri.
- Başarılı, başarısız ve nötr örneklerin aynı ölçüm kurallarıyla karşılaştırılması.

Tahmin gücü ancak ayrılmış zaman dönemlerinde, look-ahead olmadan, yeterli örnek ve bağımsız doğrulama ile değerlendirilebilir. Eğitim/keşif döneminde seçilen eşikler aynı dönem üzerinde başarı kanıtı sayılmaz.

## 7. İlk deney protokolü

1. R2 PASS edilmiş Kraken 1440m dosyalarını girdi olarak kullan; yalnızca mevcut dosya ve satırları tara.
2. Ham arşivi değiştirme; okuma ve türev çıktı üretimi yap.
3. Sembol bazında veri kalitesi ve kullanılabilir tarih aralığını kaydet. Eksik tarih nedenlerini topluca çözmeye çalışma.
4. Tarama kurallarını sürümle ve eşiklerin keşif amaçlı olduğunu işaretle.
5. Adayları üret; aynı koşullarda rastgele/benzer rejim kontrol tarihleri seç.
6. Sonraki 24h/48h/72h/7d sonuçlarını hesapla; yalnızca ileri tarihte mevcut veriyi kullan.
7. Başarısız ve nötr örnekleri de vaka arşivine al.
8. Sonuçları bağımsız doğrulama görevine gönder; aynı oturumun kendi kendini incelemesi bağımsız doğrulama sayılmaz.

## 8. Yerel araştırma işçileri ve sorumluluk

Operating Pack v0.2'de tanımlı roller korunur. İlk yerel uygulamada bunlar ayrıcalıklı otonom ajanlar değil, açık girdi/çıktı sözleşmeli görev işçileri olarak uygulanır:

- Orchestrator: görev sırası, sürüm ve kapsam
- Data Provenance: kaynak kimliği, hash, dosya kökeni
- Market Data: günlük OHLCV okuma ve kalite kontrolleri
- Technical/Lifecycle: özellikler ve aday etiketleri
- Case Autopsy: ileri sonuçlar, MFE/MAE ve başarısız vakalar
- Independent Validation: ayrı yöntem/uygulama incelemesi
- Research Advisor: kanıt seviyeli rapor

Yerel worker'lar ilk aşamada Python betikleri ve JSON görev kayıtlarıyla çalışır. Gerçek bağımsız model ajanları, scheduler veya sürekli çalışan servis kurulduğu iddia edilmez. Her worker çıktısı tekrar üretilebilir olmalıdır.

## 9. Kanıt sınıfları

- **CONFIRMED:** Kaynak ve hesaplama tekrar üretilebilir, tanımlı kontrolü geçmiş bulgu.
- **SUPPORTED:** Birden fazla tutarlı gözlem var; ancak kapsam veya doğrulama sınırlı.
- **HYPOTHESIS:** Test edilmek üzere açıkça yazılmış açıklama.
- **WEAK EVIDENCE:** Az örnek, zayıf ölçüm veya karışık sonuç.
- **REJECTED:** Tanımlı testte hipotez desteklenmedi.
- **NOT TESTED / INSUFFICIENT DATA:** Gerekli veri veya bağımsız kontrol yok.

CONFIRMED, geleceği tahmin ettiği veya kârlı olduğu anlamına gelmez.

## 10. Yasaklar ve kapsam dışı

- İlk aşamada birleşik Momentum Radar puanı yok.
- BUY/SELL/SHORT, otomatik emir, kâr al veya yeniden giriş talimatı yok.
- Kraken günlük OHLCV'den spread, order book, taker flow veya likidasyon çıkarımı yapılmaz.
- Eksik mumlar sentetik olarak doldurulmaz.
- Seçilmiş örneklerden tam piyasa kapsamı iddia edilmez.
- OKX CryptoScalp Pro kodu, parametreleri, eşikleri, logları ve testleri değiştirilmez; entegrasyon yapılmaz.
- Ücretli API çağrısı veya ücretli workflow, kullanıcının açık bütçe ve izin onayı olmadan çalıştırılmaz.

## 11. İlk uygulanacak teknik iş

**MR-01 → MR-02 → MR-03 → MR-04 → MR-05 → MR-06** sırasıyla ilerle:

- Önce mevcut 1,758 günlük dosya için veri kalite/uygunluk manifesti.
- Ardından çoklu ufuk günlük fiyat, hacim ve volatilite özellikleri.
- Sonra ayrı aday aileleri: erken aktivasyon, devam, ivme kaybı, başarısız hareket ve geri çekilme sonrası toparlanma.
- Son olarak ileri sonuç pencereleri ve kontrol örnekleri.

Bu ilk tur bir keşif tabanı oluşturur; sinyal eşiği, tahmin başarısı veya kârlılık iddiası oluşturmaz.

**Doktrin ilkesi:** ÖNCE GÖZLEM • SONRA HİPOTEZ • ARDINDAN TEST • BAŞARISIZLIĞI SAKLAMA.
