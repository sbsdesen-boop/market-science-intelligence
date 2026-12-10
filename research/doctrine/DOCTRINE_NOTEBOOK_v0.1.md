# Momentum Radar — Doktrin Not Defteri
**Sürüm:** v0.1  
**Tarih:** 2026-12-10  
**Durum:** Taslak / yaşayan kayıt. Bu belge tamamlanmış doktrin değildir.  
**Amaç:** Kitaplardan, bilimsel literatürden ve veri deneylerinden gelen ilkeleri izlenebilir şekilde biriktirmek; yalnızca kanıt ve yanlışlama incelemesinden geçenleri daha sonra doktrine yükseltmek.

## 1. Doktrin kabul süreci
Her aday ilke aşağıdaki aşamalardan geçer:
1. **Aday:** Kaynakta veya araştırma tartışmasında önerildi; henüz doğrulanmadı.
2. **Operasyonel tanım:** Ölçülebilir, belirsiz olmayan bir tanım yazıldı.
3. **Test tasarımı:** Veri evreni, hedef, karşılaştırma, dönem, metrik ve yanlışlama koşulu belirlendi.
4. **Test edildi:** Kod, veri sürümü ve sonuç kaydedildi; bu aşama tek başına kabul anlamına gelmez.
5. **Tekrarlanabilir:** Farklı dönem/varlık/rejim veya bağımsız kaynakta yeniden sınandı.
6. **Doktrine kabul / reddedildi / askıda:** Kanıt ağırlığı, sınırlar ve karşı kanıtla karar verildi.

Bir kitapta yazması veya tek bir başarılı örnek, doktrin kabulü için yeterli değildir. Her madde kaynak, sürüm/sayfa-bölüm, kanıt sınıfı, test kimliği, sınırlama ve son gözden geçirme tarihini taşımalıdır.

## 2. Aday ilkeler

| ID | Aday ilke | Kaynak | Durum | Yanlışlama / test gereği |
|---|---|---|---|---|
| D-CAND-01 | Model/özellik seçmeden önce seriyi grafiklerle keşfet ve veri anomalilerini gör. | FPP3 Ch.2 | Aday | Görsel inceleme sonrası tespit edilen anomali/örüntülerin bağımsız veri kalite ve istatistik testleriyle doğrulanması. |
| D-CAND-02 | Trend-cycle, mevsimsellik ve kalan bileşeni ayır; çoklu mevsimselliği ancak veri destekliyorsa kullan. | FPP3 Ch.3, Ch.13 | Aday | UTC saat/gün etkileri varlık ve dönem bazında test edilir; ileri dönemlerde kararlılık aranır. |
| D-CAND-03 | Zaman serisi özellikleri sayısal özetlerdir; dış örneklem değeri kanıtlanmadan sinyal değildir. | FPP3 Ch.4 | Aday | Özellik, basit baseline ve eşleştirilmiş kontrolle kronolojik dış örneklemde karşılaştırılır. |
| D-CAND-04 | Aykırı gözlemi, veri hatası mı gerçek piyasa olayı mı sınıflandırmadan silme/düzeltme. | FPP3 Ch.13 | Aday | Ham kaynak çapraz kontrolü; gerçek olay/bozuk kayıt etiketlemesi; ham değer korunur. |
| D-CAND-05 | Eksik veriyi doldurmadan önce eksikliğin nedenini ve örüntüsünü araştır. | FPP3 Ch.13 | Aday | Feed arızası, borsa duruşu, listeleme/delist, likidite ve gerçek sıfır işlem durumları ayrıştırılır. |
| D-CAND-06 | Farklı tahmin ufuklarının hatalarını birbirine karıştırma; ufuk bazında değerlendir. | FPP3 Ch.13 | Aday | 5m/15m/1h/6h/24h sonuçları ayrı raporlanır; sabit ufuk ve rolling-origin testleri yapılır. |
| D-CAND-07 | Tahmin birleştirmesinin yararını varsayma; tekil ve basit modellerle karşılaştır. | FPP3 Ch.13 | Aday | Kombinasyon, tekil modeller ve baselines ile aynı dış örneklem/maliyet koşulunda kıyaslanır. |
| D-CAND-08 | ACF özelliklerini düzey, getiri, fark ve mevsimsel fark serilerinde ayrı tanımla; otokorelasyonu yön tahmini sayma. | FPP3 Ch.4.2 | Aday | Her dönüşüm için matched-control ve kronolojik dış örneklem katkısı ölçülür; durağanlık ve pencere duyarlılığı raporlanır. |
| D-CAND-09 | STL trend/mevsimsellik gücü ve remainder özelliklerini yalnızca sabitlenmiş ayrıştırma ayarlarıyla karşılaştır. | FPP3 Ch.4.3 | Aday | Pencere/period/robust ayar duyarlılığı ve ileri dönem kararlılığı test edilir; olay öncesi bilgi sızıntısı engellenir. |
| D-CAND-10 | Seviye, varyans ve dağılım kayması özelliklerini olası rejim değişimi tanımlayıcıları olarak test et; tek başına erken sinyal sayma. | FPP3 Ch.4.4 | Aday | Tek yönlü kayan pencerelerle tespit gecikmesi, yanlış alarm oranı ve dış örneklem katkısı ölçülür. |
| D-CAND-11 | Hurst, spektral entropi, ACF/PACF ve ARCH özelliklerini gürültü/yapı tanımlayıcıları olarak ele al; tahmin gücünü ayrıca kanıtla. | FPP3 Ch.4.4 | Aday | Kısa pencere belirsizliği, rejim/varlık ayrımı, matched controls, baseline kıyası ve çoklu test düzeltmesi uygulanır. |

