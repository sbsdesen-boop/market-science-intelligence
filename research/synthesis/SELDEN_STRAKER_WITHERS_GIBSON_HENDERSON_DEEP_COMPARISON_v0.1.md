# Momentum Radar — Selden, Straker, Withers, Gibson ve Henderson Derin Karşılaştırması v0.1

**Tarih:** 2026-12-10  
**Durum:** Kaynak inceleme kayıtlarına dayalı derin karşılaştırma; ampirik doğrulama veya kabul edilmiş doktrin değildir.  
**Amaç:** Önceki genel sentezi derinleştirerek beş kaynağın farklı analiz düzeylerini, örtüşmelerini, gerilimlerini ve kripto piyasasında gözlenebilirlik sınırlarını netleştirmek.

## 1. Kapsam ve kaynak dürüstlüğü

Bu not aşağıdaki GitHub inceleme kayıtlarına dayanır:
- Selden (1912), `FULLTEXT_REVIEW_002_SELDEN_1912.md`: sekiz bölüm, önsöz ve notlar incelenmiş.
- Straker (1904; 3. baskı 1920), `FULLTEXT_REVIEW_003_STRAKER_1904.md`: 14 bölüm ve ek incelenmiş; anlatılan kurum ve örneklerin önemli kısmı 1902–1903 İngiliz para piyasasına aittir.
- Withers (1916), `FULLTEXT_REVIEW_005_WITHERS_1916.md`: sekiz bölümlü yapılandırılmış ilk geçiş; satır satır akademik inceleme değildir.
- Gibson (1907), `FULLTEXT_REVIEW_004_GIBSON_1907.md`: tam HTML metin ilk-geçiş iddia kodlaması; modern ampirik doğrulama değildir.
- Henderson (1922), `FULLTEXT_REVIEW_006_HENDERSON_1922.md`: giriş ve on bölümden temsilî pasajlarla yapılandırılmış ilk geçiş/kısmi inceleme; paragraf paragraf tam inceleme değildir.

Dolayısıyla aşağıdaki karşılaştırma mevcut inceleme kayıtlarının sentezidir. Beş özgün eserin tümü aynı derinlikte yeniden okunmuş gibi sunulmaz. Tarihsel metinsel iddialar ile Momentum Radar'a yönelik modern yorumlar ayrıdır. Kaynakta yer alan tarihsel bir gözlem, 2016–2026 kripto piyasasında doğrulanmış etki değildir.

## 2. Beş yazarın cevap verdiği farklı sorular

| Kaynak | Birincil analiz düzeyi | Temel soru | Güçlü katkı | Başlıca kör nokta |
|---|---|---|---|---|
| Selden | Katılımcı psikolojisi, beklenti ve pozisyon | Aynı haber/fiyat hareketi farklı pozisyon ve beklentilerde neden farklı karşılanır? | Kamuoyu, sermaye, pozisyon, haber sürprizi ve analist yanlılığını ayırır. | Ölçülmüş order flow/pozisyon verisi yok; evre anlatısı genellenemez. |
| Straker | Finansman ve kurumlar arası likidite ağı | Fon sistemde bulunsa bile doğru yerde, doğru vadede ve stres anında erişilebilir mi? | Fonlama, teminat, vade uyumsuzluğu, güven, merkezilik ve stres likiditesi. | Tarihsel bankacılık yapısı modern kripto altyapısı değildir. |
| Withers | Aracılık, ihraç, envanter ve teşvik | Görünen piyasa faaliyeti bağımsız nihai talep mi, yoksa aracı/finansman mekanizmasının ürünü mü? | Organik talep ile aracılı aktiviteyi; itibar, komisyon ve envanter riskini ayırır. | İlk geçiş ve seçilmiş tarihsel örnekler; modern market-maker davranışına doğrudan kanıt yok. |
| Gibson | Piyasa rejimi, grup ayrışması ve spekülatif dalgalar | Aynı hareket geniş piyasa ve kredi rejimi içinde hangi aşamada ve hangi varlık grubunda oluşuyor? | Çoklu zaman ölçeği, piyasa breadth'i, rejim koşulları ve olayın kırılganlığı açığa çıkarması. | Aşamalar öznel; sabit periyodiklik ve evrensel sıra kanıtlanmıyor. |
| Henderson | Ekonomik arz-talep teorisi ve marjinal koşullar | Fiyatı ortalama/aggregate durum mu, yoksa mevcut koşullardaki marjinal alıcı-satıcı mı belirler? | Marjinal analiz, diğer koşulların sabitliği, hareket/kayma ayrımı ve teori-fakt disiplini. | Ekonomik kavramlar doğrudan emir defteri metriği değildir; inceleme kısmi. |

