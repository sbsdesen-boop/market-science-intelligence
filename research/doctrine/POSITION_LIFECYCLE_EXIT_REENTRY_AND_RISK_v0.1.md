# Momentum Radar — Hareketi izleme, pozisyondan çıkış ve yeniden giriş ilkesi
**Kayıt tarihi:** 2026-12-09  
**Durum:** Kullanıcı tarafından açıklanan araştırma/strateji ilkesi; sayısal eşikler henüz kalibre edilmemiştir.

## 1. %20 kuralının doğru anlamı
UTC günlük kapanıştan kapanışa en az +20% şartı yalnızca tarihsel olay etiketleme ve geriye dönük vaka arşivleme kriteridir. Erken hareket algılama, pozisyona giriş, pozisyondan çıkış veya yeniden giriş için zorunlu bir eşik değildir.

+1%, +2.33%, +9.72% gibi daha küçük fiyat hareketleri de gözlem ve davranış analizi için anlamlı olabilir. Bu değerler otomatik sinyal eşiği değildir.

## 2. Kullanıcının tarif ettiği pozisyon döngüsü
Araştırılacak yaklaşım tek seferlik al-tut değil, fiyat davranışı değiştikçe pozisyonu yönetme döngüsüdür:
1. Erken hareket davranışı gözlemlenir; uygun koşullarda pozisyon açılması değerlendirilir.
2. Açık pozisyonda düşüş/zayıflama emareleri görülürse pozisyondan çıkış (satış) değerlendirilir.
3. Satıştan sonra varlık izlenmeye devam edilir; izleme sonlandırılmaz.
4. Fiyat davranışında yeniden artış/hareket belirtileri oluşursa yeniden giriş değerlendirilir.
5. Bu döngü yeni davranış değişimleri oldukça tekrar edebilir.

## 3. Yüzdeli örnek — eşik değil, senaryo
Kullanıcının verdiği örnek: hareket yaklaşık +9.72% seviyesindeyken zayıflama/düşüş emareleri ortaya çıkarsa pozisyon satılarak kapatılır; fiyat yaklaşık +2.33% seviyesine kadar geri çekildiğinde yeniden artış davranışı gözlenirse tekrar giriş değerlendirilir.

Bu anlatım örnek bir fiyat yolu ve karar mantığıdır. +9.72% zorunlu satış seviyesi, +2.33% zorunlu yeniden alım seviyesi değildir. Önceki konuşmada geçen +2.11% örneği de aynı şekilde örnek senaryodur; iki değer arasında sabit bir eşik kararı verilmemiştir. Yüzdelerin hangi referans fiyata göre hesaplandığı ve hareketin hangi zaman penceresinde ölçüldüğü ayrıca tanımlanmalıdır.

## 4. Zarar kes / risk sınırı
Kullanıcı zarar kes konusunda yaklaşık 1.5% gibi bir değer de gündeme getirmiştir. Bu değer şimdilik **öneri/araştırılacak parametre** olarak kaydedilir; onaylanmış veya test edilmiş sabit stop kuralı değildir.

Açık kalan tanımlar:
- 1.5% fiyatın pozisyon giriş fiyatına göre aleyhte hareketi mi?
- Yoksa toplam sermayenin/pozisyon risk bütçesinin 1.5%'i mi?
- Stop tetiklemesi kapanışta mı, gün içi fiyatla mı, yoksa emir defteri/likidite koşuluyla mı?
- Komisyon, spread, slippage, gap ve kısmi gerçekleşme nasıl hesaba katılacak?
- Stop sonrası yeniden giriş hangi bağımsız koşullarla mümkün olacak?

Bu ayrıntılar netleşmeden 1.5% kodlanmayacak, canlı işlem kuralına dönüştürülmeyecek ve performans iddiası yapılmayacaktır.

## 5. Araştırma ve doğrulama gereksinimleri
- Fiyat davranışı ve düşüş/zayıflama emareleri ölçülebilir, önceden tanımlanmış değişkenlere çevrilmelidir.
- Çıkış ve yeniden giriş olayları ayrı ayrı etiketlenmelidir.
- Ücret/slippage dahil net sonuç; MFE, MAE, maksimum geri çekilme, yeniden giriş gecikmesi ve kaçırılan devam hareketi ölçülmelidir.
- Başarılı örneklerin yanında erken satış, geç satış, yanlış yeniden giriş ve yeniden giriş sonrası başarısızlık örnekleri de test edilmelidir.
- Eşikler eğitim örnekleminde seçilip bağımsız test döneminde değerlendirilmelidir; geleceği görme ve aşırı uyum engellenmelidir.
- +20% tarihsel vaka etiketi ile bu pozisyon yönetim yaklaşımı ayrı veri alanları ve ayrı amaçlar olarak tutulmalıdır.

