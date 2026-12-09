# Momentum Radar — Kaynaklar Arası Karşılaştırma ve Çelişki Sicili
**Sürüm:** v0.1  
**Tarih:** 2026-12-10  
**Durum:** İlk sentez / araştırma tasarımı; ampirik sonuç değildir.  
**Amaç:** Kitap ve yöntem kaynaklarını art arda özetlemek yerine, ortak iddiaları, gerçek çelişkileri, farklı analiz düzeylerini ve henüz çözülemeyen noktaları tek yerde karşılaştırmak.

## 1. Kapsam ve dürüstlük kaydı

Bu turda doğrudan açılıp denetlenen yerel yüklemeler:
- `Momentum_Radar_Master_Research_Roadmap_v2.1.docx`
- `Momentum_Radar_Bilgi_Merkezi_v1.2.docx`
- `Momentum_Radar_Ozel_Ajanlar_Operating_Pack_v0.2.docx`
- `2016-2026_Kripto_Piyasasi_Tarihsel_Olaylar_Arsivi.docx`
- `Momentum_Radar_Phase_0_3_Kapsam_Matrisi_v0.3.csv`
- `Yapıştırılan metin.txt` (önceki oturumdan devam metni)

Bu altı dosya aynı tür kaynak değildir: ilk üçü yönetişim/işletim belgesi, dördüncüsü seçilmiş olay kronolojisi, beşincisi kapsam snapshot'ı, altıncısı önceki konuşma/çalışma notudur. Bunlar kitapların kendisi olarak değerlendirilmemiştir.

GitHub'da ayrıca kitap inceleme kayıtları 001–010, doktrin not defteri, doğrulama kuyruğu ve ajan bilgi paketi açılmıştır. İnceleme sicili altı tarihsel eser + FPP3 adlı tek modern kitabın dört hedefli incelemesidir; on ayrı kitap değildir. Withers (005) ilk geçiş taraması, Henderson (006) yapılandırılmış kısmi taramadır. FPP3 incelemeleri kitabın tamamının okunduğu anlamına gelmez. Bu sentez, mevcut inceleme kayıtlarının sentezidir; henüz bütün orijinal eserlerin satır satır bağımsız yeniden okunması tamamlanmış değildir.

## 2. Ortak fikir kümeleri — kaynaklar nerede örtüşüyor?

### O-01 — Görünen fiyat/hacim, gerçek talep ve piyasa gücünün tamamı değildir
- **Selden:** Kamuoyu/katılımcı sayısı ile etkin sermaye ve marjinal fiyat etkisini ayırır; hacim artarken fiyatın az ilerlemesi absorption veya karşı likidite ihtimalini gündeme getirir.
- **Withers:** Görünen işlem ve kotasyon, organik son yatırımcı talebini veya sağlam finansmanı garanti etmez; aracıların envanteri/teşviki piyasayı olduğundan sağlıklı gösterebilir.
- **Henderson:** Fiyatı marjinal alıcı/satıcı belirler; ortalama değerler marjinal koşulu örtebilir.
- **Straker:** Likidite, erişilebilir fon, vade, teminat, güven ve ödeme ağlarına bağlıdır; tek bir hacim veya bakiye ölçüsü değildir.
- **Kahn:** Katılımcıların geniş toplamı fiyat oluşumunda önemlidir, fakat büyük aktörler hareketi hızlandırabilir; işlem görünürlüğünün rolü tartışmalıdır.

**Sentez:** Fiyat, hacim, trade count, katılımcı sayısı ve görünen derinlik birbirinin yerine kullanılamaz. Bunlar farklı mekanizmaların kısmi ölçüleridir.

**Test edilebilir soru:** Aynı getiri ve toplam quote-volume düzeyinde; trade count, signed flow, venue concentration, depth resilience ve fiyat ilerlemesi farklı continuation/failure sonuçlarını ayırıyor mu?

**Sınır:** OHLCV tek başına emir yönünü, gerçek alıcı/satıcı kimliğini, beneficial ownership'ü, pasif emilim veya manipülasyonu kanıtlamaz.

