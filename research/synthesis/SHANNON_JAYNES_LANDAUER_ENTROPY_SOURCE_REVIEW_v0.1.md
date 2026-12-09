# Momentum Radar — Shannon, Jaynes ve Landauer: Entropi Kavramının Kaynak Temelli Ayrıştırılması v0.1

**Tarih:** 2026-12-10  
**Durum:** Birincil kaynaklara dayalı kavramsal inceleme; kripto verisi üzerinde ampirik test veya sinyal doğrulaması değildir.  
**Bağlantılar:** ENTROPY_RANDOMNESS_INFORMATION_AND_MARKET_STATE_RESEARCH_FRAME_v0.1.md; ENTROPY_AS_UNCERTAINTY_GUARDRAIL_AND_RESEARCH_COMPASS_v0.1.md; Doctrine Notebook D-CAND-11; Q-032–Q-037.

## 1. Amaç ve kapsam

Bu not, “entropi” kelimesinin bilgi kuramı, istatistiksel mekanik ve fiziksel bilgi işleme bağlamlarında nasıl kullanıldığını birbirine karıştırmadan incelemek için hazırlanmıştır.

Üç temel kaynak hattı ele alınır:

1. Claude E. Shannon (1948): olasılık dağılımı, mesaj/sembol belirsizliği, stokastik kaynak ve iletişim.
2. E. T. Jaynes (1957): maksimum entropi ilkesi ve kısmi bilgi altında olasılık dağılımı kurma; istatistiksel mekaniğin çıkarımsal yorumu.
3. Rolf Landauer (1961), ayrıca Bérut ve arkadaşları (2012): mantıksal geri döndürülemezlik, fiziksel süreç ve ısı yayılımı arasındaki ilişki.

Bu kaynaklar, entropinin tek ve bağlamdan bağımsız bir “rastlantı miktarı” olduğunu söylemek için kullanılmayacaktır.

## 2. Shannon (1948): entropi neyin ölçüsüdür?

### 2.1 İletişim kuramındaki nesne

Shannon çalışmasının başlangıcında iletişim problemini, bir noktada seçilen mesajın başka bir noktada yeniden üretilmesi olarak kurar. Mühendislik açısından mesajın anlamsal içeriğini değil, mümkün mesajlar kümesinden hangisinin seçildiğini ve kanalın bu mesajı nasıl taşıdığını matematiksel olarak ele alır.

Bu ayrım Momentum Radar için önemlidir: Bir fiyat/getiri dizisine entropi uyguladığımızda ilk elde ölçtüğümüz şey, piyasanın “anlamı”, yatırımcı niyeti veya ekonomik mekanizması değildir. Önce tanımladığımız sembol dizisinin olasılık yapısıdır.

### 2.2 Olasılık modeli ve stokastik süreç

Shannon, ardışık sembollerin olasılıklarının önceki sembollere bağlı olabileceğini açıkça ele alır. Bir olasılık yasasına göre sembol dizisi üreten fiziksel sistem veya matematiksel model stokastik süreç olarak tanımlanır. Dolayısıyla:
- Rastlantısal süreç kavramı olasılık yapısı üzerinden kurulur.
- Bağımsız ve özdeş dağılımlı (IID) süreç, olası süreçlerin yalnızca özel bir türüdür.
- Ardışık bağımlılık, geçiş olasılıkları veya daha uzun geçmiş koşullarıyla temsil edilebilir.

Bu, araştırma çerçevemizdeki temel ayrımı destekler: Bir serinin rastlantısallığını tartışmadan önce hangi olasılık modelinin ve hangi gözlem dizisinin söz konusu olduğu belirtilmelidir.

### 2.3 Shannon entropisi ve koşullu entropi

Ayrık olasılık dağılımı için Shannon'ın tanımladığı nicelik:

\[
H(X)=-\sum_i p(x_i)\log p(x_i)
\]

Logaritma tabanı ölçü birimini belirler. Taban 2 kullanılırsa birim bit olur.

Shannon ayrıca ortak ve koşullu entropiyi tanımlar. Koşullu entropi, başka bir değişken biliniyorken hedef değişkende kalan ortalama belirsizliği ifade eder:

\[
H(Y\mid X)=H(X,Y)-H(X)
\]

Bu nedenle tek değişkenli entropi ile koşullu entropi farklı araştırma sorularına yanıt verir. Örneğin:
- Getiri işareti dizisinin kendi belirsizliği nedir?
- Önceki getiri durumu bilindiğinde sonraki getiri işaretinde ne kadar belirsizlik kalır?
- Hacim veya işlem aktivitesi sınıfı bilindiğinde sonraki getiri sembolündeki belirsizlik azalıyor mu?

Son soru yalnızca koşullu istatistiksel ilişkiyi tarif eder; tek başına nedensellik veya işlem avantajı kanıtlamaz.

### 2.4 Entropi oranı ve zaman bağımlılığı

Shannon, sonlu durumlu kaynakta her durumun geçiş entropisini ve durum olasılıklarıyla ağırlıklandırılmış kaynak entropisini tanımlar. Ayrıca daha uzun sembol blokları ve geçmişe koşullu olasılıklar üzerinden kaynak yapısını tartışır.