**Ana sentez:** Bu yazarlar aynı mekanizmanın beş eşanlamlı anlatımı değildir. Selden katılımcının beklenti/pozisyon katmanını; Straker fonlama ve likidite ağını; Withers aracılık ve talep kalitesini; Gibson rejim ve piyasa genişliğini; Henderson ise marjinal fiyat belirlenme mantığını ele alır. Birbirlerini tamamlayabilirler, fakat biri diğerinin ölçümünü ikame edemez.

## 3. Derin karşılaştırma: beş temel ayrım

### 3.1 Katılımcı sayısı, sermaye, marjinal emir ve fiyat etkisi

**Selden'in metinsel katkısı:** Kamuoyunun görünürlüğü ve katılımcı sayısı, finansal olarak etkili pozisyon/sermaye ile aynı değildir. Pozisyonlar (short covering, zorunlu satış, elde tutulan arz) fiyat hareketine geri besleme verebilir.

**Henderson'ın katkısı:** Fiyatı ortalama katılımcı kanaati değil, mevcut koşullarda marjindeki arz ve talep etkileşimi belirler. Ortalama veya toplam değerler marjinal koşulu örtebilir.

**Modern yorum:** “Büyük sermaye fiyatı belirler” cümlesi tek başına fazla kabadır. Fiyat etkisi; agresif emir büyüklüğü, yönü, mevcut karşı taraf derinliği, spread, emirlerin yenilenmesi/çekilmesi, venue ve zaman penceresiyle birlikte düşünülmelidir. Büyük sermaye mevcut olsa bile işlem yapmıyorsa o anda marjinal fiyat etkisi yaratmaz. Çok sayıda küçük katılımcı ise breadth yaratabilir ama her birinin marjinal etkisi sınırlı olabilir.

**Gözlenebilir proxy aileleri:** signed aggressive notional, trade-size distribution, trade count, order-flow imbalance, depth-normalized flow, venue concentration, price progress per unit of signed flow. Bunlar “gerçek talep” veya katılımcı kimliği değil, sınırlı proxy'lerdir.

**Yanlışlama/alternatif:** Fiyat ilerlemesi hacim/akış proxy'leriyle açıklanmayabilir; ortak BTC hareketi, haber, quote currency, veri kalitesi, spread değişimi veya ölçülmeyen venue akışı gözlenen ilişkiyi yaratabilir.

### 3.2 Likidite: bakiye, kotasyon, derinlik ve stres altında yürütülebilirlik

**Straker'in metinsel katkısı:** Sistem genelinde para/varlık bulunması, belirli kurumun o anda ödeme yapabilecek nakde sahip olması demek değildir. Muhasebe açısından likit görünen varlık stres anında uygun fiyattan satılamayabilir. Fonun nerede bulunduğu, vadesi, teminat niteliği ve aracıya erişim önemlidir. Aynı bilanço göstergesi sakin ve stres rejiminde farklı anlam taşıyabilir.

**Withers'in tamamlayıcı katkısı:** Bir aracının kabul ettiği/iskonto ettiği enstrümanın likiditesi, karşı tarafın kredisine ve ağın güvenine bağlıdır. Görünen kotasyon, nihai talep veya sağlam finansman garantisi değildir.

**Selden'in mikro düzey katkısı:** Pasif emirler agresif akışı emebilir; emirlerin geri çekilmesi fiyat hassasiyetini artırabilir. Destek/direnç kalıcı bir çizgi değil, zamanla değişen emir/likidite durumudur.