### O-02 — Beklenti, haber ve fiyatlama zamanı ayrılmalıdır
- **Selden:** Haber başlığının olumlu/olumsuz olması değil, beklentiye göre sürprizi ve bilginin önceden fiyatlanıp fiyatlanmadığı önemlidir.
- **Henderson:** Fiyat hareketi talep eğrisi kaymasıyla aynı şey değildir; diğer koşullar ve rejim hesaba katılmalıdır.
- **Gibson:** Haber, önceden oluşmuş kırılganlığı açığa çıkarabilir; daha geniş kredi/likidite ve döngü bağlamı önemlidir.
- **Kahn:** Söylenti ve doğrulanmamış bilgi yapay fiyat hareketleriyle ilişkili olabilir; ancak konuşma bunu ölçmez.
- **Withers:** İhraççı/aracı itibarı, açıklama kalitesi ve teşvikler bilgi değerlendirmesini bozabilir.

**Sentez:** Haber zamanı, olay zamanı, ilk güvenilir yayın, güncelleme, retrieval zamanı ve fiyatın ilk tepkisi ayrı tutulmalıdır. Sonradan yayınlanan haber, geriye dönük olarak öncü sinyal yapılamaz.

**Test edilebilir soru:** İlk güvenilir kamuya açık bilgiden önce başlayan fiyat/akış değişimi, haber sonrası hareketten ayrı bir örüntü mü gösteriyor?

**Sınır:** Zaman birlikteliği nedensellik değildir; beklenti verisi yoksa surprise skoru uydurulamaz.

### O-03 — Likidite, piyasa derinliği ve finansman rejime bağlıdır
- **Straker / Withers:** Likidite yalnızca görünen fiyat veya işlem hacmi değil; karşı taraf, teminat, iskonto edilebilirlik, settlement ve stres koşullarında erişim meselesidir.
- **Selden:** Alıcı yokluğu, zorunlu satış ve pasif emirlerin geri çekilmesi fiyat etkisini büyütebilir.
- **Kahn:** Kısa satış bazı koşullarda dengeleyici, bazı koşullarda bozucu olabilir; mekanizma piyasa koşullarına bağlıdır.
- **Henderson:** Genel eğilimler ancak “diğer koşullar eşitken” geçerlidir; rejim değişince ilişki de değişebilir.

**Sentez:** Likidite ve kaldıraç etkileri koşulsuz sabit katsayılar olarak ele alınmamalı. Spot, margin, perpetual ve diğer türevler ayrı mekanizma katmanlarıdır.

**Test edilebilir soru:** Aynı aktivite anomalisi; düşük/yüksek derinlik, BTC rejimi, funding/OI ve venue yoğunlaşmasına göre farklı sonuçlanıyor mu?

**Sınır:** Spot OHLCV, funding, liquidation, L2 depth veya karşı taraf riskini tek başına göstermez.

### O-04 — Döngü ve yaşam döngüsü yararlı olabilir; evrensel sıra olduğu kanıtlanmış değildir
- **Selden:** Spekülatif döngüyü aşamalar halinde anlatır, fakat aynı kitap tarihsel benzetmelerin mekanik kural yapılmasına karşı uyarır.
- **Gibson:** Büyük ve küçük dalgaları, kredi/para koşullarını ve varlık grupları arasındaki farklılıkları vurgular; sabit takvimsel döngü kanıtı sunmaz.
- **Henderson:** Normal/denge, her an görülen tipik durum değildir; dalgalanmalar ve çevrimler içinde işleyen bir merkez/tendens olarak düşünülmelidir.
- **FPP3:** Zaman serisi bileşenleri ve özellikleri ölçülebilir; betimleyici özellik, tek başına tahmin sinyali değildir.
- **Master Roadmap v2.1:** PRECONDITION → ACTIVATION → REACTION → CONTINUATION/PROPAGATION → TERMINAL STATE çerçevesini araştırma organizasyonu olarak tanımlar.

**Sentez:** Reaction Chain, doğrulanmış doğa yasası değil; olayları tutarlı biçimde etiketlemek ve test etmek için aday bir durum çerçevesidir. Aşamaların atlanması, sıralamanın değişmesi veya hiç oluşmaması mümkün olmalıdır.

**Test edilebilir soru:** Aşamalar önceden tanımlanmış, geçmişe bakmayan kurallarla kodlandığında farklı varlık ve rejimlerde tekrar ediyor mu; geçiş olasılıkları ve süreleri istikrarlı mı?