## 3. Önceden kayıtlı temel araştırma ilkeleri
- UTC zaman standardı ve kaynak/quote/volume ayrımı korunur.
- Günlük kapanış olayları intraday olaylardan ayrı sınıflandırılır.
- Tam piyasa taraması yapılmadıysa kapsam iddiası büyütülmez.
- Doğrulanmış bulgu, araştırma hipotezi ve veri eksikliği birbirinden ayrılır.
- Korelasyon, zaman birlikteliği veya haber eşleşmesi nedensellik diye sunulmaz.
- %20 günlük olay eşiği tarihsel vaka etiketidir; erken hareket tespiti için zorunlu sinyal eşiği değildir.
- Momentum Radar bulguları OKX CryptoScalp Pro'ya otomatik aktarılmaz; proje ayrılığı korunur.

## 4. Bağlantılı test kayıtları
- [Test ve Doğrulama Bekleyenler](../phase1/VALIDATION_BACKLOG_v0.1.md)
- [Kaynak inceleme 008 — FPP3 Ch.2–4 ve Ch.13](../book_archives/FULLTEXT_REVIEW_008_HYNDMAN_ATHANASOPOULOS_2021_CH2-4_CH13.md)
- [Kaynak inceleme 009 — FPP3 Ch.4 derinleştirme](../book_archives/FULLTEXT_REVIEW_009_HYNDMAN_ATHANASOPOULOS_2021_CH4_DEEPER.md)

## 5. Yeni adaylar — FPP3 Chapter 5

| ID | Aday ilke | Kaynak | Durum | Yanlışlama / test gereği |
|---|---|---|---|---|
| D-CAND-12 | Residual diagnostics modelin kullanılmamış yapısını incelemek içindir; tek başına model seçimi veya tahmin üstünlüğü kanıtı değildir. | FPP3 Ch.5.4 | Aday | Residual testleri ile kronolojik dış örneklem tahmin başarısını ayrı raporla; residualı temiz modelin baseline'ı yenemediği durumları kaydet. |
| D-CAND-13 | Tahmin noktası/olasılığı belirsizlik ve ufuk bazında kalibrasyon/coverage ile birlikte değerlendirilmelidir. | FPP3 Ch.5.5, 5.8, 5.10 | Aday | 5m/15m/1h/6h/24h için rolling-origin calibration, Brier/log loss ve nominal aralık coverage ölç; rejim bazında sapmayı raporla. |

## 6. Değişiklik günlüğü
- 2026-12-10: İlk doktrin defteri açıldı. D-CAND-01–07 aday statüsünde eklendi. Hiçbiri kabul edilmiş doktrin değildir.

- 2026-12-10: FPP3 Ch.4.1–4.4 derinleştirmesi sonrası D-CAND-08–11 eklendi. Hepsi aday; hiçbirinin kripto verisinde test sonucu yok.

- 2026-12-10: FPP3 Ch.5.4–5.10 hedefli incelemesi sonrası D-CAND-12–13 eklendi; ikisi de aday, ampirik olarak test edilmedi.
- 2026-12-10: Kitap çıkarımlarının uzman rollere dağıtılması için BK-001–BK-010 görev kuyruğu açıldı; bağımsız ajan runtime'ı iddia edilmedi.