**Modern yorum:** En az dört farklı değişkeni ayrı tut:
1. Sistem/venue üzerinde raporlanan toplam fon veya bakiye.
2. Ekranda görünen kotasyon ve L2 derinliği.
3. Belirli büyüklükte emir için fiilen yürütülebilir derinlik ve slippage.
4. Stres altında yenilenen, erişilebilir ve finanse edilebilir likidite.

OHLCV bu dördünü tek başına ölçmez. L2 snapshot'ı da gelecekteki likiditeyi veya sağlayıcının bilanço gücünü göstermez.

**Yanlışlama/alternatif:** Derinlikteki düşüş, likidite sağlayıcı çekilmesinden değil volatiliteye bağlı normal quote yönetiminden, veri örnekleme sıklığından veya başka venue'ye kayan akıştan kaynaklanabilir.

### 3.3 Organik talep, aracılı aktivite ve envanter

**Withers'in metinsel katkısı:** Underwriter, kamu talebi zayıfken menkul kıymeti kendi üzerinde tutabilir. İtibar ve komisyon, gerçek incelemenin yerini alabilir. Aracıların desteklediği işlem/yerleştirme aktivitesi bağımsız nihai yatırımcı talebini temsil etmeyebilir. Verdiği tarihsel örnekler seçilmiş vakalardır; evrensel sıklık kanıtı değildir.

**Straker'in tamamlayıcı katkısı:** Aracılar yalnızca işlem kolaylaştırmaz; fonları yeniden dağıtır, vade/teminat dönüşümü yapar ve kendileri de fonlama bağımlılığı taşıyabilir. Bir aracıya ait likidite kapasitesi, onun kredi/fonlama ağından bağımsız değildir.

**Selden'in tamamlayıcı katkısı:** Görünen kamu ilgisi veya işlem faaliyeti, gerçek pozisyon ve marjinal sermaye akışıyla aynı şey değildir.

**Modern yorum:** Bir token'da yüksek hacim veya fiyat desteği görülmesi, geniş ve bağımsız alıcı kitlesini kanıtlamaz. Araştırma; venue payı, işlem büyüklüğü dağılımı, alım-satım yönü, piyasa derinliği, issuer/market-maker açıklamaları ve bağımsız venue doğrulamasını ayrı ayrı ele almalıdır. Beneficial ownership veya market-maker envanteri çoğu zaman kamu verisinden bilinemez; bilinmeyen alanı “organik” ya da “manipülatif” diye doldurmayız.

**Yanlışlama/alternatif:** Venue yoğunlaşması tek başına yapay talep değildir; token'ın likiditesi doğal olarak tek büyük borsada yoğunlaşmış olabilir. Karşılaştırma, varlığın listeleme yaşı ve pazar yapısına göre yapılmalıdır.

### 3.4 Rejim, piyasa genişliği, evre ve döngü

**Gibson'ın metinsel katkısı:** Uzun spekülatif dalgalar ile kısa ara hareketler ayrı incelenmelidir; farklı varlık grupları ayrışabilir; para/kredi koşulları yükselişin sürdürülebilirliğini koşullandırabilir. Bir olay, kök neden olmaktan ziyade önceden var olan kırılganlığı açığa çıkaran vesile olabilir. Aynı metin sabit periyodiklik iddialarına karşı uyarı taşır.

**Selden'in tamamlayıcı katkısı:** Birikim, katılım genişlemesi, coşku, dağıtım ve düşüş anlatısı araştırma için durum dili sağlayabilir; fakat aynı eser tarihsel analojilerin mekanik kurala dönüştürülmemesini de söyler.

**Henderson'ın katkısı:** Genel eğilimler “diğer koşullar aynıyken” işler; kurumlar ve koşullar değiştiğinde gözlenen sonuç da değişebilir. Denge, her an gerçekleşen sabit durum değil, koşullu bir eğilim olabilir.

