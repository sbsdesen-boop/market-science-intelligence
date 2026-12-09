# Momentum Radar — Hareketin Oluşum Mekanizması: Önce Ne Değişir, Ne Gözlenir, Zincir Nerede Kırılır? v0.1

**Tarih:** 2026-12-10  
**Durum:** Kaynak inceleme kayıtlarına dayalı kavramsal sentez. Doğrulanmış kripto piyasa modeli, sinyal, eşik veya işlem kuralı değildir.  
**Dayanak kayıtları:** Selden (1912) FULLTEXT REVIEW 002; Straker (1904/1920) FULLTEXT REVIEW 003; Withers (1916) FULLTEXT REVIEW 005; Gibson (1907) FULLTEXT REVIEW 004; Henderson (1922) FULLTEXT REVIEW 006; önceki karşılaştırmalı sentezler.  
**İnceleme sınırı:** Selden ve Straker kayıtları arşivlenmiş HTML'nin tüm bölümlerinin incelendiğini bildirir. Gibson ilk-geçiş iddia kodlamasıdır. Henderson yapılandırılmış kısmi/ilk-geçiş taramadır. Withers ilk-geçiş eleştirel taramadır; satır satır akademik inceleme değildir. Bu not, özgün kitapların bu oturumda yeniden baştan sona okunduğu iddiasında bulunmaz.

## 1. Merkez soru

Bir varlıkta fiyat hareketi görünür hale gelmeden önce hangi piyasa koşulları, beklentiler, pozisyonlar veya akışlar değişiyor olabilir? Bu değişimlerden hangileri kamuya açık veride doğrudan gözlenebilir; hangileri yalnızca zayıf proxy; hangileri gizli/latent kalır? Bir hareketin devam, hızlanma, yorulma veya tersine dönüşe gitmesi için mekanizma zincirinin hangi halkası güçlenmeli, hangi halka zayıflarsa zincir başarısız olabilir?

Bu sorulara kaynaklar farklı seviyelerden katkı verir. Hiçbiri tek başına modern kripto piyasasında doğrulanmış bir nedensel model sunmaz.

## 2. Kaynakların birbirinden farklı ama tamamlayıcı açıklama seviyeleri

| Kaynak | Açıklama seviyesi | Güçlü katkı | Kör nokta / sınır |
|---|---|---|---|
| Henderson | Ekonomik marjinal fiyat oluşumu | Ortalama yerine marjinal koşul; diğer koşulların sabit olmadığı uyarısı | Modern emir defteri, gerçek işlem akışı veya kripto ölçümü sunmaz |
| Selden | Katılımcı beklentisi, pozisyon ve davranış | Kamu dikkati ile sermaye/pozisyon/gerçek emir akışını ayırır; zorunlu işlem ve pasif emilim | Psikolojik ve spekülatif evre anlatısı ampirik olarak kodlanmış değildir |
| Straker | Fonlama ve likidite ağı | Likiditenin konum, erişim, vade, teminat, güven ve aracılara bağlı olduğunu gösterir | Tarihsel İngiliz bankacılık ağı modern kripto altyapısına eşdeğer değildir |
| Withers | Aracılık, envanter ve talep kalitesi | Aracının envanter taşıması, teşvikler ve görünür piyasa faaliyeti ile nihai talep arasındaki ayrım | Honduras örneği seçilmiş vaka; temsilî oran veya kripto kanıtı değildir |
| Gibson | Rejim, piyasa genişliği ve evre anlatısı | Çoklu zaman ölçeği, varlık grubu ayrışması, olay öncesi kırılganlık | Evreler geriye dönük/yorumlayıcı olabilir; sabit döngü kanıtı yoktur |

**Önemli sonuç:** Bu kaynaklar aynı şeyi farklı kelimelerle tekrar etmiyor. Henderson fiyatın marjinal belirlenişini; Selden katılımcı ve pozisyon davranışını; Straker sistemin fonlama/likidite kapasitesini; Withers aracıların ve envanterin talep kalitesini; Gibson ise bunların rejim ve zaman içindeki görünümünü tartışıyor. Bunları tek bir “momentum nedeni”ne indirgemek kaynakların ayrımını yok eder.

## 3. Geçici mekanizma haritası: tek yönlü ve zorunlu sıra değildir

