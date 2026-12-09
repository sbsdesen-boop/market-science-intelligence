# Strategic Voting Collection — Momentum Radar kavramsal inceleme

**Tarih:** 2026-12-09  
**Kaynak adı:** *Strategic Voting: Electoral Forecasting, Serious Games, and Agent Based Modeling*  
**Kaynak türü:** Internet Archive koleksiyon kaydı / derleme bibliyografyası  
**Erişim seviyesi:** CATALOG_ONLY (bu oturumda kullanıcı tarafından sağlanan katalog açıklaması ve bibliyografya incelendi; 1.8 GB öğenin içeriği veya makalelerin tam metinleri açılmadı)  
**Kanıt seviyesi:** E0 fikir üretimi; literatür iddiaları tam metin doğrulamasına tabi.

## 1. Kaynak sınırı ve bütünlük

Kullanıcı; koleksiyonun başlık, konu etiketleri, dil, 1.8 GB item size bilgisi ve çok sayıda makale künyesini paylaştı. Paylaşılan bibliyografya metni son satırda “Burden, B” ifadesinde kesiliyor. Bu nedenle görülen liste, koleksiyonun eksiksiz envanteri olarak kabul edilmez. 1.8 GB büyüklük, içeriklerin indirildiğini veya okunduğunu göstermez.

Listede stratejik oy verme, döngüsel çoğunluklar/tercihler, logrolling, sosyal tercih, Bayesian forecasting, seçim tahmini ve agent-based modeling alanları yer alıyor. Künye bilgileri tek başına ilgili makalelerin sonuçlarını doğrulamaz.

## 2. Momentum Radar için kaynakta görülen kavramsal alanlar

1. **Stratejik karar:** Aktörün gözlenen tercihi/eylemi, gerçek tercihiyle aynı olmayabilir; karar diğer aktörlerin beklenen davranışına bağlı değişebilir.
2. **Döngüsel tercih ve çoğunluk:** İkili üstünlük ilişkileri geçişli ve sabit bir sıralama oluşturmayabilir.
3. **Logrolling / karşılıklı taviz:** Farklı karar boyutlarında değiş tokuş ve koalisyon davranışı.
4. **Bayesçi tahmin:** Yeni sinyaller geldikçe inanç ve tahminlerin güncellenmesi.
5. **Ajan tabanlı modelleme:** Heterojen aktörlerin yerel kurallarla etkileşiminden toplu örüntülerin ortaya çıkması.
6. **Bilgi ve sinyal etkisi:** Anketler, koalisyon sinyalleri, bilgi dağılımı ve stratejik davranış arasındaki ilişki.

Bunlar seçim teorisinden kriptoya doğrudan aktarılmış piyasa gerçekleri değildir; yalnızca araştırma fikri kaynaklarıdır.

## 3. Özgün araştırma adayları

### SPEM — Stratejik Piyasa Etkileşimi Modeli
**Durum:** IDEA / tasarım adayı; doğrulanmış model değildir.

Araştırma sorusu: Piyasa katılımcılarının kendi sinyallerine ek olarak diğer katılımcıların olası tepkilerini hesaba katması, varlıklar arası göreli güç, likidite ve hareketin devam/başarısızlık örüntülerini açıklamaya veya öngörmeye katkı sağlıyor mu?

Aday alt mekanizmalar:
- **Stratejik beklenti farkı:** Gözlenen pozisyon/akış ile katılımcıların beklenen davranışı arasındaki ayrışma.
- **Dinamik göreli üstünlük ağı:** Varlık A'nın B'ye göre üstünlüğünün farklı ufuk ve rejimlerde değişmesi; sabit coin sıralaması varsaymamak.
- **Sinyal–eylem ayrışması:** Sosyal dikkat/haber yoğunluğu ile doğrulanabilir işlem/akış davranışının ayrışması.
- **Heterojen ajan etkileşimi:** Farklı sermaye, ufuk, bilgi gecikmesi, risk kısıtı ve tepki fonksiyonlarına sahip sanal ajanlar.
- **Bayesçi durum güncellemesi:** Her yeni gözlemle devam, zayıflama ve başarısızlık olasılıklarının güncellenmesi.

### PTM-YT ile ilişki
CHANGELOG'da IDEA olarak kaydedilmiş Piyasa Tepki Mekaniği ve Yük Taşıma Modeli (PTM-YT) ile SPEM aynı model diye birleştirilmez. PTM-YT aktivite–fiyat tepkisi–tepki verimliliği–kalabalıklaşma–kırılganlık–sönüm katmanlarını; SPEM ise stratejik etkileşim, heterojen aktörler ve göreli üstünlük ilişkilerini araştırma odağı yapar. İleride ortak mimariye bağlanmaları ancak ölçüm ve test sonuçlarıyla gerekçelendirilmelidir.

