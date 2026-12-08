# Scanner v0.2 — Ön Statik Formül Denetimi

**Tarih:** 2026-12-08  
**İncelenen kaynak:** `scripts/research/momentum_radar_kraken_daily_scan_v0_2.py`  
**Durum:** Ön statik inceleme; sentetik testler ve ham veri karşılaştırması tamamlanmadı. Bu nedenle nihai PASS değildir.

## Doğrulanan kod davranışları

- Günlük takvim getirileri `t - N*86400` zaman damgası tam eşleşmesiyle hesaplanır; hedef mum yoksa boş bırakılır.
- Bar getirileri gözlem sayısına göre hesaplanır; takvim günü getirisi değildir.
- RVOL20 paydasında mevcut mum dışarıda bırakılır; önceki 20 gözlemin ortalama hacmi kullanılır.
- Önceki 20 gözlem tepe değeri mevcut mum dışarıda bırakılarak hesaplanır.
- RSI, Wilder RSI değil; basit 14 gözlem ortalama kazanç/kayıp yaklaşımıdır.
- ATR, 14 gözlem true-range basit ortalamasıdır.
- EMA ilk kapanış fiyatıyla başlatılır; ilk değerler ısınma etkisi taşır.
- Kaynak arşiv doğrudan ZIP içinden okunur; kod arşivden dosya çıkarmayı veya kaynak dosyayı değiştirmeyi hedeflemez.

## Bulgular ve riskler

### F-01 — Göstergeler veri boşluklarının üzerinden devam ediyor
**Önem: Yüksek.**

Kod, 1440m satırları arasında bir günden büyük boşluğu raporluyor; ancak EMA, RSI, ATR, RVOL ve önceki 20 gözlem tepe hesaplarını bu boşlukta sıfırlamıyor. Böylece örneğin 20 gözlem hacim ortalaması 20 ardışık takvim gününü temsil etmeyebilir. ATR true-range de uzun boşluktan sonraki ilk mumda önceki gözlenen kapanışa göre büyük fark taşıyabilir.

**Gerekli düzeltme/karar:** Kesintisiz UTC günlük segmentlerini tanımla. Takvim-günlük göstergeler her segment başında yeniden ısınmalı. Alternatif olarak gözlem-sayısı göstergeleri açıkça “20 gözlem” olarak adlandırılmalı ve boşluk sonrası kullanımı ayrı etiketlenmeli. İki yaklaşım aynı sütunda karıştırılmamalı.

### F-02 — RVOL bayrak adı eşik parametresine sabitlenmiş
**Önem: Orta.**

Eşik CLI ile değiştirilebilir; sütun adı ise her koşulda `flag_rvol20_ge_1_5`. Varsayılan 1.5 çalıştırmasında isim doğrudur; farklı eşikte yanlış metadata üretir.

**Gerekli düzeltme:** Eşik değerini manifestte ve sütun adında dinamik/ayrı metadata alanında açıkça kaydet.

### F-03 — Girdi satır şeması tam eşitlik yerine alt sınırla kontrol ediliyor
**Önem: Orta.**

`parse_row` en az 7 alanı kabul ediyor; 7'den fazla alan varsa fazlalıkları sessizce yok sayıyor. Beklenen şema tam 7 alan ise beklenmeyen sütunlar sessizce kabul edilmemeli; kaynak varyantı ayrıca kaydedilmeli.

### F-04 — Sıralama varsayımı
**Önem: Orta.**

Kod satırları sıralamıyor; dosya içindeki artan timestamp sırasını varsayıyor ve geriye giden satırları atlıyor. Mevcut manifestte non-monotonic satır sayısı sıfır; yine de test sözleşmesi sırasız sentetik dosya içermeli. Sıralama yapılacaksa ham satır sırası ve düzeltme kaydı korunmalı.

### F-05 — Gözlem sayısı getirileri takvim getirisi gibi yorumlanmamalı
**Önem: Yüksek.**

`return_1bar/3bar/7bar` alanları boşluklar olduğunda sırasıyla bir/üç/yedi mumluk getiridir; 1/3/7 günlük getiri değildir. Alan adları bu ayrımı koruyor; raporlarda da aynı ayrım korunmalı.

### F-06 — Aday bayrakları olay veya sinyal değildir
**Önem: Yüksek.**

Bir satır birden çok bayrak nedeniyle aday dosyasına girebilir. ATR yüzdesi volatilite ölçüsüdür; tek başına yönlü momentum değildir. Satır sayısı olay/vaka sayısı olarak sunulamaz.

## Henüz test edilmemiş

- Sentetik OHLCV üzerinde tüm formüllerin bağımsız yeniden hesaplanması.
- Segment sınırlarında indikatörlerin doğru sıfırlanması/ısınması.
- Sırasız, yinelenen ve bozuk satırlarda beklenen davranış.
- Ham Kraken mumlarından seçilmiş örneklerin bağımsız yeniden hesaplanması.
- CSV çıktılarının tam içerik ve formül mutabakatı.

## Ön karar

**NOT TESTED — event-level interpretation blocked.** Öncelik, segment farkındalıklı özellik hesaplaması ve sentetik testlerdir. Bu belge nihai doğrulama raporu değildir.
