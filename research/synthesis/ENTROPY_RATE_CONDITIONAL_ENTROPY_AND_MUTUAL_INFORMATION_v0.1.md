# Momentum Radar — Entropy Rate, Conditional Entropy ve Mutual Information: Kavramsal Derinleştirme v0.1

**Tarih:** 2026-12-10  
**Durum:** Kaynak temelli kavramsal inceleme. Kripto OHLCV üzerinde ampirik hesaplama, sinyal testi veya strateji doğrulaması yapılmamıştır.

## 1. Amaç ve ana sonuç

Bu belge üç bilgi kuramsal niceliği birbirinden ayırır:
- Entropy rate: sıralı bir stokastik sürecin uzun dönem örnek başına belirsizlik üretim hızı.
- Conditional entropy: bir bilgi kümesi bilindiğinde hedef değişkende kalan ortalama belirsizlik.
- Mutual information: iki değişken arasındaki ortak istatistiksel bağımlılığın bilgi kuramsal ölçüsü.

Ana uyarı: Bunlar aynı şeyi ölçmez. Marjinal entropi, zaman bağımlılığını; mutual information, nedenselliği; koşullu entropi ise tahmin edilebilirliği tek başına kanıtlamaz.

## 2. Entropy rate — zamansal bağımlılığı hesaba katmak

### 2.1 Tanım

Bir ayrık stokastik süreç için blok entropisinin örnek başına uzun dönem büyüme hızı:

\[
\bar H(X)=\lim_{n\to\infty}\frac{1}{n}H(X_1,\ldots,X_n)
\]

Uygun durağanlık koşullarında bu nicelik geçmişe koşullu belirsizliklerin limitine eşittir:

\[
\bar H(X)=\lim_{n\to\infty}H(X_n\mid X_1,\ldots,X_{n-1})
\]

Yorum: Sürecin geçmişini bildiğimizde, sıradaki gözlem için ortalama ne kadar yeni belirsizlik kalıyor?

Shannon (1948), sürekli stokastik fonksiyonlar için ardışık örneklerin ortak yoğunluğundan örnek başına entropi tanımlar ve zaman başına entropi kavramını örnekleme yoğunluğuyla ilişkilendirir. Cover & Thomas (2006), durağan süreçlerde entropi oranını blok entropisinin büyüme hızı olarak ele alır.

### 2.2 Marjinal entropiyle farkı

\[
H(X_t)\ne \bar H(X)\quad\text{genel olarak}
\]

Marjinal entropi tek bir zaman noktasındaki dağılımı ölçer. Entropy rate ise gözlemlerin sıralı bağımlılığını da hesaba katar.

Örnek:
- Seri A: pozitif/negatif işaretler sık sık değişiyor.
- Seri B: aynı sayıda pozitif/negatif işaret uzun kümeler oluşturuyor.

İki serinin marjinal işaret olasılıkları ve H(X_t) değerleri aynı olabilir. Ancak geçiş olasılıkları farklıysa entropy rate de farklı olabilir.

### 2.3 Markov özel durumu

Birinci dereceden durağan Markov zincirinde:

\[
P(X_{t+1}\mid X_t,X_{t-1},\ldots)=P(X_{t+1}\mid X_t)
\]

ve

\[
\bar H(X)=H(X_{t+1}\mid X_t)
=-\sum_{i,j}\mu_iP_{ij}\log P_{ij}
\]

Burada \(\mu_i\) durağan durum olasılığı, \(P_{ij}\) geçiş olasılığıdır. Bu kolaylık yalnızca Markov varsayımı uygun olduğunda geçerlidir. Piyasa verisinin birinci dereceden Markov olduğunu varsaymayacağız.

### 2.4 Ufuk uzadıkça belirsizlik artabilir

Önemli ayrım: Aynı hedef değişken için daha fazla geçmiş bilgisiyle koşullandırmak ortalama koşullu entropiyi artırmaz. Fakat durağan bir Markov süreçte, bugünkü durumdan daha uzaktaki geleceği tahmin ederken:

\[
H(X_{t+k}\mid X_t)
\]

ufuk k ile artabilir. Cover & Thomas, durağan Markov süreçte geleceğin koşullu belirsizliğinin başlangıç durumundan uzaklaştıkça artabildiğini gösterir.

