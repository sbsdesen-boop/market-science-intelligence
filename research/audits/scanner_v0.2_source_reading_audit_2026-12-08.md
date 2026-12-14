# Scanner v0.2 — Kaynak Dosyası Doğrudan Okuma Notu
**Tarih:** 2026-12-08  
**İncelenen dosya:** `scripts/research/momentum_radar_kraken_daily_scan_v0_2.py`  
**Dal:** `research/momentum-doctrine-v0-1-2026-12-08`  
**Kaynak blob SHA:** `820bb06d060c2f73c6461c03bfda7a103cb6d085`  
**İnceleme türü:** Kaynak kod statik incelemesi; çalıştırma veya ham veri doğrulaması değildir.

## 1. Kapsam ayrımı — kritik
Bu dosya, Kraken ZIP içindeki `*_1440.csv` üyelerini tarayan **Scanner v0.2**'dir. Önceki WF-MR-002 yerel worker, ayrı bir Python paketi ve ayrı çıktı şemasıdır. Bu dosyanın manifest adı `scan_manifest.json`; WF-MR-002 çıktısındaki `worker_manifest.json` ile aynı artefakt değildir. Dolayısıyla worker çıktısı için istenen `flag_row_counts_nonexclusive` alanı bu scanner kodunda oluşturulmuyor. İki çalışmanın satır sayılarını, aday tanımlarını veya manifestlerini birleştirmeyin.

## 2. Doğrudan koddan doğrulanan davranışlar
- Girdi satırında en az 7 alan aranıyor; ilk 7 alan parse ediliyor. 8+ alan sessizce yok sayılıyor.
- Timestamp Unix saniyesi olarak parse ediliyor; negatif timestamp reddediliyor.
- OHLC fiyatları finite ve pozitif olmalı; hacim ve trade_count negatif olamaz; OHLC ilişkisi kontrol ediliyor.
- Duplicate timestamp sayılıyor ve sonraki tekrar satırı atlanıyor. Çakışan ham satırların kendisi ayrı quarantine dosyasına yazılmıyor.
- Kabul edilen satırlar timestamp bakımından artan sırada tutuluyor; non-monotonic satır sayılıyor ve atlanıyor. Satır bazlı hata nedeni/ham içerik karantinası üretilmiyor.
- EMA12/EMA26 her dosyanın ilk kapanışıyla seed ediliyor; veri boşluğu sonrasında yeniden başlatılmıyor.
- RSI14 basit rolling gain/loss ortalamasıdır; Wilder RSI değildir.
- ATR14, true range'in 14 gözlemli basit ortalamasıdır. True range, önceki mevcut close ile hesaplanır; çok günlük boşluk sonrası ilk bar tek gözlemde çok günlük fark içerebilir.
- RVOL20 önceki 20 gözlemin hacim ortalamasına göre hesaplanır; mevcut bar dışarıda bırakılır.
- Prior20 high önceki 20 gözlemin high değeridir; mevcut bar dışarıda bırakılır.
- Takvim getirileri yalnızca tam `t - N*86400` timestamp mevcutsa hesaplanır; eksik hedef için değer boş bırakılır. Bar getirileri gözlem sayısına dayanır.
- Aday bayrakları beş ayrı koşuldur; birleşik skor veya emir üretimi yoktur.
- Manifest, market type'ı doğrulanmamış olarak işaretler ve tam piyasa kapsamı iddiası kurmaz.