Bu yaklaşım, tek bir pencere histogramından hesaplanan marjinal entropi ile zaman sıralamasını dikkate alan kaynak entropisi/entropi oranının aynı şey olmadığını gösterir. Aynı sembol frekanslarına sahip iki seri, farklı sıralı bağımlılıklara sahip olabilir.

### 2.5 Shannon kaynağının desteklediği ve desteklemediği çıkarımlar

**Kaynağın doğrudan desteklediği:**
- Entropi, tanımlı olasılık dağılımına bağlı matematiksel bir niceliktir.
- Stokastik kaynaklar ardışık semboller üretebilir; bağımlılıkları olasılık modeliyle temsil edilebilir.
- Koşullu entropi, ek bilgi bilindiğinde kalan belirsizliği ölçer.
- Entropi ve entropi oranı, sembol başına veya zaman başına tanımlanabilir.

**Kaynağın tek başına desteklemediği:**
- Düşük entropinin fiyat artışı anlamına geldiği.
- Yüksek entropinin piyasa kaosu veya çöküşü anlamına geldiği.
- Entropi değişiminin bir hareketin nedeni olduğu.
- Entropi ölçüsünün kârlı işlem sinyali sağladığı.
- Bir piyasa serisinin tek ve bağlamdan bağımsız “gerçek entropisi” bulunduğu.

## 3. Jaynes (1957): maksimum entropi ve bilgi sınırı

Jaynes, bilgi kuramını kısmi bilgi temelinde olasılık dağılımları kurmak için bir çıkarım ilkesi olarak ele alır. Maksimum entropi tahminini, verilen bilgilerle uyumlu ve eksik bilgi konusunda mümkün olduğunca az ek varsayım yapan dağılım olarak açıklar.

Buradaki kritik nokta şudur: Maksimum entropi ilkesi, doğada her sistemin “maksimum entropiye gitmek istediği” şeklinde basit bir piyasa yasası değildir. Jaynes'in ele aldığı kullanımda, eldeki kısıtlar altında olasılık dağılımı seçmeye ilişkin bir çıkarım yöntemidir.

Jaynes ayrıca istatistiksel mekaniğin fiziksel ve istatistiksel yönlerinin ayrıştırılabileceğini savunur. Bu, termodinamik entropi ile bilgi kuramsal entropi arasında ilişki kurulabileceğini, fakat hangi düzeyde fiziksel model ve hangi düzeyde istatistiksel çıkarım yapıldığının açık tutulması gerektiğini gösterir.

**Momentum Radar için sonuç:** Veri eksik olduğunda maksimum entropi yaklaşımı olası bir modelleme/çıkarım çerçevesidir; gözlenmeyen piyasa mekanizmasını keşfetmiş olduğumuz anlamına gelmez. Kullanılan kısıtlar, varsayımlar ve alternatif dağılımlar açıkça kaydedilmelidir.

## 4. Landauer (1961): bilgi ile fiziksel süreç arasındaki bağ

Landauer, bilgisayar işlemlerinde mantıksal geri döndürülemezliğin fiziksel geri döndürülemezlikle ilişkisini ve bunun ısı yayılımı gerektiren sonuçlarını inceler. Özellikle bilgi silme/resetleme gibi işlemlerin fiziksel bir aygıtta enerji ve entropi değişimleriyle bağlantısını ele alır.

Bu çalışma, bilgi ile fiziksel dünya arasında gerçek ve ölçülebilir bağlantılar kurulabileceğini gösteren önemli bir köprüdür. Ancak buradan “finansal piyasada hesaplanan Shannon entropisi doğrudan termodinamik ısı/enerji ölçer” sonucu çıkmaz. Landauer'ın konusu fiziksel olarak gerçekleştirilmiş bilgi işleme ve mantıksal işlemlerdir; finansal zaman serisi istatistiği değildir.

Bérut ve arkadaşlarının 2012 deneysel çalışması, tek bitlik bellek modelinde Landauer sınırını deneysel olarak inceleyip doğruladığını raporlamıştır. Bu, bilgi-termodinamik bağlantının yalnızca mecazi olmadığını destekler; yine de piyasa entropisine otomatik fiziksel yorum kazandırmaz.

## 5. Üç kaynak hattının karşılaştırması

| Kaynak | Temel nesne | Entropinin rolü | Momentum Radar'a aktarılabilecek ders | Aktarılamayacak kısa yol |
|---|---|---|---|---|
| Shannon (1948) | Mesaj/sembol olasılık dağılımı ve stokastik kaynak | Bilgi belirsizliği ve kaynak bilgi oranı | Seri, sembolleştirme, olasılık modeli ve bağımlılık tanımlanmalı | Entropi = piyasanın tüm rastlantısı |
| Jaynes (1957) | Kısmi bilgi altında olasılık dağılımı | Maksimum entropi ile en az ek varsayım yapan çıkarım | Eksik bilgi ve model seçimi açıkça yazılmalı | Maksimum entropi = doğanın/piyasanın evrensel davranış yasası |
| Landauer (1961) | Fiziksel bilgi işleme ve mantıksal geri döndürülemezlik | Fiziksel entropi/ısı yayılımıyla ilişki | Bilgi ve fiziksel süreç arasında belirli koşullarda gerçek bağlar olabilir | Finansal serideki Shannon sayısı = fiziksel termodinamik entropi |

