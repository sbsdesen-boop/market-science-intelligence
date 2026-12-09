# Momentum Radar — Shannon'ın Sürekli Entropisi, Zaman Bağımlılığı ve Tahmin Belirsizliği v0.1

**Tarih:** 2026-12-10  
**Durum:** Kaynak temelli kavramsal inceleme. Kripto verisi üzerinde hesaplama, sinyal doğrulaması veya işlem testi yapılmamıştır.

## 1. İncelemenin ana soruları

1. Ayrık Shannon entropisi ile sürekli değişkenler için diferansiyel entropi arasındaki fark nedir?
2. Sürekli entropi neden ölçüm birimine/koordinat sistemine bağlıdır?
3. Zaman bağımlılığı ve ardışık gözlemler entropi tanımını nasıl değiştirir?
4. Ek bilgi ortalama belirsizliği azaltırken bazı belirli piyasa koşullarında neden daha fazla belirsizlik gözleyebiliriz?
5. Sonlu örneklemden entropi tahmini neden yanıltıcı olabilir?

## 2. Ayrık entropi ve diferansiyel entropi

Ayrık X değişkeni için:

\[
H(X)=-\sum_x p(x)\log p(x)
\]

Sürekli X değişkeninin yoğunluğu f(x) ise diferansiyel entropi:

\[
h(X)=-\int f(x)\log f(x)\,dx
\]

Bu, ayrık formülde toplam işaretini yalnızca integral ile değiştirmek değildir. Yoğunluğun birimi vardır; dolayısıyla logaritmanın içine giren sayısal yoğunluk, koordinat ve ölçü birimine bağlıdır. Shannon (1948), sürekli entropinin ayrık durumun özelliklerinin çoğunu, ancak hepsini taşımadığını özellikle belirtir.

| Özellik | Ayrık entropi H(X) | Diferansiyel entropi h(X) |
|---|---|---|
| Temel nesne | Olasılık kütle fonksiyonu | Olasılık yoğunluk fonksiyonu |
| İşlem | Toplam | İntegral |
| Birim | Log tabanına bağlı bit/nat | Koordinat ve yoğunluk birimine de bağlı |
| Negatif olabilir mi? | Standart tanımda hayır | Evet |
| Ölçek etkisi | Sembol etiketleri değişip olasılıklar korunursa değişmez | Ölçek/koordinat dönüşümünde değişebilir |

## 3. Ölçü birimi neden sonucu değiştirir?

Shannon'ın koordinat dönüşümü sonucu, tek değişkenli doğrusal ölçekleme için:

\[
Y=aX \quad\Rightarrow\quad h(Y)=h(X)+\log|a|
\]

Aynı getiriyi ondalık biçimde veya yüzde puanı biçiminde ifade etmek 100 kat ölçek farkı yaratır. Bu dönüşüm diferansiyel entropi değerini log tabanına göre kaydırır. Piyasanın gerçek belirsizliği sırf gösterim birimini değiştirdiğimiz için fiziksel olarak artmış değildir; sayısal diferansiyel entropi koordinat standardına göre değişmiştir.

Shannon ayrıca diferansiyel entropinin negatif olabileceğini ve sıfır noktasının seçilen ölçüm ölçeğine bağlı olduğunu açıklar.

**Araştırma kuralı:** Farklı varlıkları, borsaları, fiyat ölçeklerini veya gösterim biçimlerini karşılaştırırken diferansiyel entropi değerlerini doğrudan kıyaslamayacağız. Dönüşüm, birim ve referans tanımı kaydedilecek.

## 4. Ayrıklaştırma: çözünürlük değişince ne olur?

Sürekli değişkeni aralıklara bölerek sembolleştirdiğimizde ayrık entropi elde ederiz. Bin genişliği, başlangıç noktası, sınıf sayısı ve uç değer muamelesi sonucu etkiler. Düzenli ve yeterince iyi davranan yoğunluklar için küçük bin genişliği Δ altında yaklaşık ilişki:

\[
H(X_\Delta)\approx h(X)+\log\frac{1}{\Delta}
\]

Bu ifade log tabanı ve değişken birimleriyle tutarlı yorumlanmalıdır. Bin genişliği küçüldükçe ayrık entropi sayısı büyüyebilir; bu tek başına sürecin daha rastlantısal hale geldiğini göstermez. Daha ince çözünürlükte daha fazla ayrık sınıf ayırt ediliyor olabilir.

**Momentum Radar sonucu:** 5 dakikalık getiri işaretini üç sınıfa ayırmakla 20 quantile sınıfına ayırmak aynı gözlem değildir. Her sembolleştirme kendi tanımıyla kaydedilmeli; sonuçlar aynı temsil/çözünürlük içinde karşılaştırılmalıdır.

## 5. Koşullu entropi: ortalama ve tekil koşul ayrımı

Shannon sürekli değişkenler için ortak ve koşullu entropileri de tanımlar. Uygun düzenlilik ve sonluluk koşulları altında:

