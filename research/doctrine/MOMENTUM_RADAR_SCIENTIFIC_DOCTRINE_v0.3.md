# Momentum Radar — Bilimsel Doktrin Çalışma Çerçevesi v0.1
**Tarih:** 2026-12-08  
**Durum:** Yaşayan taslak / çalışma protokolü  
**Bağlantılı çalışma:** Kitap Arşivi 1 ilk okuma raporu; MR-19 Market Response Efficiency & Asymmetry  
**Amaç:** Kullanıcının göndereceği kitapları, makaleleri ve diğer kaynakları matematik, fizik, kimya, psikoloji, ekonomi, haber ve sosyal medya etkisi dahil disiplinler arası bir araştırma doktrinine dönüştürmek.

## 1. Doktrinin amacı
Momentum Radar, yalnızca fiyat artışı tarayan bir sistem değil; piyasa davranışındaki rejim değişimlerini, aktivite-fiyat ilişkilerini, erken hareketleri, devamı, zayıflamayı, başarısızlığı ve yeniden güçlenme ihtimallerini araştıran kanıta dayalı bir sistem olarak geliştirilir.

Ana sorular:
- Piyasada hangi koşullar değişmeye başladı?
- Normal davranıştan hangi ölçülebilir sapmalar oluşuyor?
- Hareket öncesi hangi değişkenlerin ilişkisi değişiyor?
- Hangi koşullarda hareket devam ediyor, sönüyor veya tersine dönüyor?
- Aynı uyarana verilen piyasa tepkisi farklı rejimlerde neden farklılaşıyor?

## 2. Kaynak inceleme protokolü
Her kitap/makale/rapor için:
1. Kaynak kimliği: başlık, yazar, yayın yılı, baskı, URL/DOI, dosya adı ve checksum (varsa).
2. Erişim seviyesi: FULL_TEXT_READ, PARTIAL_TEXT_READ, CATALOG_ONLY, IMAGE_ONLY, UNREADABLE.
3. İncelenen sayfa/bölüm ve inceleme tarihi.
4. Kaynağın kendi iddiaları, terimleri ve argüman zinciri; yorumla karıştırılmadan.
5. Önemli alıntılar kısa tutulur; sayfa/bölüm referansı korunur.
6. Kaynakta bulunmayan bilgi genel kültürle sessizce tamamlanmaz.
7. Çelişen kaynak görüşleri yan yana tutulur; erken uzlaştırma yapılmaz.
8. Her kaynak için “ne öğrendik / neyi henüz bilmiyoruz / neyi sınayabiliriz?” bölümleri hazırlanır.

Bir arşivdeki her dosyanın tamamen okunduğu iddia edilmeden önce metnin gerçekten erişilebilir olduğu doğrulanır. OCR veya otomatik özet, doğrudan okuma olarak etiketlenmez.

## 3. Disiplinler arası aktarım ilkesi
Disiplinler arası fikirler yalnızca benzetme olarak kullanılmaz. Her fikir aşağıdaki dönüşüm zincirinden geçer:

**Kaynak kavramı → piyasa analojisi → ölçülebilir proxy → test edilebilir hipotez → falsifikasyon → bağımsız doğrulama.**

### 3.1 Matematik ve istatistik
- Olasılık dağılımları, koşullu olasılık, Bayes güncellemesi.
- Zaman serileri, rejim değişimi, değişim noktası ve kuyruk davranışı.
- Bilgi teorisi: entropi, karşılıklı bilgi, transfer entropy (nedensellik iddiası olmadan).
- Korelasyon, bağımlılık, gecikmeli ilişkiler; çoklu test ve örneklem dışı doğrulama.
- Robust istatistik, belirsizlik aralıkları ve küçük örneklem uyarıları.