### A. Başlangıç koşulları ve kapasite
- Piyasa rejimi, BTC ve kohort koşulları, varlık arzı/float, işlem gördüğü venue'ler.
- Fonlama, teminat, spot/perpetual bağlantısı ve likidite sağlayıcıların kapasitesi.
- Venue, quote currency, stablecoin/fiat dönüşüm kanalları ve olası yoğunlaşma.

**Kaynak köprüsü:** Straker'ın likidite ağında paranın nerede bulunduğu ve kimin erişebildiği önemlidir; Withers'ın aracılık anlatısında finansal aracının envanter ve fonlama kapasitesi görünür piyasa talebinden ayrılabilir; Gibson koşulların rejime göre değiştiğini vurgular.

**Gözlem durumu:** Venue bazlı spread/depth, funding/OI ve bazı arz/akış verileri kısmen gözlenebilir. Market-maker bilançosu, özel fonlama limiti, gerçek beneficial ownership ve gizli envanter çoğunlukla latent kalır.

### B. Beklenti, bilgi ve dikkat
- Haber/olay, belirsizlik ve önceden fiyatlanma.
- Kamu ilgisi, sosyal görünürlük ve beklentilerin dağılımı.
- Katılımcının mevcut pozisyonu nedeniyle aynı haberi farklı yorumlaması.

**Kaynak köprüsü:** Selden haber başlığının yönünden ziyade beklentiye göre sürprizi, pozisyonun yorumu bozmasını ve kamu yorumunun sermaye etkisiyle aynı olmadığını ayırır. Straker finansal haberin birden çok piyasa göstergesiyle birlikte okunmasını; yayınlanmış fiyatın yürütülebilir fiyat olmayabileceğini söyler. Withers itibar ve tanıtımın zayıf güvenlik incelemesini örtebileceği örnekler verir.

**Gözlem durumu:** Yayın ve ilk erişim zamanları, sosyal metrikler ve fiyat/akış öncesi-sonrası gözlenebilir. Gerçek beklenti dağılımı, özel bilgi ve bilginin kimin tarafından ne zaman fiyatlandığı tam gözlenemez.

### C. Katılım ve emir/sermaye akışı
- Yeni katılımcıların gelişi veya mevcut pozisyonların büyümesi/kapanması.
- Agresif alış/satış, pasif emirler, short covering ve zorunlu tasfiye.
- Venue ve işlem boyutu yoğunlaşması; spot ile türev akışının ayrımı.

**Kaynak köprüsü:** Selden kişi sayısı ile etkin sermaye ve marjinal etkiyi ayırır; kısa kapama ve zorunlu satışın geri besleme yaratabileceğini söyler. Henderson marjinal alıcı/satıcıyı ortalama kanaatten ayırır. Withers görünür işlem hacminin bağımsız nihai talebi temsil etmeyebileceğini gösterir.

**Gözlem durumu:** Trade prints, aggressor side mevcutsa yönlü notional, trade count, venue payı, OI/funding ve liquidation feed kısmen ölçülebilir. Benzersiz ekonomik katılımcı sayısı, nihai faydalanıcı, bağımsız talep ve tüm OTC/venue içi akışlar kamu verisinden genellikle belirlenemez.

### D. Fiyat oluşumu ve likidite tepkisi
- Agresif akışın karşısında bulunan yürütülebilir derinlik.
- Spread, emir defteri tüketimi, replenishment, iptal ve fiyat etkisi.
- Aynı büyüklükteki akışın farklı derinlik/rejimlerde farklı fiyat hareketi yaratması.

**Kaynak köprüsü:** Henderson marjinal koşulları; Selden pasif ölçek emirlerinin agresif akışı emmesini ve emirlerin geri çekilmesiyle hassasiyetin değişmesini; Straker görüntülenen/defterde kayıtlı varlık ile stres altında nakde çevrilebilir likidite ayrımını destekler. Modern mikro yapı literatürünün Selden incelemesinde özetlenen OFI-depth bulgusu ölçülebilir köprü önerir; ancak ABD hisse senedi bulgusu kripto katsayısı veya eşiği değildir.

**Gözlem durumu:** L2/L3 kalitesi ve örnekleme sıklığına bağlı olarak spread, depth, order-flow imbalance, cancellation/addition, replenishment ve standart notional için tahmini yürütme maliyeti gözlenebilir. Gizli emir, gelecekteki likidite, özel envanter ve gerçek stres kapasitesi tam gözlenemez.