## 4. Doktrin inşa sırası — arşiv sentezi önce gelir
**2026-12-10 çalışma kararı:** Doktrin oluşturma süreci, mevcut adayların hemen teste sokulması şeklinde yürütülmeyecektir. Öncelik; eldeki tüm kitap, makale, araştırma, tarihsel olay ve proje arşivinin kaynak kapsamı korunarak incelenmesi, kaynaklar arası karşılaştırılması, aynı görünen kavramların gerçekten aynı şeyi anlatıp anlatmadığının ayrıştırılması, çelişkilerin ve boşlukların kaydedilmesi ve yeni bağlantıların araştırılmasıdır.

Bu nedenle:
- Mevcut D-CAND maddeleri geçici düşünce kayıtlarıdır; nihai doktrin değildir.
- Test listeleri araştırma kuyruğunda bekleyebilir; her yeni fikir için hemen deney başlatmak zorunlu değildir.
- Bir ilke, yalnızca bir kitapta geçtiği veya başka bir ilkeyle yüzeysel olarak örtüştüğü için kabul edilmez.
- Önce kavramsal ve kaynak temelli bütünlük aranır: tanım, kapsam, varsayım, mekanizma, sınır, karşı görüş ve gözlenebilirlik.
- Farklı yazarların aynı kelimeyi farklı anlamlarda kullanması özellikle işaretlenir.
- Kaynaklar arasında çelişki varsa erken uzlaştırma yapılmaz; çelişki açık tutulur ve hangi koşullarda iki görüşün de geçerli olabileceği araştırılır.
- Ancak geniş arşiv incelemesi ve sentez sonucunda özgün doktrin taslağı şekillendiğinde, hangi maddelerin nasıl sınanacağına karar verilir.

Bu sıra, bilimsel sınamayı reddetmez; sınamanın doğru zamanda, doğru soruyla ve olgunlaşmış bir doktrin çerçevesiyle yapılmasını sağlar.

## 5. 2026-12-10 yeni araştırma notu
**FPP3 Chapter 4 cross-source synthesis:** `research/synthesis/FPP3_CH4_FEATURE_FAMILIES_CROSS_SOURCE_SYNTHESIS_v0.1.md`

Bu sentezin ana ayrımı: zaman serisi özellikleri geçmiş gözlemlerin sayısal betimleridir; ekonomik mekanizmaların doğrudan ölçümü veya gelecekteki hareketin otomatik habercisi değildir. ACF/Hurst/entropy/STL/shift gibi aileler, farklı girdiler ve dönüşümler üzerinde farklı soruları tarif eder. Trend gücü gelecekteki getiri yönü değildir; değişim noktası nedensel katalizör değildir; olağandışı özellik profili işlem fırsatı değildir. Tarihsel kaynakların marjinal katılım, likidite, güven, kalabalık davranışı ve spekülatif evre kavramlarıyla bağlantılar kuruldu; ancak OHLCV proxy'lerinin bu mekanizmaları doğrudan ölçtüğü varsayılmadı.

Bu not kavramsal sentezdir; kripto verisi üzerinde hesaplama veya test yapılmamıştır.

## 6. Açık ihtimallerin korunması — 2026-12-10
Önceki sentezlerdeki ihtiyatlı ifadeler kategorik ret olarak okunmayacaktır. Aşağıdaki olasılıklar araştırmaya açık tutulur:
- Yüksek trend gücü, uygun koşullarda sonraki hareketin olasılığı/yönü/büyüklüğü/sürekliliği hakkında bilgi taşıyabilir mi?
- Yüksek Hurst tahmini, doğru seri ve ölçek üzerinde devamlılık/persistans hakkında yardımcı bilgi verebilir mi? Tek başına sinyal değildir; kontrol ve bağlam gerektirir.
- Düşük spektral entropi, bazı koşullarda daha düzenli/örgütlü piyasa durumunu tarif ederek anlamlı olabilir mi? Kârlılık veya yönle eşitlenmez.
- Döngüler veya yarı-döngüsel yapılar belirli rejimlerde var olabilir mi? Anlatı, sezonluk, spektral tepe ve tekrarlanabilir periyodiklik ayrıştırılmalıdır.
- Değişim noktaları haber/aktör kanıtı değildir; fakat olay zaman çizelgesi ve bağımsız kanıtlarla birlikte araştırılabilir.

Ayrıntılı soru kaydı Q-001–Q-012: `research/synthesis/OPEN_RESEARCH_QUESTIONS_AND_AGENT_ASSIGNMENTS_v0.1.md`.

