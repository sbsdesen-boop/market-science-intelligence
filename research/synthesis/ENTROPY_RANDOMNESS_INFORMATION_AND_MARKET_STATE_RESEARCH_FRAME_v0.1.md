# Momentum Radar — Entropi, Rastlantı, Bilgi ve Piyasa Durumu: Kavramsal Araştırma Çerçevesi v0.1

**Tarih:** 2026-12-10  
**Durum:** Kaynak temelli kavramsal araştırma çerçevesi. Kripto verisi üzerinde hesaplama, test veya sinyal doğrulaması yapılmamıştır.  
**Bağlantılı kayıtlar:** Q-002, Q-003, Q-005, Q-034, Q-035, Q-036; Gibson–S0/S8 çerçevesi; FPP3 Chapter 4 sentezi; Doctrine Notebook D-CAND-11.  
**Araştırma sınırı:** Bu belge entropiyi tek bir piyasa göstergesine indirgemez; farklı matematiksel nesneleri ve ölçüm seçimlerini ayrı tutar.

## 1. Merkez soru

Piyasa hareketlerini anlamaya çalışırken “rastlantı”, “belirsizlik”, “düzensizlik”, “karmaşıklık”, “öngörülemezlik” ve “entropi” kelimelerini sıklıkla birbirinin yerine kullanma riski vardır. Oysa bunlar aynı kavram değildir.

Momentum Radar'ın araştırma sorusu şudur:

**Belirli bir piyasa verisi temsili, zaman ölçeği, örneklem ve rejim altında hangi tür belirsizlik ölçülebilir; bu ölçüm hangi bilgiyi verir, hangi bilgiyi vermez ve basit referans açıklamaların ötesinde ne zaman anlamlı olabilir?**

Bu soru, “entropi piyasayı açıklar mı?” biçimindeki tek ve aşırı geniş sorudan daha dar, ama araştırılabilir bir sorudur.

## 2. Kavram ayrımları

### 2.1 Termodinamik entropi ve bilgi kuramsal entropi

Termodinamikte entropi, fiziksel sistemin makroskopik durumları ve mikrodurumlarının istatistiksel tanımıyla ilişkilidir. Shannon'ın bilgi kuramındaki entropi ise tanımlanmış bir olasılık dağılımındaki mesaj/sembol belirsizliğini niceler.

İki alan arasında matematiksel ve tarihsel bağlantılar bulunur; fakat bir finansal zaman serisine Shannon entropisi uygulamak, doğrudan termodinamik bir piyasa yasasını ölçtüğümüz anlamına gelmez. “Piyasa entropisi” ifadesi kullanıldığında hangi entropi tanımının, hangi örnek uzayında hesaplandığı açıkça yazılmalıdır.

### 2.2 Rastlantı, model belirsizliği ve ölçüm eksikliği

Ayrı tutulması gereken en az dört durum vardır:

1. **Süreç rastlantısallığı:** Seçilen stokastik model içinde sonuçların olasılıksal değişkenliği.
2. **Model belirsizliği:** Süreci temsil etmek için seçilen modelin yanlış veya eksik olabilmesi.
3. **Ölçüm/veri eksikliği:** Gerçek süreçteki bazı değişkenlerin gözlenememesi, gecikmeli veya hatalı ölçülmesi.
4. **Öngörü ufku ve ölçek sınırı:** Bir örüntünün kısa ufukta bilgi taşırken daha uzun ufukta kaybolması veya tersine dönmesi.

Bir hareketin “rastlantısal” görünmesi, arkasında mekanizma bulunmadığını kanıtlamaz. Ancak açıklanmamış olması da gizli bir düzenin mutlaka var olduğunu kanıtlamaz. “Rastlantı” ifadesi, hangi null model ve hangi gözlem sınırı altında kullanıldığı belirtilmeden nihai açıklama olarak kabul edilmemelidir.

## 3. Entropi ailesi: aynı isim altında farklı nesneler