\[
h(Y\mid X)=h(X,Y)-h(X)
\]

ve

\[
I(X;Y)=h(Y)-h(Y\mid X)\geq 0
\]

Dolayısıyla ortalama koşullu diferansiyel entropi, tanımlı ortak dağılım altında koşulsuz diferansiyel entropiyi aşmaz; ancak diferansiyel entropinin kendisi negatif olabilir ve niceliklerin sonlu/iyi tanımlı olması gerekir.

Ayrık durumda:

\[
H(Y\mid X)=\sum_x p(x)H(Y\mid X=x)
\]

Tek tek gerçekleşmiş koşullar için H(Y|X=x), H(Y)'den büyük olabilir. Fakat koşulların olasılıkla ağırlıklandırılmış ortalaması H(Y)'yi aşmaz. Cover ve Thomas bu ayrımı açıkça vurgular: koşullandırma ortalama belirsizliği azaltır; belirli bir gözlem/kanıt, o özel durumda belirsizliği artırabilir.

Ayrık değişkenlerde daha fazla koşul değişkeni eklemek:

\[
H(Y\mid X,Z)\leq H(Y\mid X)
\]

sonucunu verir. Fakat araştırmacının tahmini aynı şekilde davranmak zorunda değildir. Daha fazla değişken koşullu örnekleri küçük alt gruplara bölebilir, seyrek kombinasyonlar oluşturabilir, tahmin varyansını ve aşırı uyum riskini artırabilir. Bunlar gerçek koşullu entropinin artması değil, onu tahmin etme/genelleme belirsizliğinin artmasıdır.

## 6. Zaman ufku ile koşul bilgisini karıştırma

“Daha fazla bilgi eklemek” ile “geleceğe daha uzak bir ufukta bakmak” aynı işlem değildir. Bir süreçte Y(t+1) yerine Y(t+24) hedeflenirse hedef değişkenin dağılımı ve belirsizliği değişebilir. Daha uzak ufukta belirsizliğin artması mümkündür. Bazı durağan Markov süreçlerinde belirli geçmiş bilgisine koşullu geleceğin belirsizliği ufukla artabilir.

Bu yüzden Momentum Radar'da koşul seti, tahmin hedefi, tahmin ufku, koşullu dağılım ve örneklem/tahmin belirsizliği ayrı ayrı kaydedilmelidir.

## 7. Zaman bağımlılığı ve entropi oranı

Tek bir pencerenin sembol frekanslarından hesaplanan marjinal entropi, sıralı bağımlılığı tam olarak göstermez. Aynı sayıda pozitif ve negatif getiri içeren iki seriden birinde işaretler sık değişebilir, diğerinde uzun kümeler oluşabilir. Marjinal işaret entropileri aynı olsa bile geçiş ve blok olasılıkları farklıdır.

Shannon, ardışık örneklerden oluşan sürekli stokastik süreçler için uzun blok yoğunluğu üzerinden örnek başına entropi tanımlar. Genel biçim:

\[
\bar h=\lim_{n\to\infty}\frac{1}{n}h(X_1,\ldots,X_n)
\]

Limitin varlığı ve yorumu süreç koşullarına bağlıdır. Sonlu kayan pencereden hesaplanan tek sayı, otomatik olarak bu uzun dönem entropi oranı değildir.

**Piyasa sorusu:** Aynı marjinal getiri dağılımına sahip varlık/dönemlerde ardışık bağımlılık, volatilite kümelenmesi veya aktivite kümelenmesi entropi oranını nasıl değiştiriyor?

## 8. Sonlu örneklem ve tahminci riski

Paninski (2003), ayrıklaştırılmış entropi ve karşılıklı bilgi tahmincilerinin sonlu örneklemde yanlılık ve güven aralığı sorunlarını inceler. Makalenin özeti, yaygın yöntemlerin bazı veri rejimlerinde yanlılık taşıyabileceğini ve standart güven aralıklarının bazı yöntemlerde hatayı ciddi biçimde düşük gösterebileceğini belirtir. Bu, entropi tahmininin imkânsız olduğu anlamına gelmez; örneklem boyutu, durum uzayı ve tahminci uyumunun birlikte değerlendirilmesi gerektiğini gösterir.

Piyasa verisine aktarılacak riskler:
- kısa pencerede az gözlem;
- çok sayıda bin/ordinal desen;
- yüksek boyutlu koşul kombinasyonları;
- seri bağımlılığı altında IID varsayımı;
- rejim değişimi ve durağan olmama;
- eksik mumlar, venue kesintileri, tick/yuvarlama ve eşit değerler;
- pencere/bin seçimine göre sonuçların oynaklığı.

**Araştırma kuralı:** Nokta tahmini tek başına raporlanmayacak. Tahminci, örneklem büyüklüğü, sembol/bin tasarımı, duyarlılık, belirsizlik aralığı ve karşılaştırma yöntemi kaydedilecek.