### E. Geri besleme ve hareketin evrimi
- Fiyat artışı dikkat ve yeni katılımı artırabilir.
- Fiyat/teminat değişimi pozisyonu, funding'i ve zorunlu tasfiyeyi etkileyebilir.
- Hareketin devamı daha geniş katılıma mı, yoksa az sayıda akış/venue'ye bağımlılığa mı dayanıyor?
- Fiyat ilerlemeye devam ederken akış verimliliği veya likidite dayanıklılığı bozulabilir.

**Kaynak köprüsü:** Selden boom/panic geri beslemesini ve alıcı yokluğunun etkisini; Gibson katılım evrelerini ve önceden var olan kırılganlığın olaya verilen tepkiyi koşullandırmasını; Straker fonlama ve piyasa likiditesinin birbirini güçlendirmesini anlatır. Gibson/Selden evre anlatıları ölçülmüş evrensel sıra değil, aday durum geçişleridir.

**Gözlem durumu:** Çoklu pencere getiri, hacim, breadth, spread/depth, funding/OI ve likidite toparlanması ölçülebilir. Dikkat, bağımsız katılım ve pozisyon sahipliği için proxy kalitesi ayrıca değerlendirilmelidir.

## 4. “Önce ne değişir?” sorusunun dürüst cevabı

Şu an kaynaklardan hareketle tek bir evrensel öncelik sırası verilemez. Olası başlangıç yolları birbirinden farklıdır:

1. **Bilgi/olay önce:** Haber veya beklenti değişimi önce gelir; akış ve fiyat daha sonra tepki verir.
2. **Pozisyon/fonlama önce:** Kaldıraç, fonlama veya pozisyon sıkışması fiyat hareketini başlatan akışa dönüşebilir; görünür haber sonradan gelebilir.
3. **Likidite önce:** Emir defteri derinliği çekilir veya yenilenmesi yavaşlar; görece küçük akış daha büyük fiyat etkisi yaratır.
4. **Dikkat/katılım önce:** Sosyal veya arama dikkati artar; fakat bu, yönlü işlem veya sürdürülebilir talep demek değildir.
5. **Arz/venue koşulu önce:** Listeleme, token arzı, unlock, quote/settlement veya venue erişimi değişir.
6. **Ortak dış şok önce:** BTC, makro veya sektör kaynaklı şok birçok varlıkta aynı anda görünür; tek varlık içi açıklama yetersiz kalır.

Bunlar doğrulanmış sıralamalar değil, birbirine rakip başlangıç hipotezleridir. Bir vaka analizi bu yolları açık tutmalı ve zaman damgalarını aynı UTC ekseninde karşılaştırmalıdır.

## 5. Zincir nerede kırılabilir? Başarısızlık ve alternatif açıklama matrisi

| Gözlenen durum | Olası mekanizma | Rakip açıklama / kırılma | Ayırmak için gereken veri |
|---|---|---|---|
| Sosyal dikkat artıyor, fiyat ilerlemiyor | Dikkat henüz işleme dönüşmüyor | Bot/repost, haber sonrası gecikme, yanlış platform kapsamı | Platform kalite işaretleri, trade flow, zaman sırası |
| Hacim artıyor, fiyat etkisi zayıf | Pasif absorpsiyon veya derin karşı taraf | Wash/incentive activity, çoklu işlem bölünmesi, veri/venue eksikliği | Trade side, L2, venue yoğunlaşması, bağımsızlık göstergeleri |
| Küçük akışla sert fiyat hareketi | Yürütülebilir derinlik sığ veya çekiliyor | Tek venue fiyat hatası, stale quote, düşük likiditeli parite | Senkron venue fiyatları, order book, gerçekleşen slippage |
| OI/funding yükseliyor | Pozisyon ve kaldıraç artışı | Yön bilinmiyor; hedge veya iki taraflı pozisyon artışı olabilir | Spot/perp ayrımı, basis, liquidation, yönlü trade akışı |
| Fiyat yükseliyor, breadth zayıflıyor | Hareket dar bir gruba/venue'ye yoğunlaşıyor | Kohort üyeliği/survivorship hatası, sektör rotasyonu | Point-in-time universe, eşzamanlı peer verisi |
| Fiyat yükselirken flow-per-price-progress kötüleşiyor | Akışın marjinal etkisi azalıyor veya absorpsiyon artıyor | Volatilite rejimi, örnekleme, trade classification hatası | L2, aggressor flow, impact ve replenishment |
| Haber sonrası büyük hareket | Haber katalizör olabilir | Önceden fiyatlanma, ortak şok, önceden birikmiş kırılganlık | Haber öncesi dondurulmuş durum, beklenti baseline'ı, kontrol varlıkları |
| Spread/depth bozuluyor | Likidite sağlayıcı kapasitesi düşüyor | Normal volatilite, geçici quote yenileme, veri gecikmesi | Daha sık L2, gerçekleşen işlem maliyeti, toparlanma süresi |