| Ölçü | Temel nesne / soru | Piyasa verisinde olası kullanım | Tek başına söylemediği |
|---|---|---|---|
| Shannon entropisi | Ayrık sembol/sonuç dağılımının belirsizliği | Getiri işaretleri, volatilite sınıfları veya işlem akışı kategorilerinin dağılımı | Yön, büyüklük, nedensellik veya kârlılık |
| Koşullu entropi | Başka bilgi biliniyorken kalan belirsizlik | Önceki durum/özellik bilindiğinde sonraki sembolün belirsizliği | Koşulun nedensel etkisi veya kullanılabilir tahmin avantajı |
| Entropi oranı / entropy rate | Zaman dizisinin uzun dönem bilgi üretim/belirsizlik hızı | Sıralı getiriler veya aktivite dizilerinin zaman bağımlılığı | Her pencere ve rejimde aynı kalan tek sabit piyasa niteliği |
| Spektral entropi | Güç spektrumunun frekans bileşenleri arasındaki dağılımı | Belirli pencerede spektral enerjinin yoğunlaşma/yayılım yapısı | Gelecekteki fiyat yönü veya “düşük entropi = yükseliş” |
| Permutation entropy | Gecikmeli komşu gözlemlerin ordinal sıralama örüntülerinin dağılımı | Fiyat/getiri/volatilite sıralama yapısının çeşitliliği | Mutlak fiyat seviyesi, ekonomik mekanizma veya doğrudan işlem sinyali |
| Transfer entropy | Bir süreç geçmişinin, diğerinin geleceğine koşullu bilgi katkısı | BTC, piyasa breadth'i, hacim veya başka seriler arasındaki yönlü bilgi aktarımı adayları | Nedenselliğin tam kanıtı; ortak gizli nedenleri ve tahminci yanlılığını otomatik çözmez |

**Terminoloji uyarısı:** Transfer entropy, iki zaman serisi arasındaki koşullu bilgi aktarımını ölçen ayrı bir bilgi-kuramsal ölçüdür; onu tek seri entropisiyle eş anlamlı kullanmayacağız.

## 4. Shannon entropisinin asgari matematiksel çerçevesi

Ayrık bir sembol değişkeni (X) için:

\[
H(X)=-\sum_{i=1}^{k}p(x_i)\log p(x_i)
\]

Burada (p(x_i)), tanımlanmış örnek uzayındaki sembol olasılığıdır. Logaritmanın tabanı birimi belirler: taban 2 kullanılırsa bit.

Bu formülün yorumu, sembollerin nasıl tanımlandığına bağlıdır. Örneğin:
- Getiri işareti: negatif / sıfıra yakın / pozitif.
- Getiri büyüklüğü: önceden tanımlanmış volatilite veya quantile sınıfları.
- İşlem akışı: alıcı-agresör / satıcı-agresör / sınıflandırılamayan.
- Volatilite durumu: düşük / orta / yüksek gibi sabitlenmiş sınıflar.

Sınıf sınırları değişirse olasılık dağılımı ve entropi de değişir. Bu nedenle “BTC entropisi” gibi tek başına ifade edilen bir sonuç yeterli tanım değildir.

## 5. Spektral ve permutation entropy: ölçüm tasarımındaki kritik farklar

### 5.1 Spektral entropi

Spektral entropi tipik olarak normalize edilmiş spektral güç payları (p_j) üzerinden Shannon biçiminde hesaplanır:

\[
H_{spec}=-\sum_j p_j\log p_j
\]

Bazı uygulamalar bunu \(\log K\) ile normalize ederek 0–1 aralığına taşır. Ancak frekans bandı, pencereleme, detrending, örnekleme aralığı, spektral tahminci ve normalize etme yöntemi açıkça belirtilmelidir.

Spektral enerjinin birkaç frekans bileşeninde yoğunlaşması ile geniş bir banda yayılması farklı spektral dağılımlardır. Fakat bu farkın piyasa hareketinin yönü, devamı veya ekonomik değeriyle ilişkisi ayrıca gösterilmelidir.

