# Momentum Radar — Kitap Arşivi 1 / İlk Okuma ve Mühendislik Notları
**Tarih:** 2026-12-08  
**Kaynak dosya:** `kitap arşiv1.rar` (33,610,323 bytes)  
**İnceleme kapsamı:** RAR envanteri + Project Gutenberg bibliyografik kayıtları + erişilebilen tam metin bölümleri  
**Durum:** İlk okuma turu; 12 eserin tamamı baştan sona okunmuş değildir. Tam metin erişilemeyenler açıkça işaretlenmiştir.

## 1. Arşiv incelemesi — önemli teknik bulgu
RAR arşivi 12 adet Project Gutenberg HTML ZIP paketi içeriyor. ZIP'lerin içeriği esas olarak `*-images.html` ve kitap görselleridir; metin dosyaları arşivde bulunmuyor. Bu nedenle “RAR içindeki 12 kitabın tümünü okudum” demek doğru olmaz. Kitap kimlikleri Gutenberg eBook numaralarından bibliyografik sayfalarla eşleştirildi. Aşağıdaki ilk okuma, tam metnine erişilebilen kitapların metni ve diğerlerinin yalnızca katalog kaydı/otomatik özeti temelindedir.

## 2. Kitap envanteri
| Gutenberg ID | Eser | Yazar | İlk değerlendirme |
|---:|---|---|---|
| 70410 | A History of Commerce | Clive Day | Ticaret ağları, dağıtım, politik/askerî/fiziksel sürtünmeler |
| 65278 | A Tract on Monetary Reform | John Maynard Keynes | Para değeri istikrarı, kur rejimleri, beklentiler ve makro rejim |
| 70377 | Fifty Years in Wall Street | Henry Clews | Piyasa tarihi, panikler, borsa kurumları ve spekülatif dönemler |
| 55308 | Progress and Poverty | Henry George | Büyüme, rant, spekülasyon ve refah dağılımı |
| 34463 | How to Invest Money | George Garr Henry | Risk dağıtımı, varlık/securities ayrımı ve yatırım ilkeleri |
| 25009 | The World's Greatest Books, Vol. 14: Philosophy and Economics | Arthur Mee et al. | Felsefe ve ekonomi düşüncesinden derleme |
| 75570 | Psychology of the Stock Market | G. C. Selden | Spekülatif döngü, kalabalık psikolojisi, haber tepkisi |
| 60979 | Reminiscences of a Stock Operator | Edwin Lefèvre | Fiyat davranışı gözlemi, hipotez kaydı, isabet/yanılma kontrolü |
| 30107 | Principles of Political Economy | John Stuart Mill | Üretim, emek, sermaye ve ekonomik ilişkiler |
| 60082 | The Stock Exchange from Within | William C. Van Antwerp | Borsa işlevi, fiyat keşfi, rekabet ve piyasa kurumları |
| 59518 | The Theory of Stock Exchange Speculation | Arthur Crump; H. W. Rosenbaum editör/notları | Spekülasyon riski, sabır, sermaye ve kayıpları sınırlama |
| 73647 | The Psychology of Speculation: The Human Element in Stock Market Transactions | Henry Howard Harper | Duygular, karar hataları ve spekülasyon psikolojisi |

## 3. Tam metninden doğrudan incelenen ilk eserler

### 3.1 G. C. Selden — Psychology of the Stock Market (1912)
**Metin durumu:** Gutenberg tam metni erişilebilir; önsöz, içindekiler ve ilk bölümler doğrudan incelendi.

Selden'in ana çerçevesi, kısa/orta vadeli fiyat dalgalanmalarında piyasa katılımcılarının zihinsel tutumlarının rol oynayabildiği; daha geniş, aylar/yıllar süren hareketlerin ise genel finansal koşullarla bağlantılı olduğudur. Yazar tipik bir spekülatif döngüyü durgunluk ve düşük ilgiyle başlatır; ilk küçük fiyat ilerlemeleri, kısa pozisyonların çözülmesi, kamu ilgisinin artması, hızlanan yükseliş, dağıtım/arz artışı, tepe çevresindeki kararsızlık ve daha hızlı düşüş gibi aşamalar tarif eder.