Her satırda en az dört açıklama sınıfı korunmalıdır: ters nedensellik, ortak neden, ölçüm/proxy hatası, örneklem/seçilim yanlılığı. Bir açıklamanın makul görünmesi onu doğru yapmaz.

## 6. Erken hareket ile hareketin zayıflamasını aynı çerçevede ele almak

Kullanıcının hareket algısı yaklaşımını kavramsal olarak üç ayrı katmana ayırıyoruz:

- **Durum tespiti:** Şu anda fiyat, akış, katılım ve likidite koşulları nasıl?
- **Olasılık tahmini:** Bu durumdan sonra devam, hızlanma, yataylaşma veya tersine dönüş olasılıkları nedir?
- **Karar/uygulama:** Bir strateji bu olasılıkları maliyet ve risk sınırlarıyla nasıl kullanır?

Bu katmanlar birbirine karıştırılmamalıdır. Bir durumun “zayıflaması” fiyatın mutlaka düşmesi değildir. Örneğin fiyat yükselmeye devam ederken:
- agresif akışın birim fiyat ilerlemesine katkısı azalabilir;
- venue/breadth yayılımı daralabilir;
- derinlik yenilenmesi yavaşlayabilir;
- hareket artan ölçüde tek venue veya türev pozisyonlarına bağımlı hale gelebilir.

Bunlar olası erken uyarı adaylarıdır; tek tek ve birlikte hangi koşullarda değer taşıdıkları henüz doğrulanmış değildir. Çıkış sonrası yeni hareket algısı ile yeniden giriş de ayrı bir durum geçişidir; mevcut pozisyonun devamı gibi kodlanmamalıdır. Bu not herhangi bir yüzde eşiği, satış kuralı veya otomatik yeniden giriş kuralı tanımlamaz.

## 7. Araştırma nesnesi: durumlar değil, durum geçişleri

Önerilen ontoloji (henüz doktrin değil):

- **S0 — Arka plan koşulu:** olağan rejim, arz, venue ve fonlama yapısı.
- **S1 — Kırılganlık/kapasite değişimi:** derinlik, spread, funding, yoğunlaşma veya arz yapısında değişim.
- **S2 — Aktivasyon:** bilgi, dikkat, pozisyon veya yönlü akışta ölçülebilir değişim.
- **S3 — İlk fiyat tepkisi:** akış ve likidite etkileşimi fiyatı hareket ettirir.
- **S4 — Genişleme:** fiyat hareketi katılım, venue veya varlık breadth'i ile yayılır.
- **S5 — Hızlanma/geri besleme:** fiyat, dikkat, pozisyon ve akış birbirini güçlendirebilir.
- **S6 — Daralma/yorulma:** fiyat ilerlerken katılım, akış verimliliği veya likidite dayanıklılığı zayıflayabilir.
- **S7 — Çözülme:** devam, yataylaşma, sert tersine dönüş veya başarısız aktivasyon.
- **S8 — Yeniden aktivasyon:** önceki pozisyon/olaydan bağımsız yeni hareket kanıtı.

Bir varlık S0'dan S2'ye geçmeden doğrudan S3'e sıçrayabilir; bazı durumlar gözlenemeyebilir; S6 her zaman S7 tersine dönüşüne gitmez. Durum etiketleri yalnızca sonuç bilgisi kullanılmadan tanımlanabilirse ve bağımsız değerlendiricilerce tutarlı uygulanabilirse anlamlıdır. Bu nedenle S0–S8 şu anda sözlük taslağıdır, etiketleme standardı değildir.

## 8. Kanıt sınıflandırması