## 6. Proje sınırı
Bu ilke Momentum Radar araştırmasına aittir. OKX CryptoScalp Pro kodu, parametreleri, logları ve testleri değiştirilmez; otomatik entegrasyon yapılmaz.

**Kanıt durumu:** Kullanıcı niyeti/strateji ilkesi olarak doğrulanmıştır. Sayısal parametrelerin etkinliği, kârlılığı ve genellenebilirliği henüz test edilmemiştir.

## 7. Sermayenin coinler arasında dinamik taşınması
Kullanıcının eklediği temel amaç: sermaye tek bir coinde bekletilmez. İzlenen evrende erken güçlenme davranışı gösteren varlıklar araştırılır; açık pozisyon zayıflama/düşüş emareleri verdiğinde çıkış değerlendirilir ve sermaye, başka bir coinde daha güçlü ve devam eden hareket kanıtı varsa oraya aktarılabilir. Çıkılan coin izlenmeye devam eder; yeniden güçlenme emaresi gösterirse tekrar giriş değerlendirilebilir.

Bu, “her an mutlaka pozisyonda ol” kuralı değildir. Nakit/rezervde beklemek de geçerli bir durumdur. İki coin arasında geçiş, aynı zaman damgasında bilinen bilgiyle ve gerçekçi emir gerçekleşme sırasıyla simüle edilmelidir; gelecekteki en iyi performans gösteren coini geriye dönük seçmek yasaktır.

Araştırmada ölçülecekler:
- hareketin ilk algılanma zamanı ve gecikmesi;
- aynı anda birden fazla aday olduğunda seçim kuralı ve sıralama;
- çıkıştan sonraki nakitte kalma süresi ve alternatif coine geçiş gecikmesi;
- çıkılan coinde kaçırılan devam hareketi ve yeniden giriş başarısı;
- işlem başına ve portföy düzeyinde net getiri, devir hızı, ücret/slippage yükü ve maksimum düşüş;
- eşzamanlı pozisyon, likidite, minimum emir büyüklüğü ve kullanılabilir bakiye kısıtları.

Başka bir coine geçişin daha iyi sonuç vereceği henüz kanıtlanmış değildir; bu, karşılaştırmalı test hipotezidir.

## 8. Sermaye tahsisi ve bileşik getiri örneği
Kullanıcının tarif ettiği örnek sermaye dağılımı:
- Her işlem öncesi toplam kullanılabilir sermayenin %99.5'i alım için ayrılır.
- %0.5'i bakiye/komisyon rezervi olarak tutulur.
- Kullanıcının örneğinde alış ve satış komisyonları ayrı ayrı %0.2 varsayılmıştır.
- İşlemden sonra oluşan toplam net sermayenin sonraki işlemde yeniden %99.5'i alıma ayrılır; kalan %0.5 rezervde kalır. Böylece bileşik büyüme hedeflenir.

**100 USDT üzerinden, açık varsayımlı örnek:**
- Alıma ayrılan: 99.50 USDT; rezerv: 0.50 USDT.
- Fiyatın alım tutarı üzerinde %7 yükseldiği varsayılırsa satış öncesi pozisyon değeri: 106.465 USDT.
- Alış komisyonu: 99.50 × %0.2 = 0.199 USDT.
- Satış komisyonu: 106.465 × %0.2 = 0.21293 USDT.
- Komisyonların toplam portföyden ödendiği, alım tutarının 99.50 USDT olduğu ve diğer maliyetlerin sıfır olduğu basit varsayımda işlem sonu toplam sermaye: 106.55307 USDT. Net artış yaklaşık %6.5531 olur; 107 USDT yalnızca ücretler ve diğer sürtünmeler yok sayıldığında yuvarlatılmış brüt yaklaşımdır.
- Sonraki işlem için %99.5 alım tahsisi yaklaşık 106.0203 USDT; %0.5 rezerv yaklaşık 0.5328 USDT olur.

Bu örnek; spread, slippage, fiyat kayması, kısmi dolum, minimum emir büyüklüğü, vergi ve komisyonun hangi varlıkta tahsil edildiğini içermeyen matematiksel örnektir. Gerçek borsa ücret tarifesi doğrulanmadan %0.2 + %0.2 canlı ücret varsayımı kabul edilmeyecektir. %0.5 rezervin her koşulda tüm ücretleri karşılayacağı da garanti değildir.

## 9. Toplam sermayenin %1.5'i zarar bütçesi
Kullanıcının son açıklaması doğrultusunda yaklaşık %1.5 zarar kes ilkesi, **coin fiyatının girişten %1.5 düşmesi** şeklinde değil, **toplam portföy sermayesinin en fazla %1.5'inin tek işlemde risk bütçesi olarak kaybedilmesi** şeklinde kaydedilir.