Önemli fikir: **Fiyatın habere tepkisizleşmesi de bilgi olabilir.** Selden, belirgin yükselişten sonra iyi haberlerin artık fiyatı ilerletememesini arzın dolmuş olabileceği; düşüş ortamında kötü haberlerin fiyatı aşağı itememesini ise satış baskısının tükenmesi/arzın azalmış olabileceği şeklinde yorumlar. Bu, modern kripto piyasasına doğrudan kanıt olarak taşınamaz; sınanabilir bir hipotez üretir.

Selden ayrıca piyasa görüşünün kişi sayısıyla değil, pozisyon büyüklüğü/sermaye ağırlığıyla etkili olabileceğini savunur. Bu görüş, sosyal medya mesaj sayısını “piyasa kanaati” saymamamız gerektiğine dair önemli bir uyarıdır.

**Momentum Radar'a aktarılabilecek hipotezler:**
- H1 — Haber/olay tepki verimliliği: Benzer önem sınıfındaki olumlu haberlerden sonra fiyatın, hacmin ve volatilitenin verdiği tepki zaman içinde zayıflıyor mu?
- H2 — Kötü habere direnç: Negatif katalizör pencerelerinde fiyat düşüşü ve satış hacmi beklenen ölçüde artmıyorsa, bu durum sonraki dönemde aşağı yönlü devamın azalmasıyla ilişkili mi?
- H3 — İlerleme başına katılım: Hacim/işlem sayısı artarken net fiyat ilerlemesi düşüyorsa, bu dağıtım veya arz emilimi ihtimalini artırıyor mu?
- H4 — Spekülatif döngü fazı: Düşük ilgi → erken fiyat sertleşmesi → katılım artışı → hızlanan hareket → yüksek aktivite fakat düşük ilerleme → yön değişimi sıralaması tarihsel kripto olaylarında gözleniyor mu?

**Operasyonel ölçümler:** event-window abnormal return; haber öncesi/sonrası 5m/15m/1h/6h/24h tepki; quote volume ve trade count değişimi; signed taker flow mevcutsa agresör yönü; realized volatility; price impact; return per unit volume; maksimum olumlu/olumsuz excursion. Haber sınıfları ve zaman damgaları önceden belirlenmeli; sonradan seçilmiş haberlerle nedensellik kurulmaz.

### 3.2 Edwin Lefèvre — Reminiscences of a Stock Operator (1923)
**Metin durumu:** Tam metin erişilebilir; açılış bölümleri ve gözlem/öngörü doğrulama anlatısı incelendi. Eser romanlaştırılmış anlatı niteliğindedir; tarihsel anekdotlar sistematik veri değildir.

Açılışta anlatıcı, fiyatları yalnızca para değeri olarak değil sürekli değişen sayılar olarak izlediğini; tekrar eden davranış kalıplarını yüzlerce gözlemle karşılaştırdığını anlatır. Daha önemlisi, yalnızca tahmin üretmediğini; gözlemlerini küçük bir deftere kaydedip ertesi gün/sonraki gün için beklentisini yazdığını ve sonradan gerçek fiyat kayıtlarıyla isabetini kontrol ettiğini belirtir.

**Momentum Radar için ders:** Araştırma hafızası, “ben bunu daha önce gördüm” hissi değil; zaman damgalı tahmin, önceden tanımlı sonuç penceresi ve sonradan doğrulama kaydıdır. Bu, Context Keeper'ın ve vaka veri tabanının merkezine konulmalı.