### 3.2 Fizik ve karmaşık sistemler
- Faz geçişi, kritik yavaşlama, histerezis ve metastabilite araştırma hipotezleri.
- Ağ yayılımı, kümelenme, geri besleme döngüleri ve sistemik şok.
- Enerji/korunum benzetmeleri piyasa muhasebesiyle karıştırılmaz; fiziksel yasa finansal piyasaya doğrudan taşınmaz.
- Her kavramın piyasa karşılığı ve ölçüm geçerliliği ayrıca kanıtlanır.

### 3.3 Kimya ve reaksiyon kinetiği
- Başlangıç koşulları, reaksiyon hızı, katalizör ve eşik davranışı kavramları araştırma analojisi olarak incelenebilir.
- Haber/olay katalizör sayılacaksa olay zamanı, bilinirlik zamanı ve fiyatın önceden tepki verip vermediği kaydedilir.
- Kinetik analoji, gerçek kimyasal mekanizma veya kesin nedensellik iddiası değildir.
- Tepki hızı, gecikme, doygunluk ve geri dönüş ölçülebilir piyasa değişkenlerine çevrilmelidir.

### 3.4 Psikoloji ve davranışsal bilim
- Dikkat, beklenti, sürü davranışı, kayıptan kaçınma, aşırı güven, anlatı yayılımı.
- Sosyal medya gönderi sayısı tek başına inanç, pozisyon veya sermaye ağırlığı değildir.
- Duygu ölçümleri bot, spam, tekrar, koordinasyon, dil ve platform yanlılığına karşı denetlenir.
- İnsan davranışı açıklaması, fiyat verisinden tek başına çıkarılmaz.

### 3.5 Ekonomi ve piyasa mikro yapısı
- Likidite, fiyat keşfi, emir akışı, spread, market impact, funding, open interest.
- Hacim semantiği ve quote/base currency farklılıkları korunur.
- Makro rejim ve BTC/market beta etkileri kontrol edilir.
- Haber sonrası tepki ile haberin nedensel etkisi ayrılır.

### 3.6 Haber ve sosyal medya
- Haber olayları için ilk yayın zamanı, güncelleme zamanı, kaynak güvenilirliği ve olayın doğrulama durumu tutulur.
- Sosyal medya için platform, örnekleme yöntemi, dil, bot/tekrar filtreleri, erişim zamanı ve API kapsamı tutulur.
- Haber/sosyal aktivite ile fiyat hareketinin eşzamanlılığı nedensellik kanıtı değildir.
- Haber öncesi fiyatlama, sızıntı, ortak piyasa şoku ve seçilim yanlılığı alternatif açıklamalar olarak test edilir.

## 4. Bilimsel kanıt sınıfları
Her bulgu aşağıdaki durumlardan biriyle etiketlenir:
- IDEA: kaynak veya gözlemden doğan fikir.
- HYPOTHESIS: ölçülebilir, falsifiye edilebilir önerme.
- TESTED: önceden tanımlı test uygulanmış; sonuç raporlu.
- CONFIRMED: bağımsız veri/yöntemle tekrarlanmış bulgu; kapsamı açıkça belirtilmiş.
- REJECTED: testte desteklenmeyen hipotez.
- BLOCKED: erişim veya yöntem engeli.
- DATA_GAP: gerekli veri mevcut değil.

CONFIRMED, gelecekteki tahmin başarısı veya kârlılık garantisi değildir.

## 5. Hipotez ve deney kaydı zorunlulukları
Her hipotez için:
- hypothesis_id, created_at_utc, source_refs
- açık önerme ve beklenen ilişki
- asset/venue/market_type/quote kapsamı
- feature definitions ve lookback windows
- observation_cutoff_utc ve available_at_utc
- kontrol grubu / baseline
- alternatif açıklamalar
- falsification criteria
- train/test veya discovery/validation ayrımı
- çoklu test ve lookahead kontrolleri
- başarısız/etkisiz örnekler
- sonuç, belirsizlik, kod/metodoloji sürümü

Tahminler sonuç görülmeden önce Prediction Ledger'a yazılır; sonradan değiştirilmez, düzeltmeler yeni sürüm olur.