**Modern yorum:** Döngü, tek bir sabit takvim periyodu olarak değil; farklı ufuklarda, piyasa rejimine koşullu durum/geçiş olasılıkları olarak araştırılabilir. Piyasa breadth'i, sektör/varlık grubu dispersiyonu, BTC-relative return ve funding/liquidity regime tekil coin fiyatından ayrı tutulmalıdır.

**Yanlışlama/alternatif:** Görülen aşama dizisi sonradan etiketleme, seçilmiş örnek, survivorship veya ortak piyasa trendi ürünü olabilir. Aşamalar atlanabilir, ters sırada gelebilir veya hiç oluşmayabilir. Sabit döngü varsayımı önceden kabul edilmez.

### 3.5 Haber, beklenti ve önceden var olan kırılganlık

**Selden:** Haber başlığının yönü değil, önceden beklenene göre sürprizi ve bilginin fiyatlanma zamanı önemlidir. Analistin kendi pozisyonu, yorumu bozabilir.

**Gibson:** Olay/başlık, kırılgan bir piyasa durumunda tetikleyici/vesile olabilir; daha geniş koşullar ayrı değerlendirilmelidir.

**Withers:** İtibar, açıklama kalitesi, komisyon ve teşvikler bilginin güvenilirliğini etkileyebilir.

**Straker:** Güven ve fonlama erişimi, stres öncesinde görünmeyen bir kırılganlık taşıyabilir.

**Modern yorum:** Event time, first public publication time, revision time, first ingestion time, pre-event market movement ve post-event reaction ayrı kaydedilir. Haber sonrası gözlem, pre-event feature olarak kullanılmaz. Zaman eşleşmesi tek başına nedensellik değildir; ortak neden, ters nedensellik ve bilgi sızıntısı ihtimali korunur.

## 4. Kaynaklar arası gerçek gerilimler

1. **Sermaye ağırlığı vs. marjinal emir:** Selden'in sermaye vurgusu Henderson'ın marjinal koşuluyla aynı değildir. Toplam sermaye, ancak marjinal işlem/derinlik ilişkisi üzerinden fiyat etkisine dönüşür.
2. **Likidite bolluğu vs. likidite erişimi:** Straker sistem düzeyi fonlama ağını; Selden emir düzeyi pasif likiditeyi ele alır. Bunlar farklı zaman ölçeklerinde aynı anda zıt yönde hareket edebilir.
3. **Aracı istikrarı vs. aracılık kırılganlığı:** Aracılar likiditeyi bağlayabilir ve kolaylaştırabilir; aynı zamanda kısa vadeli fonlama/yoğunlaşma nedeniyle kırılganlık yaratabilir. Aracı varlığı otomatik olarak iyi veya kötü değildir.
4. **Evre anlatısı vs. marjinal koşul:** Gibson/Selden evreleri geniş bağlam sağlar; Henderson her anda fiyatı belirleyen marjinal koşula odaklanır. Evre etiketi mikro fiyat etkisini açıklamaz.
5. **Olay katalizörü vs. önceden biriken durum:** Haber gerçek katalizör olabilir, fakat etkisinin büyüklüğü önceden oluşmuş likidite/pozisyon/fonlama koşuluna bağlı olabilir. “Haber sadece bahaneydi” de kanıtsız bir kesinlik olur.
6. **Teorik denge vs. sürekli rejim değişimi:** Henderson'ın eğilim/denge çerçevesi, kripto gibi 24/7 piyasalarda her an denge varsayımına dönüştürülmemeli. Gibson ve Straker'ın tarihsel anlatıları da tek başına rejim sınıflandırması sağlamaz.

Bu gerilimler şu aşamada çözülmüş sayılmaz. Farklı analiz düzeyleri olarak birlikte korunurlar.

## 5. Araştırma için birleşik, ama nedensellik iddiası taşımayan mekanizma haritası