## 3. Denetim bulguları
| ID | Önem | Bulgu | Etki / önerilen kontrol |
|---|---|---|---|
| SCAN-01 | HIGH | EMA, RSI, ATR, RVOL ve prior-high pencereleri veri boşluğu sonrasında segment bazında reset/warm-up yapmıyor. | Gap sonrası özellikler kesintisiz seriymiş gibi yorumlanabilir. Sentetik gap testi ve segment reset politikası belirlenmeli. |
| SCAN-02 | MEDIUM | CLI eşikleri değişebilir; CSV bayrak alan adları ise sabit `ge_1pct`, `ge_1_5`, `ge_5` metinlerini taşıyor. | Kolon adı ile gerçek eşik uyuşmayabilir. Eşikler manifestte olduğu gibi kolon şeması/metadata ile eşleştirilmeli. |
| SCAN-03 | MEDIUM | 7'den fazla alan sessizce kabul edilip fazlalıklar atılıyor. | Kaynak şema drift'i fark edilmeyebilir. 6/7/8 alan sentetik testleri ve açık schema policy gerekli. |
| SCAN-04 | MEDIUM | Duplicate/non-monotonic kayıtlar sayılıyor ama ham satır, satır numarası ve neden bazında quarantine artefaktı yok. | Denetim izi ve kaynak çakışması analizi sınırlı. Ham satır hash'i ve row-level reject ledger önerilir. |
| SCAN-05 | MEDIUM | ATR true range, boşluk sonrası önceki mevcut kapanışla hesaplanıyor. | Çok günlük hareket tek günlük ATR gözlemi gibi görünebilir. Gap sonrası TR politikası açıkça seçilmeli: reset, missing veya elapsed-time normalize. |
| SCAN-06 | MEDIUM | `candidate_events.csv` yalnızca en az bir bayrağı true olan satırları yazar; tüm bayrak kombinasyonları ve kesişim matrisi manifestte raporlanmıyor. | Aday sayısının hangi koşullardan geldiği tam ayrıştırılamaz. Bayrak başına sayım, tüm kombinasyonlar ve pairwise intersections eklenmeli. |

## 4. Önemli düzeltme / doğrulama sınırı
Bu dosyada pozitif OHLC ve OHLC ilişkisi kontrolleri **mevcuttur**. Dolayısıyla “Scanner v0.2 pozitif fiyatları kontrol etmiyor” iddiası bu dosya için doğru değildir. Benzer şekilde duplicate ve non-monotonic kayıtlar en azından sayaçlarda izlenir; eksik olan, satır düzeyinde quarantine/çakışma kayıtlarıdır. Bu ayrım WF-MR-002 worker için ayrıca kaynak kod görülmeden genellenmemelidir.

## 5. Sonraki doğrulama testleri
1. Herhangi bir gap olmadan EMA/RSI/ATR/RVOL/prior-high referans sonuçlarını bağımsız, küçük saf-Python hesapla karşılaştır.
2. Aynı veri dizisine 2 günlük ve 10 günlük boşluk ekle; segment reset politikasından önce/sonra çıktıları kıyasla.
3. 6, 7 ve 8 alanlı satırları; duplicate, ters sıralı, bozuk timestamp ve OHLC ihlalli kayıtları dene.
4. Eşik parametrelerini varsayılandan farklı ver; çıktı kolon isimleri ve manifest eşiklerini karşılaştır.
5. Bayrakların tekil sayımlarını, 5-bit kombinasyon frekanslarını ve ikili kesişimlerini aynı satır evreni üzerinden hesapla.
6. ATR gap davranışını kontrollü sentetik OHLC serisiyle test et.

## 6. Kanıt sınıflandırması
- **CONFIRMED (source inspection):** Bu notta listelenen kod akışı ve formül tanımları, incelenen dosya içeriğinden doğrudan okunmuştur.
- **NOT TESTED:** Scriptin yerel arşiv üzerinde yeniden çalıştırılması, bağımsız sayısal recomputation, gap davranışının gerçek veri etkisi ve bayrakların ampirik dağılımı.
- **DATA GAP:** Bu ortamda kullanıcının yerel Kraken ZIP arşivine ve WF-MR-002 `worker_manifest.json` dosyasına doğrudan erişim yoktur.

**Karar:** Scanner kodunu bu not temelinde hemen değiştirmeyin. Önce referans test vektörleri ve bağımsız hesaplama hazırlanmalı; ardından minimal düzeltme ve regresyon testleri ayrı değişiklik olarak sunulmalıdır.