### 5.2 Permutation entropy

Bandt–Pompe yaklaşımı, serinin mutlak değerlerinden ziyade gecikmeli komşu değerlerin sıralama örüntülerini kullanır. Gömme boyutu (embedding dimension), gecikme (delay), eşit değerlerin (ties) işlenmesi ve örneklem uzunluğu sonucu etkiler.

Bu yaklaşımın gürültü ve monoton dönüşümlere karşı bazı kullanışlı özellikleri literatürde tartışılmıştır; bu, her finansal seri ve kısa pencere için tahminin güvenilir olduğu anlamına gelmez. Özellikle kısa örneklemde olası ordinal desen sayısı hızla artar ve seyrek gözlem sorunu doğar.

## 6. Entropi tahmini neden zor olabilir?

Bir ölçüyü formüle etmek ile onu sonlu veriden güvenilir biçimde tahmin etmek farklı işlerdir.

Başlıca riskler:
- **Sonlu örneklem yanlılığı:** Nadir semboller gözlenmeyebilir; plug-in tahmincisi sistematik sapma gösterebilir.
- **Seyrek durum uzayı:** Sınıf/desen sayısı örneklem boyuna göre çok büyük olabilir.
- **Bağımlılık:** Zaman serisi gözlemleri bağımsız değilse IID varsayımıyla türetilmiş belirsizlik değerlendirmeleri geçersizleşebilir.
- **Rejim karışımı:** Bir pencerede birden fazla piyasa rejimi varsa tek sayı farklı süreçleri ortalamış olabilir.
- **Durağan olmama:** Dağılım zamanla değişiyorsa tek bir olasılık dağılımı varsayımı zayıflar.
- **Pencere seçimi:** Çok kısa pencere yüksek varyans; çok uzun pencere ise rejim değişimini gecikmeli veya bulanık gösterebilir.
- **Bin/sınıf tasarımı:** Sınıf sayısı ve sınırları sonucu değiştirebilir.
- **Ties, sıfır getiriler ve fiyat tick'i:** Özellikle yüksek frekanslı veride eşit gözlemler ordinal desenleri ve sembol frekanslarını etkiler.
- **Örnekleme ve veri kaybı:** Mum aralığı, eksik kayıt, venue kesintisi veya farklı işlem saatleri yapay düzenlilik/düzensizlik yaratabilir.

Paninski'nin entropi ve mutual information tahminine ilişkin çalışması, bazı yaygın tahmin yöntemlerinin belirli veri rejimlerinde ciddi yanlılık ve güven aralığı sorunları yaşayabileceğini gösterir. Bu nedenle tek bir tahminci ve tek bir pencereyle bulunan sayı, sağlamlık kanıtı sayılmaz.

## 7. Piyasa bağlamına çeviri: hangi seri üzerinde ne soruyoruz?

Aynı varlık için farklı gözlem serileri ayrı araştırma nesneleridir:

| Seri | Entropi ölçümünün olası betimleyici sorusu | Başlıca karıştırıcı |
|---|---|---|
| Log fiyat seviyesi | Seviye serisinin dağılım/bağımlılık yapısı nasıl? | Trend ve birim kök benzeri davranış |
| Getiri | Getiri işaret/büyüklük dizisinin belirsizliği nasıl? | Ağır kuyruk, volatilite kümelenmesi, sıçrama |
| Mutlak/kare getiri | Volatilite aktivitesinin sıralı yapısı nasıl? | Rejim değişimi ve volatilite kümelenmesi |
| Base/quote hacim | İşlem aktivitesi sınıfları ne kadar çeşitleniyor? | Venue, quote currency, teşvik ve hacim metodolojisi |
| Trade count / trade size | İşlem sıklığı ve boyut dağılımı nasıl değişiyor? | İşlem parçalama, venue mikro yapısı |
| Taker buy/sell akışı | Agresör yönlü aktivite dizisinin yapısı nasıl? | Sınıflandırma kalitesi, hedge ve likidite karşılığı |
| Spread/depth/order-book | Görünür likidite ve defter durumları nasıl değişiyor? | Snapshot sıklığı, iptal/yenileme, gizli likidite |
| Cross-sectional breadth | Varlıklar arası yön/aktivite dağılımı nasıl? | Point-in-time evren, survivorship ve ortak piyasa şoku |

