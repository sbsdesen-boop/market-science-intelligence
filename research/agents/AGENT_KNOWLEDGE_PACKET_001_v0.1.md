# Momentum Radar — Ajan Bilgi Paketi 001
**Sürüm:** 0.1  
**Tarih:** 2026-12-10  
**Yükleme aşaması:** 1 — proje çerçevesi ve ilk tarihsel kaynak kümesi  
**Hedef roller:** Tüm uzman roller; özellikle Orchestrator, Behavioral & Cross-Disciplinary Science, Technical & Lifecycle Science, Independent Validation  
**Kaynak durumu:** Aşağıdaki içerik mevcut arşiv incelemelerinin kontrollü özetidir. Kaynak incelemelerin yerine geçmez; ajanlar gerektiğinde orijinal inceleme dosyasını açmalıdır.

## 1. Ajanlara aktarılacak ana proje çerçevesi
Yetkili yön: Momentum Radar Master Research Roadmap v2.1.
- Araştırma hedefi tek bir büyük yükseliş eşiğini yakalamaktan ibaret değildir; yönlü momentumun PRECONDITION → ACTIVATION → REACTION → CONTINUATION/PROPAGATION → TERMINAL STATE yaşam döngüsü incelenir.
- UTC günlük kapanıştan kapanışa >=20% tarihsel arşiv etiketi olarak korunur; erken algılamanın alt eşiği değildir.
- Intraday olaylar günlük kapanış olaylarından ayrı tutulur.
- Yukarı/aşağı yön, devam, zayıflama, başarısız kırılım, geri çekilme ve yeniden güçlenme adayları ayrı hedeflerdir.
- Başarılı örnekler kadar başarısız örnekler ve matched controls gerekir.
- Veri kaynağı, borsa, market type, sembol, quote currency, volume semantics, UTC ve veri sürümü korunur.
- Kanıt sınıfları: CONFIRMED, SUPPORTED, WEAK EVIDENCE, REJECTED, NOT TESTED, INSUFFICIENT DATA.
- Kitap görüşü ampirik kanıt değildir. Tek vaka, uzman görüş birliği veya geriye dönük açıklama doktrin kabulü sağlamaz.
- OKX CryptoScalp Pro ayrı projedir; hiçbir kod/parametre/log/test/entegrasyon değişikliği yapılmaz.
- Kaynak erişimi, indirme/saklama/yeniden kullanım hakkı anlamına gelmez. Hak kontrolü olmadan yeni toplu veri edinimi yapılmaz.

## 2. Ajanların ortak çalışma protokolü
Her analiz şu ayrımı görünür tutar:
1. SOURCE CLAIM — kitabın/incelemenin gerçekten söylediği.
2. MR INTERPRETATION — kripto araştırmasına aktarımımız.
3. TESTABLE HYPOTHESIS — ölçülebilir önerme.
4. ALTERNATIVE EXPLANATIONS — aynı gözlemi açıklayabilecek diğer mekanizmalar.
5. FALSIFICATION — hangi sonuç hipotezi zayıflatır/reddeder?
6. DATA REQUIREMENTS & RIGHTS — gereken alanlar, kaynak, kullanım hakkı.
7. STATUS — DESIGN_ONLY / BLOCKED / NOT_TESTED / COMPLETE.
8. EVIDENCE GRADE — kanıt derecesi.
Ajanlar eksik veri veya kaynağı uyduramaz. Kendi ürettikleri analizi bağımsız doğrulama diye etiketleyemez.

## 3. İlk tarihsel kaynak kümesi — kitaplardan çıkarılan yöntemsel dersler

### 3.1 Otto H. Kahn (1917), The New York Stock Exchange and Public Opinion
Arşiv: `research/book_archives/FULLTEXT_REVIEW_001_KAHN_1917.md`
- Kaynak türü: NYSE ile ilişkili bir finansçının kurumsal savunma konuşması; bağımsız ampirik çalışma değildir.
- Araştırma açısından: borsa/altyapı kaynaklı etkiler ile katılımcı davranışını ayır; işlem görünürlüğü/şeffaflık etkisini ölçmeden varsayma; short-selling mekanizmasının dengeleyici veya bozucu etkisini piyasa koşullarına göre test et.
- Karşı açıklamalar: görünürlük bilgi asimetrisini azaltabilir veya kalabalık tepkisini eşzamanlılaştırabilir; short pozisyonlar likidite sağlayabilir veya kaldıraç/teminat stresiyle hareketi büyütebilir.
- Kriptoya aktarım sınırı: spot, margin ve perpetual short mekanizmaları aynı değildir; funding, OI, liquidation ve order book alanları ayrı tutulmalıdır.
- Kanıt statüsü: kaynak savları tarihsel iddialardır; Momentum Radar için hipotez, doğrulanmış bulgu değil.