Bu, “daha fazla koşul bilgisi eklemek” değildir; hedef zaman ufku değişmektedir. Momentum Radar'da 5m, 15m, 1h, 6h ve 24h hedefleri ayrı değerlendirilmelidir.

## 3. Conditional entropy — bilinen bilgi sonrası kalan belirsizlik

Ayrık değişkenlerde:

\[
H(Y\mid X)=\sum_xp(x)H(Y\mid X=x)
\]

Bu, her koşulun belirsizliğinin olasılıkla ağırlıklandırılmış ortalamasıdır.

Temel eşitsizlikler:

\[
H(Y\mid X)\leq H(Y)
\]

\[
H(Y\mid X,Z)\leq H(Y\mid X)
\]

Bunlar aynı hedef Y ve aynı ortak olasılık modeli için geçerlidir. Belirli bir x koşulunda \(H(Y\mid X=x)\), \(H(Y)\)'den büyük olabilir; ortalama koşullu entropi yine de büyümez.

### Piyasa uygulaması için değişken tanımı

- Y: gelecekteki getiri sembolü veya açıkça tanımlanmış sonuç.
- X: geçmiş fiyat/getiri bilgisi.
- Z: hacim, işlem sayısı, taker akışı, BTC rejimi veya piyasa breadth bilgisi.

\[
H(Y\mid X)\quad\text{ile}\quad H(Y\mid X,Z)
\]

karşılaştırması, Z bilgisi eklendiğinde Y'nin X'e göre kalan ortalama belirsizliğinin değişimini tarif eder. Ancak Z'nin eklenmesiyle elde edilen tahminin örneklem dışı başarısı ayrıca ölçülmelidir.

## 4. Mutual information — ortak bilgi ve ilave bilgi

Ayrık değişkenlerde:

\[
I(X;Y)=H(Y)-H(Y\mid X)
\]

Eşdeğer biçimler:

\[
I(X;Y)=H(X)+H(Y)-H(X,Y)
\]

\[
I(X;Y)=D_{KL}(p(x,y)\Vert p(x)p(y))
\]

Özellikler:
- Simetriktir: \(I(X;Y)=I(Y;X)\).
- Negatif değildir.
- Sıfır olması, ayrık dağılımda bağımsızlığa eşdeğerdir.
- Doğrusal olmayan bağımlılıkları da yakalayabilir; yalnızca korelasyon değildir.
- Bir ilişkinin yönünü veya nedenselliğini tek başına belirlemez.

### 4.1 Fiyat-hacim ilişkisinden daha özel soru

Şu iki soru birbirinden farklıdır:

1. Hacim ile gelecek getiri arasında herhangi bir ortak bilgi var mı?
\[
I(V_t;R_{t+h})
\]

2. Geçmiş fiyat ve mevcut piyasa bilgisi zaten biliniyorken hacim, gelecek getiri hakkında ilave bilgi taşıyor mu?
\[
I(V_t;R_{t+h}\mid P_t)
\]

İkinci nicelik koşullu mutual information'dır. Piyasa araştırmamız için daha hedefli bir sorudur; ancak tek başına tahmin gücü, ekonomik fayda veya nedensellik ispatı değildir.

### 4.2 Koşullu mutual information

\[
I(X;Y\mid Z)=H(Y\mid Z)-H(Y\mid X,Z)
\]

Bu, Z biliniyorken X bilgisinin Y hakkındaki ortalama belirsizliği ne kadar azalttığını ölçer.

Dikkat: Koşullu mutual information, koşulsuz mutual information'dan büyük olabilir. Örneğin X ve Y koşulsuz bağımsızken, ortak bir Z bilgisine koşullandırmak X ile Y arasında ilişki açığa çıkarabilir. Cover & Thomas bu olguyu örnekler. Dolayısıyla “bilgi eklenince her MI ölçüsü azalır” genellemesi yanlıştır.

## 5. Üç ölçü nasıl ayrışır?