## 6. Momentum Radar'a özgü araştırma eksenleri
- Erken aktivite ve fiyat ilerleme verimliliği.
- Aktivite/çaba artarken fiyat sonucunun zayıflaması.
- Volatilite sıkışması ve genişleme rejimleri.
- Tepki asimetrisi: olumlu ve olumsuz katalizörlere farklı yanıt.
- Hareket devamlılığı, geri çekilme, başarısız hareket ve yeniden güçlenme.
- Çoklu zaman ölçeği: 5m, 15m, 1h, 6h, 24h, 48h, 72h, 7d; veri kapsamına göre.
- MFE, MAE, drawdown, recovery duration ve outcome windows.

Günlük UTC close-to-close >= +20% tarihsel vaka etiketi olarak kalır; erken gözlem için minimum eşik değildir.

## 7. Veri ve araştırma dürüstlüğü
- OHLCV ham kaynak, UTC timestamp ve checksum mümkün olduğunca korunur.
- Exchange, instrument, market type, quote currency ve volume definition karıştırılmaz.
- Veri boşlukları doldurulmaz; gap-aware segmentasyon ve warm-up uygulanır.
- Tam piyasa taraması yapılmadıysa tam kapsam iddiası kurulmaz.
- Lookahead, survivorship, selection, leakage, regime drift ve multiple testing riskleri raporlanır.
- Kazananlar, kaybedenler, false positive ve kontrol örnekleri birlikte incelenir.
- Kâr garantisi, doğrulanmamış sinyal eşiği veya nedensellik iddiası üretilmez.

## 8. Arşiv ve ajan belleği
Bu doktrin, GitHub deposundaki sürümlenmiş araştırma kaydıdır; ChatGPT'nin kalıcı belleği veya çalışan Context Keeper ajanı değildir.
- Her anlamlı kitap incelemesi ayrı knowledge note.
- Doktrin değişiklikleri sürümlü ve karar gerekçeli.
- Session handoff dosyaları kaldığımız yeri, açık işleri ve kanıtları taşır.
- Context Keeper uygulaması tamamlanıp test edilene kadar arşiv GitHub'dır.
- Kullanıcının OKX CryptoScalp Pro projesi bu araştırmadan ayrı tutulur.

## 9. Kitap Arşivi 2 — işlem durumu
- Dosya alındı: `arşiv2.rar`.
- Bu oturumda dosya içeriği henüz açılamadı; kitap envanteri ve içerik incelemesi yapılmadı.
- İçerik incelenmeden kitap isimleri, yazarlar veya çıkarımlar tahmin edilmeyecek.
- İlk erişilebilir veri analizi/Python oturumunda RAR envanteri çıkarılacak; her kitabın gerçek metin erişim durumu kaydedilecek.
- Kullanıcı yeni kitap arşivleri göndermeye devam edebilir; her arşiv aynı protokolle ele alınır.

## 10. Sonraki çalışma
1. Kitap Arşivi 2 içeriğini aç ve gerçek envanterini çıkar.
2. Kitapları disiplin alanlarına ve Momentum Radar araştırma sorularına göre önceliklendir.
3. Her kaynaktan en az bir test edilebilir hipotez veya “bu kaynak şu an doğrudan uygulanabilir fikir vermiyor” sonucu çıkar.
4. Ortak kavramları birleştirmek yerine önce karşılaştırmalı kavram haritası oluştur.
5. Prediction Ledger ve MR-19 Market Response Efficiency tasarımıyla bağlantı kur.
6. Yeni kanıt geldikçe doktrini v0.2, v0.3 olarak geliştir; geriye dönük sessiz değişiklik yapma.

**Doktrin ilkesi:** CROSS-DISCIPLINARY INSPIRATION, EMPIRICAL OPERATIONALIZATION, ADVERSARIAL TESTING, AUDITABLE MEMORY.
