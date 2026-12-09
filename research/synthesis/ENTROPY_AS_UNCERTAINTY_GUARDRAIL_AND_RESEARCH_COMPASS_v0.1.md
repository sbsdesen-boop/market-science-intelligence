# Momentum Radar — Entropi: Belirsizlik Dayanağı ve Araştırma Pusulası v0.1

**Tarih:** 2026-12-10  
**Durum:** Kavramsal ilke ve metodoloji notu. Ampirik test, sinyal veya işlem kuralı değildir.  
**İlişkili kayıtlar:** ENTROPY_RANDOMNESS_INFORMATION_AND_MARKET_STATE_RESEARCH_FRAME_v0.1; Q-032–Q-037; D-CAND-11; S0–S8.

## 1. Araştırma ilkesi

Entropi, Momentum Radar için düşman veya kaçınılması gereken bir engel değil; belirsizliği açıkça hesaba katmayı, ölçüm sınırlarını kabul etmeyi ve aşırı güveni frenlemeyi sağlayan temel matematiksel dayanaklardan biridir.

Bu ilke, entropinin her şeyi açıkladığı veya her piyasa davranışının tek bir entropi sayısına indirgenebileceği iddiasını içermez.

**Çalışma ilkesi:** Belirsizliği saklama; tanımla, ölçmeye çalış, ölçüm hatasını ayır, karşılaştır ve kalan bilinmeyeni kayda geçir.

## 2. Rastlantı ve entropi arasındaki doğru ilişki

“Rastlantı entropinin yansımasıdır” ifadesi araştırma sezgisi olarak verimli olabilir; fakat matematiksel olarak dikkatli kullanılmalıdır.

- Rastlantısallık, bir süreç veya modelin olasılıksal yapısıyla ilgilidir.
- Shannon entropisi, tanımlı bir ayrık olasılık dağılımındaki ortalama bilgi belirsizliğini ölçer.
- Entropi rastlantının kendisi değildir; her rastlantısal süreç aynı entropiye sahip değildir.
- Entropi değeri, seçilen değişken, sembolleştirme, örneklem, zaman ölçeği ve olasılık modeline bağlıdır.
- Deterministik bir sistem de sınırlı gözlem, karmaşık dinamikler veya kaba veri temsili altında belirsiz görünebilir.
- Yüksek entropi, otomatik olarak tahmin imkânsızlığı; düşük entropi, otomatik olarak tahmin edilebilirlik veya yönsel avantaj anlamına gelmez.

Dolayısıyla “rastlantı” etiketi, null model ve gözlem sınırları belirtilmeden nihai açıklama olarak kullanılmayacaktır.

## 3. Entropinin araştırmadaki dört koruyucu işlevi

### 3.1 Aşırı güveni frenlemek
Bir örüntü bulduğumuzda, bunun örneklem tesadüfü, veri artefaktı, rejim karışımı veya model seçimi sonucu olup olmadığını sorgulatır.

### 3.2 Bilgi kaybını görünür kılmak
Fiyatı tek başına incelemek yerine getiri, hacim, işlem sayısı, emir akışı, likidite ve çapraz-varlık katmanlarının farklı bilgi taşıyabileceğini hatırlatır.

### 3.3 Ölçek ve koşul bağımlılığını kabul etmek
Bir ilişkide 5 dakikalık ölçekte görülen yapı 1 saat veya 1 günlük ölçekte kaybolabilir. Tek evrensel pencere varsayılmaz.

### 3.4 Bilinmeyeni dürüstçe korumak
Ölçülemeyen veya kamu verisinden gözlenemeyen değişkenler “yok” sayılmaz. Latent mekanizma, proxy ve doğrudan gözlem birbirinden ayrılır.

## 4. Dört ayrı belirsizlik katmanı

| Katman | Soru | Örnek |
|---|---|---|
| Süreç belirsizliği | Tanımlı süreçte sonuçların değişkenliği ne? | Getiri sembollerinin olasılık dağılımı |
| Model belirsizliği | Seçtiğimiz model yanlış veya eksik olabilir mi? | IID varsayımı altında bağımlı getirileri modellemek |
| Ölçüm belirsizliği | Verimiz gerçek süreci ne kadar temsil ediyor? | Eksik trade, venue farkı, hacim metodolojisi |
| Bilgi/ufuk belirsizliği | Mevcut bilgi hangi ufuk için anlamlı? | 5 dakikalık yapı 24 saatlik hedefte kaybolabilir |

Bu katmanlar tek bir entropi sayısında birleştirilmeyecektir.

## 5. Her entropi çalışması için zorunlu kayıt şablonu

Bir entropi ölçüsü araştırmaya alınmadan önce aşağıdaki alanlar tanımlanmalıdır:

1. Ölçünün tam adı ve matematiksel tanımı.
2. Gözlenen seri ve ekonomik/istatistiksel anlamı.
3. Örnek uzayı veya sembolleştirme kuralı.
4. Örnekleme frekansı ve zaman damgası standardı (UTC).
5. Pencere uzunluğu ve gerekçesi.
6. Tahminci ve sonlu örneklem davranışı.
7. Sıfır değerler, eşitlikler (ties), eksik veriler ve uç değerlerin işlenmesi.
8. Kullanılan null model ve hangi özellikleri koruduğu.
9. Rejim koşullandırması ve point-in-time bilgi sınırı.
10. Karşılaştırılacağı basit referans ölçüler.
11. Betimleyici mi, tahmin edici mi, nedensel mi olduğu.
12. Başarısızlık koşulları ve yanlışlama yaklaşımı.

Bu alanlar tanımlanmadan üretilen entropi sayısı, araştırma kanıtı değil keşif amaçlı taslak olarak etiketlenir.

## 6. Null model disiplini