Bu maddeler ne kabul edilmiş doktrin ne de reddedilmiş fikirlerdir. Amaç, arşiv çözümlemesi ilerledikçe hangi koşullarda geçerli olabileceklerini, hangi koşullarda zayıfladıklarını ve risk alanını ne ölçüde daraltabileceklerini anlamaktır.

## 7. İki yönlü belirsizlik ilkesi ve mekanizma odaklı araştırma — 2026-12-10

**Temel ilke:** Bir ihtimali kanıtlanmadı diye reddetmeyeceğiz; mümkün görünüyor diye de doğru kabul etmeyeceğiz.

- Kanıt yokluğu, bir ihtimalin imkânsız olduğunun kanıtı değildir.
- Teorik makullük, tarihsel benzerlik veya tekil vaka doğruluk kanıtı değildir.
- Açık sorular cevap bulunamadığında silinmez; tanımları, alternatif açıklamaları ve gerekli kanıtları geliştirilerek korunur.
- İhtiyat dili, araştırmayı kapatan kategorik ret biçimine dönüştürülemez.
- Olasılık dili, kanıtlanmış bulgu veya kabul edilmiş doktrin gibi sunulamaz.

Yeni karşılaştırmalı çalışma: [Tarihsel Kaynaklar Arası Mekanizma Sentezi](../synthesis/HISTORICAL_MARKET_MECHANISM_CROSS_SOURCE_SYNTHESIS_v0.1.md).

Bu sentez, Kahn, Selden, Straker, Gibson, Withers ve Henderson incelemelerindeki marjinal katılım, beklenti, aracılık, likidite, fiyat oluşumu, kalabalık davranışı, spekülatif evre ve şok kırılganlığı kavramlarını karşılaştırır. Önerilen hareket üretim zinciri geçici araştırma haritasıdır; kabul edilmiş nedensel model değildir.

Araştırma önceliği tek tek göstergelerin toplamı değil; başlangıç koşulları → beklenti/bilgi → dikkat/katılım → emir/sermaye akışı → yürütülebilir likidite/fiyat etkisi → geri besleme → devam/zayıflama/tersine dönüş ilişkilerini açıklayabilen tutarlı bir düşünce sistemi oluşturmaktır.

Q-001–Q-019 açık tutulur. Yeni sorular mevcut soruları kapatmaz. Arşiv karşılaştırması ve kavramsal sentez olgunlaşmadan test aşaması öne alınmaz.

## 8. Disiplinler arası kavramların araştırmaya kabulü ve piyasa morfolojisi — 2026-12-10

**Kullanıcı yönlendirmesiyle eklenen ilke:** Bir kavramın köken alanı finans dışında diye piyasa araştırmasından dışlanamaz. Elektriksel frekans/rezonans, entropi, faz, senkronizasyon, geri besleme ve benzeri kavramlar; literal fiziksel nedensellik iddiası kurmadan matematiksel, istatistiksel veya sistemsel araştırma yapıları olarak kullanılabilir. Review 029'daki elektriksel kavramları piyasa sinyali olarak desteklemeyen ifade daraltılarak okunacaktır: elektriksel mekanizmanın piyasada aynen çalıştığı kanıtlanmış değildir; frekans/rezonans benzeri piyasa yapıları araştırma fikri olarak dışlanamaz.

### 8.1 Frekans, rezonans ve entropi
- **Frekans/periodiklik:** Getiri, fiyat, hacim, volatilite, işlem akışı ve emir defteri durumlarında spektral tepe, wavelet ölçekleri, ACF, periyot kararlılığı ve faz ilişkileri incelenebilir.
- **Rezonans-benzeri tepki:** Belirli bir piyasa ritmi/zaman ölçeği ile dışsal akış, dikkat şoku, likidite koşulu veya içsel geri besleme hizalandığında fiyat/volatilite/akış tepkisinin büyüyüp büyümediği araştırılabilir. Bu, elektriksel rezonansın fiziksel olarak piyasada gerçekleştiği iddiası değildir.
- **Entropi:** Shannon, spectral, permutation, sample veya başka entropi tanımları ayrı ayrı tanımlanmalıdır. Girdi, ayrıklaştırma, pencere, estimator, örneklem uzunluğu, durağanlık ve surrogate/null karşılaştırması belirtilmeden entropi ifadesi yeterli değildir.
- **Ani değişim yorumu:** Bu yapılar ani fiyat değişimi, hızlanma, senkronizasyon, istikrarsızlık veya tepki büyümesiyle ilişkili olabilir mi sorusu AÇIK tutulur. Veri örnekleme, borsa etkisi, ortak piyasa şoku ve mekanik periyodiklik gibi alternatifler de korunur.
- Hiçbiri henüz doğrulanmış Momentum Radar sinyali veya kabul edilmiş doktrin değildir.