Bu bir pozisyon büyüklüğü/risk bütçesi ilkesidir; tek başına stop fiyatının nerede olacağını söylemez. Pozisyon büyüklüğü, seçilen ve test edilen stop mesafesi, ücret, spread ve beklenen slippage dikkate alınarak hesaplanmalıdır. Örneğin stop mesafesi genişse pozisyon küçülmeli; dar ise pozisyon büyüyebilir, ancak likidite ve diğer portföy risk limitleri ayrıca uygulanmalıdır.

%1.5 değeri şimdilik kullanıcının önerdiği araştırma parametresidir; test edilip onaylanmış güvenli kayıp limiti veya kârlılık garantisi değildir. Stop tetikleme yöntemi (intrabar/kapanış), gap ve hızlı piyasada aşım, ücretlerin risk bütçesine dahil edilmesi, aynı anda açık pozisyonlar ve korelasyonlu coinlerin toplam riski ayrıca spesifiye edilmelidir. %1.5 portföy riski birden fazla eşzamanlı pozisyon için her pozisyona ayrı ayrı uygulanarak toplam riskin kontrolsüz büyümesine izin vermez; portföy toplam risk tavanı ayrıca tanımlanmalıdır.

## 10. Kanıt durumu ve uygulama sınırı
- Dinamik coin rotasyonu, zayıflamada çıkış, yeniden güçlenmede tekrar giriş ve bileşik sermaye tahsisi: **KULLANICI TARAFINDAN TANIMLANAN ARAŞTIRMA AMACI**.
- %99.5 alım / %0.5 rezerv ve %0.2 alış + %0.2 satış: **ÖRNEK PARAMETRELER**; ücret ve yürütme koşulları borsada doğrulanmadı.
- %7 fiyat artışı örneği: **HESAPLAMA SENARYOSU**, sabit kâr alma hedefi değil.
- Toplam sermayenin %1.5'i risk bütçesi: **KULLANICI AÇIKLAMASIYLA NETLEŞEN, HENÜZ TEST EDİLMEMİŞ PARAMETRE**.
- Bu yaklaşımın net kârlılığı, başka coinlere rotasyonun faydası ve optimal eşikleri henüz kanıtlanmış değildir.
- Herhangi bir otomatik emir, canlı bot veya OKX CryptoScalp Pro entegrasyonu bu kayıtla yetkilendirilmiş değildir.

## 11. Başlangıç dönemi: tek açık pozisyon ve ajanlar arası fırsat takibi
Kullanıcı başlangıçta **aynı anda yalnızca tek açık pozisyon** taşımak istediğini açıkça belirtti. Bu yaklaşım uzun bir başlangıç dönemi boyunca korunacaktır; çoklu pozisyon, portföyü aynı anda birden fazla coine bölme veya paralel alım yapılmayacaktır.

Ajanların araştırma ve izleme görevleri paralel yürüyebilir; ancak bu, paralel pozisyon açılması anlamına gelmez:
- Birincil izleme/pozisyon ajanı mevcut tek pozisyonun gücünü, zayıflamasını ve çıkış riskini takip eder.
- Diğer araştırma ajanları pozisyon açıkken piyasa evrenini tarar; daha erken/güçlü hareket ihtimali olan alternatif coinleri bağımsız kanıtlarla tespit edip aday olarak raporlar.
- Alternatif aday bulunması tek başına mevcut pozisyondan çıkış veya yeni coine giriş emri değildir.
- Sermaye rotasyonu ancak mevcut pozisyon için çıkış kararı/olayı tamamlandıktan sonra ve alternatif adayın koşulları o anda hâlâ geçerliyse değerlendirilir.
- Geçiş sırasında nakitte kalmak mümkündür. Eski coin de izlenmeye devam eder ve yeniden güçlenirse tek pozisyon olarak tekrar seçilebilir.
- Ajanlar aynı veriyi ve aynı zaman kesitini kullanmalı; görev sahipliği, veri zamanı, kanıt, güven düzeyi ve öneri gerekçesi ortak kayıt şemasına yazılmalıdır. Çelişen ajan görüşleri silinmemeli, bağımsız doğrulamaya gönderilmelidir.

Bu tasarımın amacı, tek pozisyon disiplinini korurken fırsat keşfini hızlandırmaktır. Ajanların gerçekten paralel ve güvenilir çalıştığı henüz doğrulanmış değildir; ajan altyapısı, görev kuyruğu, gecikme, hata ve çakışma testleri ayrıca tamamlanmalıdır.