### O-05 — Araştırmacı yanlılığı, seçilmiş örnek ve geriye dönük hikâye riski
- **Selden:** Pozisyon ve önceden benimsenmiş görüş, aynı verinin yorumunu bozabilir; “They” gibi belirsiz aktör anlatıları nedensel açıklamanın yerini alamaz.
- **Kahn:** Kurumsal savunma konuşmasıdır; konuşmacının çıkar ilişkisi iddiaların ağırlığını sınırlar.
- **Withers / Gibson / Straker:** Tarihsel anlatılar ve seçilmiş örnekler mekanizma üretebilir, fakat baz oranı veya evrensellik kanıtlamaz.
- **Henderson:** Teori ilgili gerçeklere ve doğru sıraya tabi olmalıdır.
- **FPP3:** Görsel inceleme, tanı ve dış örneklem değerlendirmesi birbirinden ayrılmalıdır.

**Sentez:** Her hipotezde kaynak iddiası, araştırmacı yorumu, veri gözlemi ve nedensel iddia ayrı alanlardır. Başarılı vakalar kadar başarısız ve matched-control vakalar zorunludur.

## 3. Gerçek çelişkiler ve görünürdeki çelişkiler

| Çatışma | Kaynak A | Kaynak B | İlk değerlendirme | Nasıl çözülecek? |
|---|---|---|---|---|
| Şeffaflık piyasayı iyileştirir mi, kalabalığı eşzamanlılaştırır mı? | Kahn: işlem görünürlüğü denetim/güven sağlar. | Kahn'ın kendi karşı olasılığı ve Selden: yaygın beklenti/yorum aynı anda tepki doğurabilir. | Aynı mekanizmanın iki yönlü etkisi olabilir; mantıksal çelişki değil. | Görünürlük/raporlama gecikmesi, spread, impact, volatilite ve eşzamanlı akış ölçülür. |
| Döngü aşamaları tekrar eder mi, her olay kendine özgü müdür? | Selden/Gibson: tekrar eden aşama ve dalgalar. | Selden: tarihsel benzetmeler mekanik kural değildir; Henderson: koşullar değişir. | Evrensel deterministik sıra iddiası reddedilmeli; koşullu durum geçişi hipotezi korunabilir. | Aşama sırası, atlanan aşamalar, rejim ve varlık bazında önceden tanımlı etiket testi. |
| Kalabalık mı, büyük sermaye mi fiyatı belirler? | Kahn: geniş katılımcı toplamı. | Selden: sermaye ağırlığı ve marjinal alım gücü. | Sahte ikilik: fiyat marjinde oluşur, fakat marjinal emir geniş katılımcıların/sermayenin etkileşimi içindedir. | Headcount yerine agresif notional / executable depth / concentration ölçülür. |
| Trendle birlikte gitmek mi, aşırı duyarlılığa karşı durmak mı? | Selden: aktif trader için duyarlılık eğilimini izle. | Selden: aşırı iyimserlik/kötümserlikte dikkatli ol. | Ufuk ve yaşam döngüsü belirtilmezse çelişki; erken/orta trend ile geç/kırılgan trend ayrılmalı. | UP_EARLY, CONTINUATION, DECAY ve TERMINAL durumları ayrı hedeflenir; her ufuk ayrı test edilir. |
| Kısa satış istikrar sağlar mı, düşüşü büyütür mü? | Kahn: short selling aşırı fiyatı frenleyebilir. | Kaldıraç/teminat/forced covering mekanizması ve modern piyasa yapısı ters etki yaratabilir. | Rejim, enstrüman ve pozisyon yapısına bağlı çift yönlü hipotez. | Spot short, margin, perpetual; funding, OI, liquidation ve depth ayrı incelenir. |
| Genel arz-talep eğilimi kısa vadeli fiyatı açıklar mı? | Henderson: arz-talep eğilimleri fiyatı koordine eder. | Selden/Straker/Withers: beklenti, likidite, finansman ve aracılar kısa vadeli sonucu değiştirebilir. | Çelişki değil, analiz düzeyi farkı. | Makro/rejim, marjinal akış ve piyasa mikro-yapısı katmanları birlikte ama ayrı ölçülür. |

## 4. Kaynakların kanıt ağırlığı — aynı kefeye konulamaz