### 3.2 G. C. Selden (1912), Psychology of the Stock Market
Arşiv: `research/book_archives/FULLTEXT_REVIEW_002_SELDEN_1912.md`
- Kaynak türü: erken 20. yüzyıl ABD hisse piyasası üzerine tarihsel uygulamacı metni; modern ampirik veri/identification sunmaz.
- Ana araştırma ayrımları: kamu dikkati ≠ gerçek pozisyon/emir akışı; katılımcı sayısı ≠ marjinal sermaye/fiyat etkisi; haber ≠ beklentiye göre sürpriz; görünen destek/direnç tek manipülatörün kanıtı değildir; analistin kendi pozisyonu yorumunu kirletebilir.
- Test yönü: fiyat ilerlemesini agresif akış, derinlik, OI/funding/liquidations ve katılım ölçülerinden ayır; yüksek hacim + zayıf fiyat ilerlemesi olgusunu absorption/karşı likidite hipotezi olarak ele al ama order-book ve sonuç verisi olmadan teşhis koyma.
- Kanıt statüsü: yüksek değerli hipotez kaynağı; evrensel spekülatif döngü veya işlem kuralı değil.

### 3.3 F. Straker (1904; 3. baskı 1920), The Money Market
Arşiv: `research/book_archives/FULLTEXT_REVIEW_003_STRAKER_1904.md`
- Kaynak türü: tarihsel İngiliz para piyasası ve bankacılık sistemi üzerine ders/pratisyen metni.
- Ana mekanizma: likidite tek bir havuz değildir; kurumlar, bilançolar, vade, teminat, güven ve ödeme zamanlamasıyla bağlı ağdır.
- Kritik ayrımlar: sistemde bir yerde fon bulunması ≠ aktörün o anda erişebilmesi; muhasebe likiditesi ≠ stres altında kayıpsız gerçekleşebilir likidite; teminatın varlığı ≠ teminatın stres anında nakde dönüşebilmesi.
- Kriptoya aktarım: hacim, OI, funding veya görünen order-book depth tek başına gerçek/executable liquidity değildir. Spread, derinlik, slippage, venue ve fonlama kısıtları birlikte ele alınmalı.
- Sınır: 1903 altın standardı/banka rezerv oranları veya tarihsel eşikler kriptoya taşınamaz.

### 3.4 Thomas Gibson (1907), The Cycles of Speculation
Arşiv: `research/book_archives/FULLTEXT_REVIEW_004_GIBSON_1907.md`
- Kaynak türü: tarihsel piyasa uygulamacısının sentezi; seçilmiş olay ve tecrübeye dayanır, modern sistematik örneklem değildir.
- Araştırma değeri: spekülatif fiyat hareketleri daha geniş kredi/para koşullarıyla etkileşebilir; varlık grupları ayrışabilir; görünür haber önceden kırılgan olan yapıyı açığa çıkarabilir; büyük ve ara dalgalar ayrılmalıdır.
- Test yönü: rejim, BTC/ETH bağlamı, sektör/kohort breadth ve likidite katmanlarını kontrol et; sabit periyot veya evrensel aşama dizisi varsayma.
- Sınır: takvimsel döngü, contrarian kural veya aşama sırası kanıtlanmış değildir.

## 4. İlk paket için ajan görevleri
- BK-001: Kaynak iddiaları ile MR yorumlarını birbirinden ayıran bağımlılık haritası oluştur.
- BK-004: Selden/Straker/Gibson fikirlerinden ölçülebilir aday değişkenleri ve zaman-cutoff gereksinimlerini çıkar; henüz eşik önermesin.
- BK-005: Kahn/Selden/Straker/Gibson için proxy, alternatif açıklama ve yanlışlama matrisi oluştur.
- BK-008: Her hipotez için pozitif, başarısız ve matched-control vaka gereksinimini belirt.
- BK-009: Bu paket içindeki aktarım hatalarını, tarihsel anakronizmi, kavram karışıklığını ve bağımsızlık eksikliğini eleştir; ampirik kanıt gibi sunulan hiçbir iddiayı kabul etme.
- Diğer roller: kendi kapsamına düşen veri, haber/sosyal veya kaynak hakları gereksinimlerini yalnızca tasarım seviyesinde not et.

## 5. Paket 001 kapsam dışı
- Ham OHLCV indirme veya yeni veri edinimi.
- Gerçek piyasa verisinde feature hesaplama veya backtest.
- Herhangi bir sinyal eşiği, birleşik skor veya BUY/SELL/SHORT kuralı.
- Kitap iddialarını doğrulanmış kripto piyasa gerçeği saymak.
- Bağımsız ajan runtime'ının çalıştığını iddia etmek.

## 6. Sonraki kademeli yükleme planı
- Paket 002: Withers + Henderson — finansman/likidite ağı, marjinal etki, arz-talep ve kurumlar.
- Paket 003: FPP3 Ch.2–4 — grafik, decomposition, feature families; ACF/STL/Hurst/entropy/shift ölçüm sözleşmeleri.
- Paket 004: FPP3 Ch.5 ve pratik modelleme — benchmark, residual, rolling-origin, interval/calibration, multiple testing.
- Paket 005: Master Roadmap v2.1 Reaction Chain ve lifecycle labels — olay/etiket sözleşmesi, leakage ve terminal outcome.
- Paket 006: Kaynak izinleri, veri kalite ve kohort manifesti — ampirik çalışma için giriş kapıları.
Her paket önce sürümlenir, kaynaklarla ilişkilendirilir ve read-back doğrulanır. Yeni paketler önceki paketi sessizce değiştirmez; çelişki varsa conflict log açılır.

**Paket 001 kararı:** Uzman rollere ilk kontrollü bilgi aktarımına hazır. Bu kayıt, kalıcı ajana otomatik bağlam enjeksiyonu yapıldığı anlamına gelmez; görev yürütülürken bu paket ve kaynak incelemeler referans alınmalıdır.