## 6. Momentum Radar için kavramsal sonuçlar

1. **Önce nesne:** Fiyat seviyesi, getiri, getiri işareti, hacim, işlem sayısı, taker akışı ve emir defteri farklı gözlem nesneleridir. Bunların entropileri birbirinin yerine geçmez.
2. **Önce olasılık modeli:** Marjinal dağılım mı, geçiş olasılığı mı, koşullu dağılım mı, sürekli yoğunluk mu kullanıldığı açıklanmalıdır.
3. **Sıra bilgisini koru:** Histogram entropisi sembol frekanslarını özetler; sıralı bağımlılığı tek başına yakalamaz.
4. **Ölçüm ve mekanizmayı ayır:** Entropi sayısı gözlenen serinin istatistiksel özelliğidir; yatırımcı niyeti, likidite sağlayıcı davranışı veya nedensel katalizörün doğrudan ölçümü değildir.
5. **Maksimum entropiyi doğru konumlandır:** Kısmi bilgi altında model kurma yaklaşımıdır; eksik gözlemleri gerçek veri gibi tamamlamaz.
6. **Termodinamik bağlantıyı abartma:** Bilgi ve fiziksel entropi belirli teorik/operasyonel koşullarda bağlanabilir; her istatistiksel entropi hesabı fiziksel entropi ölçümü değildir.
7. **Karşılaştırma şart:** Entropi ölçüsü ancak aynı veri temsili, örnekleme, pencere ve rejim koşullarında uygun baselines/null modeller karşısında yorumlanmalıdır.

## 7. Kaynak temelli bulgu, araştırma yorumu ve açık soru

### Kaynak temelli bulgu
- Shannon (1948), entropiyi tanımlı olasılık dağılımı ve bilgi kaynağı bağlamında kurar; bağımlı sembol süreçlerini ve koşullu entropiyi açıkça ele alır.
- Jaynes (1957), maksimum entropiyi kısmi bilgi altında olasılık dağılımı kurma/çıkarım ilkesi olarak kullanır ve fiziksel-istatistiksel yönlerin ayrımını tartışır.
- Landauer (1961), mantıksal geri döndürülemezliğin fiziksel süreç ve ısı yayılımıyla bağlantısını inceler.
- Bérut ve arkadaşları (2012), Landauer sınırını tek bitlik bellek düzeneğinde deneysel olarak doğruladıklarını raporlar.

### Araştırma yorumu
Bu üç yaklaşım birbirine bağlanabilir, ancak tek kavrama indirgenemez. Momentum Radar'da entropi, öncelikle açıkça tanımlanmış veri serisinin olasılık/bağımlılık yapısına ilişkin bir ölçü ailesi olarak ele alınmalıdır. Daha geniş fiziksel yorum ancak ayrı bir mekanizma ve gözlem modeli kurulursa tartışılabilir.

### Açık ve henüz test edilmemiş sorular
- Aynı marjinal dağılıma sahip ancak farklı sıralı bağımlılık taşıyan piyasa serilerinde hangi entropi ölçüleri ayrım yapabilir?
- Koşullu entropi, fiyat/getiri belirsizliğini hacim, trade count, taker akışı veya breadth bilgisi eklendiğinde hangi rejimlerde azaltır?
- Bu azalma basit baseline'ların ötesinde, geleceğe dönük ve kronolojik dış örneklemde kararlı bilgi taşır mı?
- Gözlenen entropi değişimi piyasa durumundan mı, sembolleştirme/pencere/örnekleme kararından mı kaynaklanır?
- Kamuya açık OHLCV verisi, bu soruların hangi bölümünü yanıtlamaya yeter; hangileri emir defteri veya işlem düzeyi veri gerektirir?

Bu sorular açık kalır. Bu belge test başlatmaz ve hiçbir ölçüyü sinyal olarak kabul etmez.

## 8. Kaynakça

- Shannon, C. E. (1948). “A Mathematical Theory of Communication.” *Bell System Technical Journal*, 27(3), 379–423; 27(4), 623–656. https://doi.org/10.1002/j.1538-7305.1948.tb01338.x ; https://doi.org/10.1002/j.1538-7305.1948.tb00917.x
- Jaynes, E. T. (1957). “Information Theory and Statistical Mechanics.” *Physical Review*, 106, 620–630. https://doi.org/10.1103/PhysRev.106.620
- Landauer, R. (1961). “Irreversibility and Heat Generation in the Computing Process.” *IBM Journal of Research and Development*, 5(3), 183–191. https://doi.org/10.1147/rd.53.0183
- Bérut, A., et al. (2012). “Experimental verification of Landauer’s principle linking information and thermodynamics.” *Nature*, 483, 187–189. https://doi.org/10.1038/nature10872