| Araştırma sorusu | Uygun nicelik | Tek başına söyleyemeyeceği |
|---|---|---|
| Tek zaman noktasında sembol dağılımı ne kadar belirsiz? | Marjinal entropy H(X_t) | Zamansal bağımlılık |
| Geçmiş biliniyorken sıradaki sembolde ne kadar belirsizlik kalıyor? | H(X_t | geçmiş) / entropy rate limiti | Gelecekteki ekonomik getirinin yönü |
| Belirli bilgi kümesi sonrası hedefte ne kadar belirsizlik kalıyor? | H(Y | X,Z) | Örneklem dışı tahmin başarısı |
| X ve Y ortak istatistiksel bilgi taşıyor mu? | I(X;Y) | Nedensellik/yön |
| Z biliniyorken X, Y hakkında ilave bilgi taşıyor mu? | I(X;Y | Z) | Z'nin tüm karıştırıcıları kontrol ettiği |
| Gelecekteki hedef ufku uzayınca belirsizlik nasıl değişiyor? | H(Y_{t+h} | bilgi seti) | Bunun sadece daha fazla koşul bilgisinden kaynaklandığı |

## 6. Mutual information için iki kritik denetim

### 6.1 Veri işleme eşitsizliği

Eğer X → Y → Z bir Markov zinciriyse:

\[
I(X;Y)\geq I(X;Z)
\]

Yani Y'den yalnızca işlenerek türetilen Z, X hakkında Y'nin taşıdığından daha fazla bilgi üretemez. Deterministik özellik dönüşümleri, gerçek dağılım düzeyinde yeni bilgi yaratmaz.

Piyasa karşılığı: Aynı fiyat serisinden türetilen RSI/EMA gibi göstergelerin, kaynak fiyat serisinin taşımadığı yeni bilgi yaratmasını bekleyemeyiz. Fakat farklı temsil, model ve örneklemde hangi bilgiyi görünür kıldıkları değişebilir; ölçülen tahminci performansı da değişebilir. Bu, bilgi kuramsal yeni bilgi ile modelin kullanışlı temsilini ayırmayı gerektirir.

### 6.2 Ortak neden ve nedensellik

Pozitif mutual information:
- doğrudan etkiyi,
- ters yönlü ilişkiyi,
- ortak bir piyasa rejimini,
- ortak haber/likidite şokunu,
- borsa veya ölçüm mekanizmasını

birbirinden ayıramaz.

Zaman gecikmesi eklemek tek başına nedensellik kanıtı değildir. \(I(V_t;R_{t+h})\) zaman yönünü değişken tanımıyla kurar, ancak gözlemsel bağımlılık olarak kalır. Nedensel yorum için tanımlanmış nedensel model, karıştırıcılar ve uygun tasarım gerekir.

## 7. Sürekli değişkenlerde mutual information avantajı ve sınırı

Sürekli değişkenlerde diferansiyel entropi birim/koordinat değişiminden etkilenir. Ancak uygun koşullarda mutual information, ayrı ayrı diferansiyel entropilerin koordinat değişim terimlerinin birbirini götürmesi nedeniyle bire bir ve düzenli dönüşümlere karşı değişmezdir.

Bu, MI'yi fiyatın yüzde/ondalık gösterimi gibi koordinat değişikliklerinde teorik olarak daha karşılaştırılabilir kılar. Ancak:
- yoğunlukların varlığı/iyi tanımlılığı,
- sonsuzluk veya tekillik,
- tahminci seçimi,
- sonlu örneklem,
- yüksek boyut,
- bağımlı gözlemler

sorunlarını ortadan kaldırmaz. “MI birimden etkilenmiyor” ifadesi, tahmininin otomatik olarak sağlam olduğu anlamına gelmez.

## 8. Sonlu örneklem ve tahmin tuzakları

Paninski (2003), yaygın ayrıklaştırılmış entropy ve mutual information tahmincilerinin belirli örneklem/durum-uzayı rejimlerinde ciddi yanlılık taşıyabileceğini; standart güven aralıklarının hatayı küçümseyebileceğini gösterir. Makale, sonuçların örneklem büyüklüğü ile ayrık durum uzayının birlikte nasıl büyüdüğüne bağlı olduğunu da inceler.

Kripto zaman serisinde ilave sorunlar:
- IID örneklem varsayımının ihlali ve seri bağımlılığı;
- örtüşen ileri getiri pencerelerinin bağımlı etiket üretmesi;
- rejim karışımı ve durağan olmama;
- sembolleştirme/bin seçimi;
- az gözlemli koşul kombinasyonları;
- feature/lag/threshold taramasından doğan çoklu deneme;
- gelecek bilgisi sızıntısı;
- veri eksikleri ve borsa mikro yapısı farklılıkları.