## 4. İlk hipotez adayları (henüz test edilmedi)

- **SPEM-H01:** Göreli üstünlük ağındaki yapısal değişimler, bazı varlık hareketlerinden önce bilgi taşıyabilir. Yanlışlanma: değişimler sistematik olarak fiyat hareketinden sonra oluşur veya basit göreli güç baz çizgisini geçemez.
- **SPEM-H02:** Farklı zaman ufuklarındaki gözlenebilir davranışların çatışması, hareketin devamı/başarısızlığıyla ilişkilidir. Yanlışlanma: çatışma ölçümü örneklem dışında ayrım sağlamaz.
- **SPEM-H03:** Sosyal dikkat ile gerçek işlem/sermaye akışı arasındaki ayrışma, yanıltıcı hareketleri ayırmaya katkı sağlayabilir. Yanlışlanma: ek açıklama gücü yoktur veya dikkat verisi zaman damgası/kalite bakımından güvenilmezdir.
- **SPEM-H04:** Varlıklar arası göreli üstünlük ilişkileri döngüsel ve rejime bağlı olabilir. Yanlışlanma: yeterli örneklemde ilişkiler kararlı ve döngüsüzdür.
- **SPEM-H05:** Heterojen ajan etkileşimi, basit momentum/göreli güç/rejim baz çizgilerinin açıklayamadığı örüntüleri üretebilir. Yanlışlanma: ajan modeli örneklem dışında daha iyi kalibre edilmiş tahmin veya karar değeri sağlamaz.

Hipotezler önceden tanımlanmalı; zaman damgası, bilgi gecikmesi, look-ahead/leakage, survivorship ve çoklu deneme sorunları denetlenmelidir. Karmaşıklık tek başına üstünlük değildir.

## 5. Ölçüm ve veri sınırları

- Oy sayısı işlem hacmi değildir; katılımcı kimliği ve pozisyonu çoğu spot OHLCV serisinde gözlenmez.
- Fonlama, open interest, likidasyon, spot akış, cüzdan akışı ve sosyal etkileşim farklı yapıları ölçer; tek bir “sermaye ağırlığı” ölçüsünde gelişigüzel birleştirilmemelidir.
- A'dan çıkan sermayenin B'ye gittiği, yalnızca A düşerken B yükseliyor diye söylenemez.
- Ajanlar gerçek piyasa katılımcılarının temsili olduğu iddiasıyla değil, açık varsayımlı simülasyon aktörleri olarak kullanılmalıdır.
- Simülasyon sonuçları tarihsel gerçeklik veya nedensellik kanıtı değildir; gerçek veride kalibrasyon ve bağımsız doğrulama gerekir.

## 6. Araştırma sırası

1. Koleksiyonun tam dosya envanterini ve erişim/lisans koşullarını doğrula.
2. Öncelikli tam metinleri belirle: agent-based modeling, Bayesian forecasting, cyclical majorities/strategic voting ve bilgi sinyalleri.
3. Her makale için tam metin erişim seviyesi, yöntem, veri, sonuç, sınırlılık ve tekrar üretilebilirlik kaydı oluştur.
4. SPEM'in aktör tiplerini ve davranış kurallarını gerçek veriyle gözlenebilen/gözlenemeyen olarak ayır.
5. Basit baz çizgiler ve null modeller kur; ajan simülasyonunu bunlarla karşılaştır.
6. Yalnızca zaman sıralı, maliyet ve veri kısıtlarını içeren örneklem dışı testten geçen mekanizmaları ileri taşı.

## 7. Kayıt durumu

- Bibliyografya/katalog kavramsal taraması: tamamlandı (yalnızca paylaşılan metin).
- Tam metin incelemesi: yapılmadı.
- Koleksiyonun tam envanter doğrulaması: yapılmadı.
- SPEM tasarımı: fikir aşaması.
- Ham piyasa verisi testi: yapılmadı.
- Bağımsız doğrulama: yapılmadı.
- İşlem kuralı, eşik, skor veya otomatik AL/SAT kararı: üretilmedi.

**Proje sınırı:** Bu araştırma Momentum Radar/MSI kapsamındadır. OKX CryptoScalp Pro kodu, parametreleri, logları ve testlerine müdahale edilmez.