## 12. Geniş doktrin sentezi için plan ve kaynak bekleme
Kullanıcı, yaklaşık **21 saatlik süre dolduktan sonra** kitap arşivini paylaşacağını ve bu kaynak haznesinin araştırmada kullanılmasını istediğini belirtti. Bu süre ifadesinin başlangıç referansı bu kayıtta ayrıca tanımlanmamıştır; bu nedenle kesin takvim zamanı türetilmemiştir.

Kitap arşivi erişilebilir olduğunda:
1. Dosya envanteri, kaynak kimliği, baskı/edisyon ve metin çıkarım kalitesi denetlenecek.
2. Kitapların tamamının okunduğu iddia edilmeyecek; gerçekten incelenen bölüm ve sayfalar kaydedilecek.
3. İki Claude kaynaklı doktrin ayrı ayrı sürüm ve kaynak olarak incelenecek; mevcut metinler görülmeden içerikleri varsayılmayacak.
4. Kitaplardan, iki doktrinden ve Momentum Radar'ın doğrulanmış araştırma bulgularından gelen iddialar birbirinden ayrılacak.
5. Matematik, fizik, kimya, psikoloji, piyasa mikro yapısı, haber ve sosyal medya fikirleri ölçülebilir ve yanlışlanabilir hipotezlere dönüştürülecek.
6. Birleştirilmiş daha gelişmiş doktrin, kaynak matrisi, kanıt seviyesi, karşı kanıt, başarısız örnek ve test planı içerecek; benzetmeler bilimsel kanıt yerine geçirilmeyecek.
7. Ancak bağımsız tarihsel test, maliyet sonrası simülasyon ve ileri dönem doğrulaması yeterli sonuç verirse kontrollü finansal uygulama aşaması değerlendirilecek.

**Sınır:** Bu plan kâr garantisi veya belirli tarihte canlı işlem başlangıcı değildir. Önce kanıt, sonra kontrollü uygulama. OKX CryptoScalp Pro ayrı kalır.

## 13. Kurucu düzeltmesi — kitaplar ve doktrinler yeni bir doktrin üretmek için kaynak havuzudur
Kullanıcının açık düzeltmesi: Kitap arşivi ve Claude tarafından hazırlanmış iki doktrin, mevcut fikirleri yalnızca kontrol etmek veya başkalarının ne yaptığını anlatmak için verilmiyor. Amaç; bu kaynaklardaki bilgi, kavram, yöntem ve ilişkileri Momentum Radar'ın özgün araştırma hedefiyle birleştirerek **yepyeni, gelişmiş ve kullanıcıya ait bir doktrin ortaya çıkarmaktır.**

Bu nedenle gelecekteki kaynak çalışmasının çıktısı salt özet, literatür incelemesi veya kaynaklar arası benzerlik listesi olmayacaktır. Kaynaklar fikir üretiminde ve model kurmada etkin biçimde kullanılacak:
- Kitaplardan ve iki doktrinden yeni mekanizmalar, kavramsal araçlar, ilişkiler ve açıklayıcı modeller türetilecek.
- Farklı disiplinlerdeki kavramlar (matematik, fizik, kimya, psikoloji, davranış bilimi, piyasa mikro yapısı, haber ve sosyal dikkat) ortak bir özgün sistem mimarisinde sentezlenecek.
- Her yeni kavramın Momentum Radar'da hangi gözlemlenebilir değişkene, ilişkiye, zaman ölçeğine veya karar problemine karşılık geldiği tasarlanacak.
- Kaynakta doğrudan bulunmayan ama kaynaklardan hareketle geliştirilen özgün fikirler ayrıca işaretlenecek; bunlar kullanıcıya ait yeni model/hipotez tasarımları olarak yazılacak.
- Nihai doktrin, yalnızca mevcut göstergelerin yeniden adlandırılması olmayacak; erken hareket algılama, güç/zayıflık değişimi, tek pozisyonla coin rotasyonu, çıkış ve yeniden giriş, sermaye bileşimi ve risk yönetimini tek bir tutarlı çerçevede açıklayan yeni bir sistem kurmayı hedefleyecek.

Kanıt disiplini, yaratıcı sentezi durdurmak için değil, ortaya çıkan doktrinin hangi parçalarının kaynak bilgisi, hangilerinin yeni tasarım, hangilerinin test edilmiş mekanizma olduğunu açıkça göstermek için kullanılacaktır. Araştırma sırasında kullanıcının amacı başkalarının stratejilerini taklit etmek değil; bilgi ışığında özgün bir yaklaşım geliştirmektir.

**Konuşma çalışma kuralı:** Her yeni Momentum Radar yanıtından önce erişilebilir GitHub proje kayıtları ve güncel devam notları kontrol edilerek konuşulacak; güncel kayıtta bulunmayan eski varsayımlar kesin bilgi gibi tekrarlanmayacaktır.