## 9. Momentum Radar için gözlem tasarımı

| Alan | Zorunlu tanım |
|---|---|
| Gözlenen nesne | Fiyat seviyesi, log getiri, mutlak/kare getiri, hacim, trade count, taker akışı, breadth vb. |
| Temsil | Sürekli yoğunluk, ayrık semboller, ordinal desen |
| Ölçü | Shannon, differential, conditional, entropy rate, permutation, spectral vb. |
| Birim/ölçek | Quote currency, yüzde/ondalık, standardizasyon ve dönüşüm |
| Örnekleme | 5m/15m/1h/6h/1d; UTC |
| Pencere | Uzunluk ve seçilme gerekçesi |
| Olasılık modeli | Marjinal, geçiş, koşullu, yoğunluk veya blok dağılımı |
| Koşullar | Hacim, işlem sayısı, BTC rejimi, breadth; yalnızca o anda bilinen bilgi |
| Tahminci | Formül, düzeltme, parametre ve varsayımlar |
| Örneklem | Gözlem sayısı, eksik veri, durum/bin sayısı |
| Sağlamlık | Ölçek/bin/pencere/tahminci duyarlılığı |
| Null/baseline | Hangi özellikleri koruduğu ve hangilerini bozduğu |
| İddia seviyesi | Betimleyici, tahmin edici veya nedensel; birbirine karıştırılmaz |

## 10. Kaynak temelli bulgular / yorum / açık sorular

### Kaynak temelli
- Shannon (1948), sürekli yoğunluk için integral biçiminde entropi tanımlar; sürekli ve ayrık entropilerin tüm özelliklerinin aynı olmadığını belirtir.
- Shannon, diferansiyel entropinin koordinat dönüşümünde değiştiğini, negatif olabileceğini ve sıfır noktasının ölçüm ölçeğine bağlı olduğunu açıklar.
- Shannon, ardışık örneklerden oluşan sürekli süreç için örnek başına entropi ve zaman başına entropi tanımları verir.
- Cover & Thomas (2006), koşullandırmanın ortalama belirsizliği azalttığını, ancak belirli bir koşulun belirsizliği artırabileceğini açıklar.
- Paninski (2003), sonlu örneklem entropi/karşılıklı bilgi tahmininde yanlılık ve güven aralığı sorunlarını inceler.

### Araştırma yorumu
- Diferansiyel entropi, birim ve koordinat standardı olmadan mutlak piyasa özelliği gibi kullanılamaz.
- Daha çok koşul değişkeni, gerçek ortalama koşullu entropiyi yükseltmez; ancak bizim tahmin belirsizliğimizi artırabilir.
- Daha uzak tahmin ufku, daha fazla koşul bilgisi eklemekle aynı şey değildir.
- Marjinal entropi, zaman sıralamasını tek başına açıklamaz; entropi oranı/koşullu geçiş yapıları ayrı nesnelerdir.

### Açık sorular
1. Hangi piyasa serilerinde diferansiyel entropi yerine ayrık sembolleştirme daha sağlam ve yorumlanabilir?
2. Sembol/bin tasarımına duyarlılık hangi piyasa rejimlerinde büyür?
3. Marjinal entropi aynı kalırken koşullu/ardışık entropi yapısı değişiyor mu?
4. Hacim/trade count/BTC/breadth koşulları belirli durumlarda getirinin koşullu belirsizliğini artırıyor mu, azaltıyor mu?
5. Bu ölçüler için yeterli örneklem boyutu ve güvenilir tahminci nasıl belirlenir?
6. Ölçek değişiminden etkilenmeyen veya göreli karşılaştırma sağlayan ölçüler hangi koşullarda tercih edilmelidir?

Bu sorular test edilmemiştir. Hiçbir entropi ölçüsü sinyal veya işlem kuralı olarak kabul edilmemiştir.

## 11. Kaynakça

- Shannon, C. E. (1948). “A Mathematical Theory of Communication.” Bell System Technical Journal, 27, 379–423, 623–656. Özellikle Part III, Sections 20–21. https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf
- Cover, T. M., & Thomas, J. A. (2006). Elements of Information Theory, 2nd ed. Wiley. Chapters 2 and 8. https://samfinlayson.com/files/notes/Cover_and_Thomas_ch2_entropy.pdf
- Paninski, L. (2003). “Estimation of Entropy and Mutual Information.” Neural Computation, 15(6), 1191–1253. https://doi.org/10.1162/089976603321780272 ; https://www.cns.nyu.edu/pub/eero/paninski-infoEst-2003.pdf

## 12. Proje sınırları

Bu çalışma Phase 0.3'ü yeniden açmaz, Phase 1 evrenini değiştirmez, veri edinim izni oluşturmaz, kripto verisi üzerinde test başlatmaz, işlem sinyali/eşik/skor/strateji üretmez ve OKX CryptoScalp Pro'ya müdahale etmez.