Bu tablodaki “olası soru” ifadeleri ölçülerin neyi tarif edebileceğini gösterir; ölçümlerin bu soruları doğru yanıtladığı henüz gösterilmiş değildir.

## 8. Entropi ile hareket yaşam döngüsü arasındaki araştırma bağlantısı

S0–S8 durum taslağıyla bağlantı kurarken entropiyi evre etiketi yerine, belirli bir veri akışının betimleyici özelliği olarak konumlandırıyoruz.

- **S0 arka plan:** Varlık ve piyasa rejimi için normal entropi aralıkları sabit kabul edilmez; dönem ve veri temsiline göre değişebilir.
- **S1 kırılganlık/kapasite:** Order-book, spread, trade flow ve volatility serilerinin entropi yapısı farklı yönlerde değişebilir; tek bir piyasa entropisi varsayılmaz.
- **S2 aktivasyon / S3 ilk tepki:** Aktivite veya getiri dizisinin daha düzenli ya da daha dağınık hale gelmesi aktivasyonla çakışabilir; öncül mü, eşzamanlı mı, gecikmeli mi olduğu bilinmiyor.
- **S4 genişleme / S5 geri besleme:** Tek varlık içi düzenlilik ile varlıklar arası eşzamanlılık ayrı ölçülmelidir. Birinde düşen entropi diğerinde artan entropiyle birlikte görülebilir.
- **S6 daralma/yorulma:** Fiyat ilerlerken akış, breadth veya likidite dizilerindeki entropi değişimi aday gözlemdir; yön veya tükeniş kanıtı değildir.
- **S7 çözülme / S8 yeniden aktivasyon:** Olay sonrası rejim değişimi entropi tahminini etkileyebilir. Yeni pencere ve yeni veri kesim zamanı gerekir; geçmiş pencerenin sayısı yeni durumun kalıcı özelliği sayılmaz.

Önemli: Entropi düşüşü her zaman “daha iyi düzen”, artış her zaman “kaos” demek değildir. Düşük entropi tek bir baskın sembolün veya tek frekansın yoğunlaşmasından kaynaklanabilir; bu yapı istikrarlı da olabilir, kırılgan da. Yüksek entropi ise çok çeşitli fakat tahmin edilebilir koşullu yapılarla birlikte bulunabilir.

## 9. Rastlantı için karşılaştırma (null) modelleri

“Gerçek yapı mı, rastlantı mı?” sorusu ancak hangi yapının korunacağı açıkça belirtilmiş null model karşısında anlam kazanır.

Aday karşılaştırmalar:
1. **IID / shuffle null:** Gözlemlerin sırası karıştırılır. Dağılımı koruyup sıralı bağımlılığı yok eder; volatilite kümelenmesini de bozabilir.
2. **Block shuffle / block bootstrap:** Kısa yerel blokları korumaya çalışır; blok uzunluğu sonucu etkiler ve tüm dinamikleri korumaz.
3. **Volatilite yapısını koruyan surrogate süreçler:** Belirli doğrusal/ikinci derece özellikleri koruyup diğer yapıları sınamaya yarayabilir; hangi özelliklerin korunduğu açıkça yazılmalıdır.
4. **Faz randomizasyonu / spektral surrogate:** Güç spektrumunu koruyup faz bilgisini değiştirir; spektral yapı ile doğrusal olmayan düzen ayrımına yardımcı olabilir.
5. **Rejim koşullu null:** Karşılaştırmayı benzer volatilite, likidite veya piyasa rejimleri içinde yapar; rejim tanımının kendisi de ileri bilgi sızdırmamalıdır.