- **FPP3 (2021):** Zaman serisi tanımlama ve tahmin değerlendirme yöntemleri için modern yöntem kaynağıdır. Kitapta anlatılan yöntemlerin kendisi, Momentum Radar özelliklerinin kriptoda işe yaradığını kanıtlamaz.
- **Henderson (1922):** Teori-fakt ilişkisi, marjinal koşullar, diğer koşulların sabitliği ve kurumların etkisi için kavramsal/ekonomik kaynak. İnceleme kısmi ilk geçiştir.
- **Withers (1916):** Finansal aracılık, kredi/likidite ağı, underwriting teşvikleri ve görünür piyasa ile organik talep ayrımı için tarihsel mekanizma kaynağı. İnceleme ilk geçiştir; seçilmiş Honduras vakası temsilî örnek değildir.
- **Selden (1912):** Beklenti, pozisyon, dikkat, likidite ve analist yanlılığı için zengin tarihsel hipotez kaynağı; modern deneysel psikoloji veya ampirik piyasa kanıtı değildir.
- **Kahn (1917):** Kurumsal piyasa savunusu ve şeffaflık/short selling savları için birincil tarihsel söylem; çıkar çatışması ve ölçüm eksikliği belirgindir.
- **Straker (1904/1920) ve Gibson (1907):** Tarihsel para piyasası/kredi/döngü mekanizmaları için kavramsal kaynaklar; modern kriptoya aktarım hipotez düzeyindedir.
- **2016–2026 olay arşivi:** Seçilmiş tarihsel olay kronolojisi; eksiksiz olay evreni veya nedensel etki veri seti değildir.

Kanıt dereceleri her kaynak savına ayrı atanmalıdır. “Kaynakta yazıyor” yalnızca metinsel doğrulamadır; modern piyasada doğrulanmış etki değildir.

## 5. Önceki doktrin adaylarıyla bağlantı

Mevcut D-CAND-01–13 adaylarının hiçbiri bu sentez nedeniyle otomatik kabul edilmez. Özellikle:
- D-CAND-03 (özellik ≠ sinyal) kaynaklar arası güçlü yöntemsel uyum taşır; yine de doktrin kabul sürecindeki operasyonel/tekrarlanabilir aşamalar korunur.
- D-CAND-04/05 (aykırı ve eksik veri) FPP3 ve proje veri-kökeni ilkeleriyle uyumludur.
- D-CAND-06 (ufukları ayırma) FPP3 ve Selden'in kısa/uzun ufuk ayrımlarıyla uyumludur.
- D-CAND-08–11 (ACF/STL/shift/entropy/Hurst/ARCH) yalnızca özellik ailesi tasarımıdır; hiçbir yön tahmini kanıtı oluşturmaz.
- D-CAND-12/13 (residual ve belirsizlik kalibrasyonu) model değerlendirme disiplinidir; piyasa sinyali değildir.

Yeni bir doktrin maddesi eklemek için henüz erken. Önce mevcut adayların örtüşme/bağımlılık ve olası çakışma haritası tamamlanmalıdır.

## 6. Kaynak ve proje belgeleri arasındaki sürüm çelişkisi

- Bilgi Merkezi v1.2 ve Roadmap v2.1 içindeki tarihsel Phase 0.3 durum satırları, 9 Aralık 2026 tarihli daha sonraki Phase 0.3 kapanış kararından eskidir.
- Bu eski satırlar silinmeyecek; “o belge yayımlandığında durum buydu” şeklinde tarihsel snapshot olarak korunacaktır.
- Güncel yürütme durumunda Phase 0.3 CLOSED kararı ve sonradan güncellenmiş devam kayıtları esas alınır.
- Phase 0.3 kapanışı tam piyasa taraması, yeni veri edinme/saklama izni veya ham OHLCV kalite kapısının otomatik geçilmesi değildir.
- Ajan Operating Pack v0.2, rol ve görev sözleşmesi tanımlar; kalıcı runtime veya bağımsız çalışan ajanların varlığını kanıtlamaz.

## 7. Açık araştırma soruları ve öncelik