**A. Ön koşullar:** piyasa rejimi, varlık arzı, venue yapısı, fonlama/teminat, likidite sağlayıcı kapasitesi, piyasa genişliği.  
**B. Beklenti ve bilgi:** kamuya açık bilgi, beklenti, belirsizlik, önceden fiyatlama, güven.  
**C. Katılım/pozisyon:** yeni katılım, mevcut pozisyon değişimi, short covering, forced selling, dikkat.  
**D. Akış ve aracılık:** agresif/pasif emirler, trade-size, venue yoğunlaşması, aracı envanteri (gözlenebiliyorsa).  
**E. Fiyat oluşumu:** spread, executable depth, replenishment, slippage, price impact.  
**F. Geri besleme:** fiyat değişiminin dikkat, pozisyon, teminat, fonlama ve yeni katılımı değiştirmesi.  
**G. Sonuç:** devam, genişleme, yavaşlama/absorpsiyon, likidite çekilmesi, tersine dönüş veya başarısız hareket.

Bu harita tek yönlü ve zorunlu sıra değildir. Döngüsel geri besleme, atlanan katmanlar, eşzamanlılık ve gözlenemeyen bağlantılar mümkündür. Her ok için ters nedensellik, ortak neden, proxy hatası ve seçilim yanlılığı alternatifleri tutulmalıdır.

## 6. Yeni araştırma soruları (açık; test başlatma emri değildir)

- **Q-020 — Marjinal fiyat etkisi:** Signed aggressive notional, trade count ve trade-size dağılımı executable depth'e göre normalize edildiğinde kısa ufuklu price progress/failure ayrımına katkı sağlıyor mu?
- **Q-021 — Absorpsiyon mu, veri/venue artefaktı mı?:** Yüksek agresif akışa rağmen düşük fiyat ilerlemesi hangi koşullarda pasif absorpsiyon, hangi koşullarda örnekleme/venue eksikliği veya geçici quote davranışı?
- **Q-022 — Aracılık bağımlılığı:** Venue/market-maker yoğunlaşması ve görünen hacim kalitesi, aynı fiyat hareketinin devam/başarısızlık olasılığıyla ilişkili mi?
- **Q-023 — Fonlama ile emir likiditesi etkileşimi:** Funding/OI/teminat baskısı ile spread/depth/replenishment birlikte ele alındığında likidite stresini daha iyi tarif ediyor mu?
- **Q-024 — Piyasa breadth'i ve tekil varlık hareketi:** Asset-level hareket, cohort/sector/BTC rejiminden ne kadar ayrışıyor; bu ayrışma hangi koşullarda kalıcı?
- **Q-025 — Evre etiketlerinin tekrarlanabilirliği:** Selden/Gibson evre kavramları, sonuçtan habersiz ve önceden belirlenmiş proxy'lerle farklı değerlendiricilerce güvenilir biçimde etiketlenebilir mi?
- **Q-026 — Haber ve kırılganlık etkileşimi:** Aynı tür olay, önceden tanımlı likidite/pozisyon rejimlerinde farklı piyasa tepkileriyle ilişkili mi? Nedensellik için ayrıca tasarım gerekir.
- **Q-027 — Denge ve rejim geçişi:** Marjinal arz-talep ilişkisi ve feature davranışı rejime göre değişiyor mu; tek bir sabit katsayı varsayımı başarısız oluyor mu?

Tüm sorular **OPEN / NOT TESTED**. Bu notta OHLCV veya order-book üzerinde hesaplama yapılmadı.

## 7. Ajanlara kademeli bilgi aktarımı — Packet 003

Bu karşılaştırma, mevcut Packet 001 ve Packet 002'nin yerine geçmez; onların üzerine dar kapsamlı derinleştirme katmanı ekler.