Paninski'nin IID kurulumundaki sonuçları bağımlı piyasa serisine doğrudan taşınamaz; zaman bağımlılığını hesaba katan tahmin ve belirsizlik yöntemleri ayrıca araştırılmalıdır.

## 9. Momentum Radar için taslak ölçüm soruları

Ampirik aşamaya geçildiğinde, önceden tanımlanmış ve yalnızca o anda bilinen değişkenlerle:

1. Getiri sembollerinin marjinal entropisi ile entropy rate'i ne kadar farklı?
2. Geçmiş fiyat bilgisi sonrası hacim, işlem sayısı veya taker akışı gelecek getiriye koşullu ilave bilgi taşıyor mu?
3. Bu ilave bilgi BTC rejimi ve piyasa breadth koşulları altında değişiyor mu?
4. MI/CMI farklı sembolleştirme, pencere ve tahmincilerde korunuyor mu?
5. Sonuçlar zaman sıralı örneklem dışı dönemde ve uygun null/baseline karşısında ayakta kalıyor mu?
6. Bilgi ölçüsü tahmin dağılımı/kalibrasyonu veya ekonomik fayda sağlıyor mu; işlem maliyetleri sonrasında da anlamlı mı?

Bu sorular araştırma planıdır; sonuç veya sinyal değildir.

## 10. Kanıt sınıfları

### Kaynak temelli
- Shannon (1948), sürekli süreçte ardışık örneklerin ortak yoğunluğu üzerinden örnek başına entropi tanımlar; ergodik ensemble ve zaman başına entropi kavramlarını ele alır.
- Cover & Thomas (2006), durağan süreç entropy rate'ini blok entropisinin örnek başına büyüme hızı olarak tanımlar; Markov zincirinde özel formülü verir.
- Cover & Thomas, mutual information'ı entropi azalması ve ortak dağılımın marjinal çarpımından KL ayrışımı olarak açıklar; simetri, bağımsızlık ve data-processing eşitsizliğini verir.
- Cover & Thomas, koşullu mutual information'ın bazı koşullarda koşulsuz mutual information'dan büyük olabileceğini örnekler.
- Paninski (2003), sonlu örneklem entropi/MI tahmininin yanlılık ve güven aralığı risklerini inceler.

### Araştırma yorumu
- Hacmin gelecek getiriye ilave bilgi taşıyıp taşımadığını incelemek için koşullu MI, yalnızca fiyat-hacim korelasyonundan daha uygun bir kavramsal sorudur.
- Entropy rate, marjinal entropinin gizlediği zamansal bağımlılığı araştırmak için uygun niceliktir.
- Bilgi ölçüsü ile örneklem dışı tahmin performansı ve ekonomik fayda farklı kanıt katmanlarıdır.

### Henüz doğrulanmamış
- Bu ölçülerin herhangi bir kripto varlıkta erken hareket, yön, büyüklük, devamlılık veya çıkış zamanlaması için faydalı olduğu.
- Hangi ölçünün, pencerenin, sembolleştirmenin veya tahmincinin en iyi olduğu.
- Herhangi bir eşik, birleşik skor veya strateji.

## 11. Kaynakça

- Shannon, C. E. (1948). “A Mathematical Theory of Communication.” Bell System Technical Journal, 27, 379–423, 623–656. Özellikle Part III, §§20–21. https://www.cs.yale.edu/homes/yry/readings/general/shannon1948.pdf
- Cover, T. M., & Thomas, J. A. (2006). Elements of Information Theory, 2nd ed. Wiley. Chapters 2 and 4. https://doi.org/10.1002/047174882X
- Paninski, L. (2003). “Estimation of Entropy and Mutual Information.” Neural Computation, 15(6), 1191–1253. https://doi.org/10.1162/089976603321780272 ; https://www.cns.nyu.edu/pub/lcv/paninski-infoEst-2003.pdf

## 12. Proje sınırları

Bu çalışma Phase 0.3'ü yeniden açmaz, Phase 1 evrenini değiştirmez, veri edinim izni oluşturmaz, kripto verisi üzerinde ampirik test başlatmaz, işlem sinyali/eşik/skor/strateji üretmez ve OKX CryptoScalp Pro'ya müdahale etmez.