### Kaynakların doğrudan desteklediği tarihsel bulgular
- Selden, kamu yorumu/katılımcı sayısı ile etkin sermaye, pozisyon ve işlem davranışını ayırır; pasif emirlerin agresif akışı emebileceğini ve likidite çekilmesinin fiyat hassasiyetini değiştirebileceğini tartışır.
- Straker, likiditeyi kurumlar, fonların konumu, vade, teminat ve güvene bağlı bir ağ olarak inceler; yüksek işlem/clearing aktivitesinin yürütülebilir likiditeyle aynı olmadığını gösterir.
- Withers, aracının envanter taşımasının ve teşviklerinin görünür talep kalitesini bozabileceği tarihsel örnekler sunar; seçilmiş Honduras vakası temsilî değildir.
- Henderson, marjinal koşulların ortalamalarca gizlenebileceğini ve gözlenen fiyat değişiminin tek başına talep eğrisi kaymasını ispatlamadığını savunur.
- Gibson, çoklu zaman ölçeği, piyasa genişliği ve önceden var olan kırılganlık bağlamını vurgular; sabit periyodik döngüyü kanıtlamaz.

### Araştırma hipotezleri
- Hareketten önce likidite kapasitesi, fonlama/pozisyon, beklenti/dikkat veya arz/venue koşullarından biri ya da birkaçı değişebilir.
- Fiyatın aynı büyüklükteki akışa tepkisi derinlik, spread ve rejime göre değişebilir.
- Fiyat ilerlerken hareketin katılım/akış/likidite kalitesi bozulabilir.
- Birden fazla başlangıç yolu ve farklı durum geçiş sıraları bulunabilir.

### Henüz doğrulanmamış / veri eksikliği
- Hangi başlangıç yolunun kripto spot piyasasında daha sık veya daha erken olduğu.
- S0–S8 durumlarının güvenilir, sonuçtan bağımsız ölçümü.
- Herhangi bir özelliğin belirli zaman ufkunda devam/tersine dönüş tahmin gücü.
- Aracılı ve bağımsız talebin kamu verisinden ayrıştırılabilirliği.
- Herhangi bir eşik, ağırlık, skor veya kârlı karar kuralı.

## 9. Açık sorulara ek bağlantılar

- **Q-027 — Başlangıç yolu heterojenliği:** Bilgi, pozisyon/fonlama, likidite, dikkat, arz/venue veya ortak piyasa şokundan hangisi hangi rejim ve varlık sınıfında önce değişiyor?
- **Q-028 — Geçiş sırası kararlılığı:** S0–S8 aday durumları arasında geçiş sırası varlık, venue, zaman ölçeği ve rejime göre ne ölçüde değişiyor?
- **Q-029 — Fiyat ilerlemesi/akış verimliliği ayrışması:** Fiyat yükselirken flow-per-price-progress, breadth, depth replenishment ve venue yayılımındaki bozulma hangi koşullarda devam/başarısızlık/tersine dönüşü ayırıyor?
- **Q-030 — Görünür hacmin kalitesi:** Hacmin ne kadarı bağımsız venue katılımı, ne kadarı aracı envanteri, ortak market-maker/arb veya teşvik kaynaklı akışla uyumlu; kamu verisi hangi noktada ayrım yapamaz?
- **Q-031 — Gizli kapasite ve gözlenebilir proxy:** Market-maker fonlama/teminat/özel envanter gibi latent koşullar için hangi proxy'ler yararlı, hangi durumlarda proxy'ler yanlış güven üretir?

Q-001–Q-026 açık kalır. Q-027–Q-031 bunları kapatmaz; araştırma alanını genişletir.

## 10. Sonraki araştırma sırası

1. Bu mekanizma haritasını Selden–Straker–Withers iddialarıyla kaynak bazında çapraz kontrol etmek; özellikle doğrudan metin iddiası ile modern kripto çevirisini ayrı tutmak.
2. Gibson'ın evre anlatısını S0–S8 taslağına karşı eleştirel biçimde eşlemek; hangi etiketlerin geriye dönük anlatı riski taşıdığını işaretlemek.
3. Q-027–Q-031 için görevleri Provenance, Behavioral, Market Structure, News ve Independent Review rollerine bölmek.
4. Bir sonraki bilgi paketinde kaynak iddiası, karşı açıklama, gözlenebilir alan, latent alan, falsification ve veri hakkı gereksinimini birlikte vermek.
5. Kavramsal arşiv ve doktrin olgunlaşmadan test/backtest başlatmamak. Veri hakları ve ham veri kalite kapıları ayrıca korunur.

**Sınır:** Bu belge yeni bir sinyal, alım-satım stratejisi, yüzde eşiği, ağırlıklı skor veya kârlılık iddiası değildir. OKX CryptoScalp Pro projesine hiçbir kod, parametre veya entegrasyon değişikliği önermez.