**Mühendislik çıktısı — Prediction Ledger:**
- hypothesis_id, created_at_utc, asset_id, venue, market_type
- observation_cutoff_utc (o anda gerçekten bilinen son veri)
- observed_features (sadece cutoff'a kadar)
- predicted_state / expected direction / expected horizon
- confidence class (kalibre edilmemişse sayısal olasılık değil)
- invalidation condition
- evaluation windows: 5m, 15m, 1h, 6h, 24h, 48h, 72h, 7d
- outcome: hit / miss / mixed / unresolved
- MFE, MAE, drawdown, time-to-event
- source lineage and code/version hash

Bu kayıt gelecekteki veriyi geçmiş tahmine sızdırmayı (lookahead leakage) önlemek için immutable/append-only olmalı; düzeltmeler yeni sürüm olarak eklenmeli.

### 3.3 Arthur Crump — The Theory of Stock Exchange Speculation (1887)
**Metin durumu:** Gutenberg tam metni erişilebilir; önsöz ve erken metin bölümü incelendi.

Editör H. W. Rosenbaum'un önsözü, Crump'ın spekülasyon konusunda uyarıcı yaklaşımını öne çıkarır; kendi yorumunda başarılı spekülatör için açık zihin, sermaye ve sabrı vurgular. Özellikle kâr arzusunun kayıplardan kaçınma disiplinini gölgeleyebileceğini belirtir. Büyük kayıpların karar kalitesini bozabileceği ve aşırı riskin davranışsal zincirleme sonuçları olabileceği anlatılır.

**Momentum Radar'a aktarım:** Bu eser doğrudan fiyat sinyali sağlamaz. Araştırma sisteminin risk ve hata raporlaması için ilke sağlar: başarı yalnızca kazanan olaylarla ölçülmemeli; yanlış alarm, başarısız devam, gecikmiş tespit ve büyük MAE ayrı raporlanmalıdır. Kârı büyütme ölçüsünden önce kayıp kuyruğunu ve başarısızlık biçimlerini görünür kıl.

### 3.4 John Maynard Keynes — A Tract on Monetary Reform (1923)
**Metin durumu:** Tam metin erişilebilir; önsöz ve içindekiler/doğrudan giriş bölümü incelendi.

Keynes, paranın değer ölçüsü olarak güvenilirliğini ve değer değişiminin yatırımcı, iş insanı, ücretli ve üretim üzerindeki etkilerini tartışır. Kitabın yapısı para değerindeki değişim, kamu maliyesi, para ve döviz teorisi, satın alma gücü paritesi, mevsimsel döviz hareketleri, forward piyasası ve farklı para politikası hedeflerini kapsar.

**Momentum Radar'a aktarım:** Tek bir kripto varlığın hareketi yalnızca kendi OHLCV serisi içinde açıklanamaz. BTC rejimi, toplam piyasa likiditesi, stablecoin/quote varlık istikrarı, faiz/dolar likiditesi ve risk iştahı gibi dış rejim değişkenleri kontrol değişkeni olabilir. Ancak 1923 para politikası tartışmalarını bugünün kripto mikro yapısına birebir eşitlemek tarihsel anakronizm olur.

### 3.5 Henry Clews — Fifty Years in Wall Street
**Metin durumu:** Tam metin erişilebilir; içindekiler ve tarihsel bölüm yapısı incelendi. Tam kitap bölüm bölüm analiz edilmedi.

Eserin kapsamı yalnızca fiyat tahminleri değil; panikler, finansal kurumlar, demiryolu finansmanı, sermaye-emek ilişkileri, piyasa düzeni, finans merkezi ve tarihsel boom dönemlerini içerir. Bu, piyasa hareketlerinin kurumlar ve makroekonomik çevre içinde ele alınması gerektiğini hatırlatır. Anlatı tarihsel ve kişisel tanıklık içerdiğinden nicel kanıt olarak kullanılamaz.

## 4. Katalog kaydı/özet düzeyinde kalan eserler
Aşağıdaki eserlerin bu turda arşiv içindeki kopyaları metin değil görsel ağırlıklı olduğundan, tam metin analizi yapılmış değildir. Gutenberg katalog sayfasındaki bibliyografik kayıt ve otomatik özet düzeyinde ilk sınıflandırma yapıldı:
- Clive Day — A History of Commerce
- Henry George — Progress and Poverty
- George Garr Henry — How to Invest Money
- Arthur Mee et al. — The World's Greatest Books, Vol. 14
- John Stuart Mill — Principles of Political Economy
- William C. Van Antwerp — The Stock Exchange from Within
- Henry Howard Harper — The Psychology of Speculation
Bu kitaplar için içerik/argüman ayrıntısı ancak tam metin elde edilip incelendikten sonra yazılmalıdır.

## 5. Bugünün özgün araştırma fikri: Tepki Verimliliği ve Tepki Asimetrisi
Selden'in “iyi/kötü habere fiyatın verdiği tepki” fikrini Momentum Radar'a yeni bir ölçüm ailesi olarak taşıyalım. İsim önerisi: **Market Response Efficiency (MRE)** — piyasanın dışsal/ölçülebilir bir uyarana karşı fiyat, hacim ve volatilite tepkisinin etkinliği.

Bu bir bulgu değil; yeni araştırma hipotezidir.

### 5.1 Tanım
Her katalizör/uyarı olayı için:
- `stimulus_class`: pozitif / negatif / nötr / belirsiz
- `stimulus_time_utc`: ilk doğrulanabilir yayın/olay zamanı
- `pre_window`: olaydan önceki fiyat/hacim/volatilite rejimi
- `post_windows`: 5m, 15m, 1h, 6h, 24h
- `price_response`: yönlü ve mutlak getiri
- `participation_response`: quote volume, trade count, taker buy/sell imbalance
- `volatility_response`: realized volatility / range expansion
- `persistence`: ilk tepkinin ne kadarının sonraki pencerelerde korunduğu
- `reversal_fraction`: ilk tepkinin ne kadarının geri verildiği

### 5.2 İlk proxy'ler
- **Response amplitude:** olay sonrası anormal getiri / olay öncesi volatilite.
- **Participation amplification:** olay sonrası hacim veya işlem sayısı oranı.
- **Price progress efficiency:** mutlak net getiri / normalize edilmiş quote volume.
- **Persistence ratio:** ilk tepkinin sonraki pencere sonunda korunan kısmı.
- **Reversal ratio:** ilk tepkinin sonraki pencerede geri verilen bölümü.
- **Asymmetry:** benzer büyüklükte pozitif ve negatif uyarılara verilen tepkilerin farkı.

Payda sıfır/çok küçükse ölçüm undefined olmalı; keyfi epsilon ile anlamlıymış gibi gösterilmemeli. Farklı varlıklar arasında karşılaştırma için ölçekleme ve likidite grupları gerekir.

### 5.3 Test tasarımı
1. Haber/olay örneklemini sonuçtan bağımsız, önceden tanımlı kurallarla seç.
2. Aynı varlık ve benzer piyasa rejiminde katalizör olmayan eşleştirilmiş kontrol pencereleri oluştur.
3. Haber öncesi sızıntı/önceden fiyatlama penceresini ölç.
4. Olumlu ve olumsuz katalizörleri ayrı incele.
5. İlk tepki ile 1h/6h/24h devam ve geri dönüşü karşılaştır.
6. Kazanan, başarısız ve etkisiz örnekleri birlikte tut.
7. Çoklu test, örneklem seçimi, likidite ve haber önem sınıfı etkilerini raporla.
8. Sinyal eşiği veya otomatik işlem kuralı üretme; önce ölçümün tekrarlanabilirliğini test et.

### 5.4 Falsifikasyon
Hipotez şu durumlarda desteklenmez:
- MRE, katalizör olmayan kontrol pencerelerinden ayrışmıyorsa.
- Ölçüm yalnızca yüksek hacim veya yüksek volatiliteyi tekrar adlandırıyorsa.
- Etki likidite/varlık büyüklüğü kontrol edilince kayboluyorsa.
- Sonuç yalnızca sonradan seçilmiş “kazanan” haberlerde görülüyorsa.
- Tepki ölçümü farklı borsalarda tutarlı değilse.

## 6. Veri mühendisliği ve yeni modül önerisi
Önerilen araştırma modülü: `MR-19 — Market Response Efficiency & Asymmetry`.

Asgari tablolar:
- `stimulus_events`: olay kimliği, türü, yayın zamanı, kaynak, doğrulama durumu, önem sınıfı.
- `response_windows`: varlık/venue/market_type, başlangıç-bitiş UTC, fiyat/hacim/volatilite ölçümleri.
- `matched_controls`: eşleştirilmiş kontrol penceresi ve eşleştirme özellikleri.
- `response_metrics`: MRE proxy değerleri, payda/ölçekleme politikası, undefined nedenleri.
- `hypothesis_ledger`: önceden kaydedilmiş hipotez ve test planı.
- `evaluation_results`: pozitif/negatif/nötr/başarısız/karışık sonuç ve kalite etiketi.

Her kayıtta `source_id`, `source_version`, `retrieved_at_utc`, `event_time_utc`, `available_at_utc`, `venue`, `market_type`, `quote_currency`, `asset_id` ve `method_version` alanları korunmalı.

## 7. Kaynak ve kanıt ayrımı
- Selden, Lefèvre, Crump ve Keynes için bu raporda yer alan içerik, Gutenberg tam metninden incelenen kısımlara dayanır.
- Clews için tam metin erişilebilir olmakla birlikte yalnızca içindekiler/tarihsel kapsam ilk turda incelenmiştir.
- Diğer yedi eser için bu raporda yalnızca katalog bibliyografisi/otomatik özet kullanılmıştır; bunlardan ayrıntılı metinsel sonuç çıkarılmamıştır.
- MRE ve MR-19, kitapların kanıtlanmış piyasa yasası değil; kaynaklardan esinlenerek tasarlanmış, test edilmesi gereken özgün araştırma önerisidir.

## 8. Kaynak bağlantıları
- Gutenberg #70410 — https://www.gutenberg.org/ebooks/70410
- Gutenberg #65278 — https://www.gutenberg.org/ebooks/65278
- Gutenberg #70377 — https://www.gutenberg.org/ebooks/70377
- Gutenberg #55308 — https://www.gutenberg.org/ebooks/55308
- Gutenberg #34463 — https://www.gutenberg.org/ebooks/34463
- Gutenberg #25009 — https://www.gutenberg.org/ebooks/25009
- Gutenberg #75570 — https://www.gutenberg.org/ebooks/75570
- Gutenberg #60979 — https://www.gutenberg.org/ebooks/60979
- Gutenberg #30107 — https://www.gutenberg.org/ebooks/30107
- Gutenberg #60082 — https://www.gutenberg.org/ebooks/60082
- Gutenberg #59518 — https://www.gutenberg.org/ebooks/59518
- Gutenberg #73647 — https://www.gutenberg.org/ebooks/73647

## 9. Karar ve sonraki işler
1. MR-19 fikrini **HYPOTHESIS / PROPOSED** statüsünde araştırma backlog'una ekle; roadmap ana sürümünü henüz değiştirme.
2. Prediction Ledger'ı Context Keeper ve vaka arşiviyle ortak kayıt sözleşmesi olarak tasarla.
3. Selden'in tepki asimetrisi fikrini haber olaylarıyla sınırlama: borsa listeleme/delist, token unlock, ağ kesintisi, büyük likidasyon, funding rejimi ve BTC piyasa şoku gibi olay sınıflarını ayrı tut.
4. Önce olay zaman damgası doğrulama ve veri kullanılabilirliği (available_at) sözleşmesini kur.
5. Binance ve Massive verileriyle küçük, kontrollü bir veri pilotu yapılabilir; her kaynağın enstrüman ve hacim semantiği ayrı tutulmalı. Massive kapsamı/planı ve tarihsel veri erişimi teyit edilmeden erişim varsayılmamalı.
6. Bu aşamada gerçek piyasa verisi üzerinde MRE hesaplanmadı; hiçbir sinyal, performans veya kârlılık iddiası yoktur.

**Bugünün araştırma cümlesi:** Fiyat hareketinin büyüklüğünü değil, piyasanın uyarana verdiği tepkinin verimliliğini, asimetrisini ve kalıcılığını ölçmeyi deneyelim.

**Kapanış ilkesi:** OBSERVE THE RESPONSE • RECORD BEFORE PREDICTING • TEST AGAINST CONTROLS