Hiçbir null model “rastlantının evrensel tanımı” değildir. Her biri belirli özellikleri korur, diğerlerini yok eder. Sonuç, seçilen null modele göre yorumlanmalıdır.

## 10. Bilgi, tahmin ve nedensellik ayrımı

- **Betimleyici bilgi:** Ölçü geçmiş pencerenin yapısını özetler.
- **Koşullu tahmin bilgisi:** Ölçü, önceden tanımlanmış gelecek hedef hakkında mevcut değişkenlere ek bilgi taşıyor olabilir.
- **Nedensel açıklama:** Ölçünün veya ilişkili mekanizmanın sonucu değiştirdiğini söylemek için daha güçlü tasarım ve alternatif nedenlerin ele alınması gerekir.
- **Ekonomik kullanılabilirlik:** İstatistiksel katkı; işlem maliyeti, spread, slippage, gecikme, kapasite ve risk sonrası faydaya dönüşmeyebilir.

Transfer entropy veya koşullu mutual information gibi ölçüler yönlü bilgi aktarımı hakkında araştırma sorusu doğurabilir; bunlar tek başına nedensel etki veya işlem avantajı kanıtı değildir. Ortak dış etkenler, değişken seçimi, gecikme araması ve çoklu karşılaştırmalar özellikle önemlidir.

## 11. Araştırma hipotezleri ve yanlışlama yönleri

Bu bölüm hipotez kabulü değil, ileride kaynak ve veri olgunlaştığında ele alınabilecek rakip sorular listesidir.

- **H-ENT-01 — Temsile bağlılık:** Aynı piyasa penceresi farklı seri temsillerinde farklı entropi davranışı gösterebilir. Yanlışlama yönü: farklı temsillerdeki sonuçların belirli koşullarda tutarlı ve eşdeğer olması.
- **H-ENT-02 — Rejim koşulluluğu:** Entropi ölçülerinin dağılımı ve olası anlamı rejime göre değişebilir. Yanlışlama yönü: rejim kontrolleri sonrasında kararlılığın sürmesi.
- **H-ENT-03 — Ölçek koşulluluğu:** Entropi ilişkileri pencere ve örnekleme frekansına bağlı olabilir. Yanlışlama yönü: önceden belirlenmiş makul ölçeklerde sonuçların kararlı kalması.
- **H-ENT-04 — Koşullu bilgi katkısı:** Bazı entropi/transfer ölçüleri basit fiyat, volatilite, hacim ve rejim referanslarının ötesinde ek bilgi taşıyabilir. Yanlışlama yönü: kronolojik değerlendirmede katkının kaybolması veya kalibrasyonu bozmadan artmaması.
- **H-ENT-05 — Düzenlilik/yön ayrışması:** Entropi değişimi yönsel getiri yerine aktivite yapısını veya volatilite rejimini tarif ediyor olabilir. Yanlışlama yönü: ölçünün farklı hedeflerde aynı yönde ve kararlı ilişki göstermesi.
- **H-ENT-06 — Ölçüm artefaktı:** Görünür entropi değişimlerinin bir bölümü eksik mum, sembol değişimi, venue kesintisi, sınıf sınırı veya örneklem uzunluğu kaynaklı olabilir. Yanlışlama yönü: ham veri çapraz kontrolü ve alternatif tahmincilerde etkinin korunması.

## 12. Araştırma sırası — henüz test aşaması değil