“Rastlantıdan farklı” demek için önce hangi özelliklerin rastlantısal referansta korunacağını belirlemek gerekir.

- IID shuffle: marjinal dağılımı yaklaşık korur, sıralı bağımlılığı bozar.
- Block shuffle/bootstrap: seçilen blok içi yapıyı kısmen korur; blok uzunluğu kritik seçimdir.
- Spektral/faz surrogate: belirli spektral özellikleri koruyup faz ilişkilerini değiştirir.
- Rejim koşullu karşılaştırma: benzer koşullar içinde karşılaştırır; rejim etiketi yalnızca o anda bilinebilen bilgiyle oluşturulmalıdır.

Hiçbiri “rastlantının evrensel modeli” değildir. Her karşılaştırma yalnızca açıkça belirttiği null varsayımına göre yorumlanır.

## 7. Momentum Radar için yanlış çıkarım yasakları

Aşağıdaki eşitlikler kanıt olmadan kurulmayacaktır:

- Düşük entropi = yükseliş.
- Yüksek entropi = düşüş veya kaos.
- Düşük spektral entropi = döngü bulundu.
- Permutation entropy düşüşü = hareket başlayacak.
- Transfer entropy = nedensellik kanıtlandı.
- İstatistiksel bilgi = işlem avantajı.
- Örüntü tekrar etti = evrensel yasa.
- Ölçülemiyor = mekanizma yok.

Bir ölçünün tahmin katkısı iddia edilecekse basit fiyat/getiri/volatilite/hacim/rejim referanslarına ek katkısı kronolojik, sızıntısız ve ufuk bazlı değerlendirmeyle gösterilmelidir. Ekonomik değer iddiası ayrıca maliyet, spread, slippage, gecikme ve kapasiteyi gerektirir. Bu belge test başlatmaz.

## 8. S0–S8 ile ilişki

Entropi, S0–S8'in evre adı veya evreyi tek başına belirleyen sınıflandırıcı değildir. Her durum için birden fazla serinin entropi yapısı ayrı ayrı incelenebilir. Aynı anda getiri işareti entropisi azalırken işlem büyüklüğü veya varlıklar arası breadth entropisi artabilir. Bu çelişki değil, farklı gözlem nesneleridir.

Özellikle S6 (daralma/yorulma) için şu soru açık tutulur: Fiyat ilerlemeyi sürdürürken yönlü akış, likidite yenilenmesi veya piyasa genişliği serilerinin bilgi yapısı değişiyor mu? Bu değişim fiyatın gelecekteki devamı/çözülmesi hakkında ek bilgi taşıyor mu? Henüz bilinmiyor.

## 9. Kanıt sınıflandırması

**Kaynak temelli kuramsal dayanak:** Shannon'ın iletişim kuramı entropiyi tanımlı olasılık dağılımı ve bilgi belirsizliği bağlamında kurar. Bandt–Pompe ordinal örüntülerden permutation entropy yaklaşımını tanımlar. Schreiber transfer entropy ile koşullu bilgi aktarımını ele alır. Paninski sonlu örneklem entropi ve mutual information tahmininde tutarlılık ve yanlılık sorunlarını inceler.

**Araştırma yorumu:** Bu kavramlar piyasa verisinde farklı seriler, temsiller ve zaman ölçekleri için ayrı ayrı ele alınmalıdır. Entropi, belirsizlik disiplininin önemli bir aracıdır; tüm belirsizlik katmanlarının tek ölçüsü değildir.

**Henüz doğrulanmamış:** Bu ölçülerin Momentum Radar kohortunda erken hareket, devam, zayıflama veya yeniden aktivasyon için ek bilgi taşıdığına dair ampirik kanıt yoktur.

## 10. Sonraki araştırma adımları

1. Shannon'ın özgün metnini bölüm bölüm incele: kaynakta tanımlanan nicelik, varsayım ve kapsamı kaydet.
2. Termodinamik entropi ile bilgi kuramsal entropinin tarihsel/matematiksel bağını ayrı kaynaklarla incele; benzetmeyi özdeşlik gibi sunma.
3. Shannon, permutation, spectral, conditional ve transfer entropy için ayrı kaynak kartları oluştur.
4. Entropi tahmincilerinin örneklem uzunluğu, bağımlılık, durağan olmama ve sembol tasarımına duyarlılığını karşılaştır.
5. Bağımsız red-team ile yanlış çıkarım zincirlerini sorgula.
6. Ancak kaynak/doktrin olgunluğu ve veri hakları/kalite kapıları tamamlandıktan sonra ampirik tasarım gündeme alınır.

## 11. Proje sınırları

Bu not Phase 0.3'ü yeniden açmaz, Phase 1 evrenini değiştirmez, veri edinim yetkisi oluşturmaz, sinyal/eşik/skor/strateji tanımlamaz ve OKX CryptoScalp Pro'ya müdahale etmez.

## Kaynakça

- Shannon, C. E. (1948). “A Mathematical Theory of Communication.” *Bell System Technical Journal*, 27(3), 379–423; 27(4), 623–656. https://doi.org/10.1002/j.1538-7305.1948.tb01338.x ; https://doi.org/10.1002/j.1538-7305.1948.tb00917.x
- Bandt, C., & Pompe, B. (2002). “Permutation Entropy: A Natural Complexity Measure for Time Series.” *Physical Review Letters*, 88, 174102. https://doi.org/10.1103/PhysRevLett.88.174102
- Schreiber, T. (2000). “Measuring Information Transfer.” *Physical Review Letters*, 85(2), 461–464. https://doi.org/10.1103/PhysRevLett.85.461
- Paninski, L. (2003). “Estimation of Entropy and Mutual Information.” *Neural Computation*, 15(6), 1191–1253. https://doi.org/10.1162/089976603321780272