### 8.2 Piyasa grafiği ve emir defteri morfolojisinden olası davranış/niyet çıkarımı
Hawkins ve Blackford/Newcomb'daki insan görünüşü/fizyonomi iddiaları bilimsel kabul edilmez. Ancak piyasanın gözlenebilir dış görünüşü; mum yapısı, tepe-dip dizileri, hacim profili, spread, emir defteri derinlik şekli, emir ekleme/iptal, likidite yenilenmesi, gerçekleşen işlemler ve order-flow imbalance üzerinden araştırılabilir.

Bu gözlemlerden agresif/aceleci alım-satım, pasif absorpsiyon, likidite sağlama/çekilmesi, birikim/dağıtım benzeri süreçler, envanter ayarlaması, kotasyon geri çekilmesi, momentum takibi veya yanıltıcı emir davranışı olasılığı gibi toplulaştırılmış ve olasılıksal piyasa davranışı hipotezleri üretilebilir. Tek başına iptal veya emir duvarı manipülasyon kanıtı değildir.

Mum grafiği emir akışının kayıplı izdüşümüdür. İzinli ve mevcutsa OHLCV; trade tape, aggressor side, L2/L3 olayları, derinlik, spread, iptal ve gerçekleşme verileriyle karşılaştırılır. Görünen emir gerçek niyet, gizli emir veya belirli katılımcının kimliği olarak yorumlanmaz. Aynı morfoloji farklı mekanizmalardan doğabilir. Niyet kesin psikolojik okuma değil; gözlenebilir imzaya, alternatif açıklamalara, kapsama ve yanlışlama koşuluna bağlı latent davranış hipotezidir.

### 8.3 Hawkins: dikkat → ilgi → karar → eylem
Bu ayrım kavramsal olarak korunur. Piyasaya olası karşılıkları dikkat/arama/sosyal erişim; devam eden etkileşim; emir oluşturma/değiştirme; gerçekleşen işlem olabilir. Bunlar birbirinin yerine geçmez. Sosyal görünürlük yatırım niyeti, emir ise gerçekleşmiş katılım değildir. Her proxy için zaman gecikmesi, örneklem yanlılığı, bot/koordinasyon etkisi, platform kapsamı ve ölçüm hatası incelenir. Satış hunisi yatırımcı davranışına doğrudan eşitlenmez.

### 8.4 Her yeni disiplinler arası fikir için asgari kayıt
1. Korunan kavramsal/matematiksel olasılık.
2. Kanıtlanmamış literal mekanizma veya nedensellik iddiası.
3. Operasyonel tanım ve ölçülebilir proxy.
4. Gerekli veri çözünürlüğü ve kaynak/izin durumu.
5. Alternatif mekanizmalar, karıştırıcılar ve null model.
6. Önceden tanımlı yanlışlama/zayıflatma koşulu.
7. Durum: OPEN / HYPOTHESIS / NOT TESTED; test ve tekrarlanabilirlik olmadan doktrine kabul yok.

**Doktrin yorumu:** 'Literal mekanizma olarak desteklenmedi' ifadesi 'araştırma kavramı olarak kullanılamaz' anlamına gelmez. Bir olasılık kanıtlanmadı diye reddedilmez; teorik olarak mümkün diye de doğru kabul edilmez.


## Babson — composite state and cycle geometry candidate (Review 034)
Source: Roger W. Babson, Fundamentals of Prosperity (1920), Review 034; Packet 018.

Candidate concepts only:
- Transparent aggregation of heterogeneous indicator families with explicit lineage, timestamps, revisions, scales and weights.
- Preserve component divergence and lead/lag rather than hiding it inside one score.
- Test cumulative signed deviation/area around a predeclared baseline and multi-scale cycle structure.
- Treat Babson's action/reaction area balance and stock/bond turning-point alignment as historical claims requiring independent reconstruction and null/out-of-sample testing.

Status: CANDIDATE / OPEN / NOT TESTED. No doctrine acceptance, crypto validation, score, threshold or signal. Moral/religious explanations are not translated into ungrounded market variables. See Review 034 and Agent Knowledge Packet 018.