1. Shannon'ın orijinal bilgi kuramı çerçevesi ile termodinamik entropi arasındaki tarihsel/matematiksel ilişkiyi dikkatle ayır.
2. Shannon entropy, entropy rate, conditional entropy, spectral entropy, permutation entropy ve transfer entropy için ayrı kaynak kartları hazırla.
3. Her ölçü için örnek uzayı, veri temsili, tahminci, pencere, gecikme, null model ve sonlu örneklem riskini kayıt altına al.
4. FPP3 Ch.4'teki Hurst/spektral entropi/diğer özelliklerle kaynak bazında eşleştir; FPP3'ün betimleyici özelliğini tahmin iddiasına dönüştürme.
5. Q-034–Q-036'yı Q-001–Q-005 ve Q-032–Q-035 ile ilişkilendir; tekrarları ve kavramsal ayrımları koru.
6. Bağımsız kavramsal red-team: “düşük entropi = düzen = öngörü = kâr” zincirindeki her eşitliği ayrı ayrı sorgula.
7. Yalnızca arşiv ve doktrin olgunlaştıktan, veri hakları ve kalite kapıları geçildikten sonra test tasarımı düşün.

## 13. Kanıt durumu

### Kaynaklardan doğrulanan bibliyografik/kuramsal dayanak
- Shannon (1948), *A Mathematical Theory of Communication*: bilgi kuramında olasılık dağılımı ve iletişim belirsizliği için temel çerçeve.
- Bandt & Pompe (2002), *Permutation Entropy: A Natural Complexity Measure for Time Series*: komşu gözlemlerin ordinal örüntülerine dayalı permütasyon entropisi yaklaşımı.
- Schreiber (2000), *Measuring Information Transfer*: ortak geçmiş ve ortak girdiden kaynaklanan paylaşılan bilgiyi koşullandırarak ayırmayı amaçlayan transfer entropy yaklaşımı.
- Paninski (2003), *Estimation of Entropy and Mutual Information*: sonlu örneklemde entropi ve mutual information tahmininin yanlılık/tutarlılık ve güven aralığı riskleri.

### Araştırma sentezi
- Entropi ölçüleri farklı nesneleri ölçer; tek bir “piyasa entropisi” tanımı yoktur.
- Rastlantı yorumu null modele, veri temsiline ve gözlem ölçeğine bağlıdır.
- Ölçüm belirsizliği, model belirsizliği ve süreç değişkenliği ayrılmalıdır.
- Entropi değişimi yön, nedensellik veya ekonomik değerle özdeş değildir.

### Henüz doğrulanmamış / veri eksikliği
- Herhangi bir entropi ölçüsünün Momentum Radar kohortunda erken hareket, devam, zayıflama veya yeniden aktivasyon için ek bilgi taşıdığı.
- Hangi ölçünün hangi coin, venue, zaman ölçeği veya rejimde daha güvenilir olduğu.
- Entropi temelli bir özelliğin maliyet sonrası ekonomik değer sağladığı.

**Değişmeyen sınırlar:** Bu belge sinyal, eşik, ağırlıklı skor, strateji veya kârlılık iddiası değildir. Phase 0.3'ü yeniden açmaz; Phase 1 kapsamını değiştirmez; veri edinim yetkisi vermez; OKX CryptoScalp Pro koduna, parametrelerine, loglarına veya testlerine dokunmaz.

## 14. Kaynakça

1. Shannon, C. E. (1948). “A Mathematical Theory of Communication.” *Bell System Technical Journal*, 27(3), 379–423; 27(4), 623–656. DOI: https://doi.org/10.1002/j.1538-7305.1948.tb01338.x and https://doi.org/10.1002/j.1538-7305.1948.tb00917.x
2. Bandt, C., & Pompe, B. (2002). “Permutation Entropy: A Natural Complexity Measure for Time Series.” *Physical Review Letters*, 88, 174102. DOI: https://doi.org/10.1103/PhysRevLett.88.174102
3. Schreiber, T. (2000). “Measuring Information Transfer.” *Physical Review Letters*, 85(2), 461–464. DOI: https://doi.org/10.1103/PhysRevLett.85.461
4. Paninski, L. (2003). “Estimation of Entropy and Mutual Information.” *Neural Computation*, 15(6), 1191–1253. DOI: https://doi.org/10.1162/089976603321780272
5. Hyndman, R. J., & Athanasopoulos, G. (2021). *Forecasting: Principles and Practice*, 3rd ed., Chapter 4. https://otexts.com/fpp3/