1. **Ölçüm ayrımı:** OHLCV ile gerçekten neyi ölçebiliriz; trade count, taker-buy, order flow, L2 depth, funding/OI ve sosyal/haber alanları için hangi ayrı veri kaynakları gerekir?
2. **Piyasa rejimi:** Aynı aday özellik BTC yükseliş, düşüş, yatay ve stres rejimlerinde aynı ilişkiyi koruyor mu?
3. **Hareket yaşam döngüsü:** Erken hareket, devam, zayıflama, başarısız hareket ve yeniden güçlenme geçmişe bakmadan nasıl etiketlenir?
4. **Görünür hacim kalitesi:** Bir hareket kaç venue/quote pair üzerinde yaygın; yoğunlaşma ve executable depth ile ne kadar destekleniyor?
5. **Beklenti ve haber:** İlk kamuya açık zaman ile fiyat hareketinin başlangıcı arasında doğrulanabilir öncelik ilişkisi var mı?
6. **Yanlış pozitif:** Aynı özellikleri gösterip hareket etmeyen veya kısa süre sonra tersine dönen pencereler ne kadar yaygın?

Öncelik sırası: kaynak kapsamı ve çelişki sicilini tamamla → hipotezleri bağımlılıklarına göre grupla → veri gereksinimi/izin kapılarını eşleştir → operasyonel tanım ve yanlışlama tasarımlarını dondur → ancak izinli ve kalite kapısından geçmiş veri varsa betimleyici test.

## 8. Ajanlara bilgi aktarımı için yeni kural

Paket 002 ve sonraki paketler şu dört ek bileşeni taşımadan dağıtılmamalıdır:
1. Önceki paketlerle örtüşen iddialar.
2. Önceki paketlerle çelişen veya farklı analiz düzeyinde kalan iddialar.
3. Hangi kaynağın hangi konuda daha yüksek kanıt ağırlığı taşıdığı ve neden.
4. Ajanın çözmesi gereken açık çatışma, alternatif açıklama ve yanlışlama koşulu.

Ajanlar kaynakları “uzlaştırmak” zorunda değildir. Kanıt yoksa çatışma açık bırakılır. Çelişkili hipotezler aynı testte karşılaştırılabiliyorsa karşılaştırılır; ölçülemiyorsa UNKNOWN/NOT TESTED olarak kalır.

## 9. Bu sürümün sonucu

**Doğrulanmış:** Yerel yüklemelerin türleri ve içerikleri; GitHub'daki mevcut inceleme kayıtlarının kapsam beyanları; eski Phase 0.3 snapshot'larının yeni kapanış kararıyla tarihsel olarak çelişmesi.

**Desteklenen yöntemsel sentez:** Fiyat/hacim/katılım/likidite ayrımları, beklenti-zamanlama ayrımı, rejim koşulluluğu, döngülerin deterministik yasa sayılmaması ve araştırmacı yanlılığı kontrolü kaynaklar arasında tekrar eden ortak temalardır.

**Hipotez / test edilmemiş:** Bu temaların kripto varlıklarında erken hareket, devam, zayıflama, çıkış veya yeniden güçlenme tahminine katkısı.

**Henüz yapılmadı:** Bu turda yeni ham OHLCV analizi, hipotez backtest'i, nedensel olay çalışması veya bağımsız uzman incelemesi yapılmadı.

---
**İlke:** Yeni bilgi eskisinin üzerine yığılmaz. Önce eşleştirilir, çelişki siciline alınır, kanıt ağırlığı tartılır; sonra test kuyruğuna ve ajan paketlerine aktarılır.


## 10. Tarihsel olay arşivindeki OKX bölümlerinin sınırı

Yüklenen `2016-2026_Kripto_Piyasasi_Tarihsel_Olaylar_Arsivi.docx` içinde OKX CryptoScalp Pro için veri şeması, backtest protokolü ve proje sıralaması içeren bölümler de bulunuyor. Bunlar belgenin tarihsel/önceki proje bağlamını gösterir; Momentum Radar için görev veya yetki oluşturmaz. Güncel Master Roadmap v2.1 ve proje ayrılığı kararı gereği bu bölümlerden bot parametresi, sinyal eşiği, test sonucu veya entegrasyon talimatı Momentum Radar'a aktarılmayacaktır. Olayların tarihsel haber/fiyat bağlamı, kendi kaynak ve doğrulama sınırlamalarıyla ayrı araştırma malzemesi olarak kalabilir.