| Rol | Yeni görev | Beklenen çıktı | Şu anki durum |
|---|---|---|---|
| BK-002 Knowledge & Data Provenance | Her iddianın tam kaynak pasajı/sayfa bağlamı ve kaynak inceleme derinliğiyle eşleşmesini denetle. | Claim-to-source traceability tablosu; belirsiz/ikincil iddialar listesi | DESIGN_ONLY |
| BK-003 Market Universe & OHLCV | Q-020–Q-027'nin hangilerinin OHLCV ile, hangilerinin trade/L2/derivatives/news data gerektirdiğini ve veri hakkı kapılarını eşleştir. | Observability & rights matrix; veri toplama yok | DESIGN_ONLY |
| BK-004 Technical & Lifecycle Science | Evre, marjinal price impact proxy, çoklu ufuk ve rejim koşullu geçiş kavramlarının geçmişe bakmayan operasyonel tanım taslağını hazırla. | Terim/formül taslağı; henüz eşik veya test yok | DESIGN_ONLY |
| BK-005 Behavioral & Cross-Disciplinary Science | Beş yazarın kavramlarını karıştırmadan bir kavram sözlüğü, mekanizma/alternatif açıklama matrisi oluştur. | Concept ontology + falsification register | DESIGN_ONLY |
| BK-006 News & Catalyst Intelligence | Selden/Gibson/Withers çerçevesinde event/publication/revision/ingestion timestamp ve expectation evidence standardını denetle. | Event evidence protocol | DESIGN_ONLY |
| BK-008 Case Autopsy & Archive Curator | Tarihsel olay arşivindeki adayları bu mekanizma haritasına göre etiketlemenin mümkün olup olmadığını salt-okunur değerlendir. | Case mapping gaps; yeni vaka iddiası yok | DESIGN_ONLY |
| BK-009 Independent Validation | Bu karşılaştırmadaki kavram kaymalarını, proxy overreach, survivorship, hindsight ve alternatif açıklamaları adversarial biçimde incele. | PASS/FAIL/OPEN eleştiri notu; bağımsızlık sınırı açık | NOT_STARTED |
| BK-010 Research Advisor | Karşılaştırmanın doktrin taslağına hazır olup olmadığını ve hangi açıkların önce kapatılacağını değerlendir. | Readiness memo; doctrine acceptance yok | WAITING_FOR_ROLE_OUTPUTS |

**Çalıştırma dürüstlüğü:** Bu görevler GitHub'da atanmış/planlanmış rol görevleridir. Bu ortamda bağımsız ajan runtime'ı başlatıldığına veya ajanların arka planda çalıştığına dair kanıt yoktur. Çıktı ancak ilgili rol gerçekten yürütülüp artefaktı commit edildiğinde COMPLETE sayılır. Aynı model tarafından üretilen farklı rol taslakları bağımsız doğrulama yerine geçmez.

## 8. Sonraki sıra

1. Bu karşılaştırmayı BK-002/BK-005 kaynak ve kavram denetimine aç.
2. BK-003 gözlenebilirlik/hak matrisini hazırlasın; veri toplama başlatmasın.
3. BK-004 evre ve proxy tanımlarını formülleştirsin; eşik optimize etmesin.
4. BK-009 adversarial inceleme yapsın; kendi kendine bağımsız PASS vermesin.
5. BK-010 tüm çıktılardan doktrin-readiness değerlendirmesi çıkarsın.
6. Sonra FPP3 Ch.5 ve arşiv envanteri okumasına devam et. Ampirik veri edinimi kitap/arşiv önceliği tamamlanmadan öne çekilmez.

## 9. Nihai kanıt sınıflaması

- **Kaynakta metinsel olarak bulunan:** Beş eserin mevcut inceleme kayıtlarında belirtilen iddialar ve kapsamlar.
- **Karşılaştırmalı sentez:** Beş kaynağın farklı analiz düzeylerinin birbirini tamamlayabildiği, ancak aynı kavramları ölçmediği değerlendirmesi.
- **Araştırma hipotezi:** Q-020–Q-027; hiçbiri kripto verisinde test edilmedi.
- **Veri/kanıt eksikliği:** gerçek katılımcı kimliği, beneficial ownership, aracı envanteri, tam executable depth, fonlama ağları ve beklenti ölçümleri çoğu durumda mevcut değil veya bu çalışmada incelenmedi.
- **Yapılmadı:** OHLCV analizi, order-book/trade verisi analizi, istatistiksel test, backtest, eşik/puan/strateji üretimi.

**İlke:** Kavramsal örtüşme ampirik doğrulama değildir. Çelişkiyi erken kapatmayız; bilinmeyeni hikâyeyle doldurmayız.
