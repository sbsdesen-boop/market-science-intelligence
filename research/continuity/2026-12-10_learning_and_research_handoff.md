# Momentum Radar — Genel Hatırlatma ve Devam Raporu
**Tarih:** 2026-12-10  
**Durum:** Phase 1 hazırlığı / kaynak incelemesi sürüyor  
**Amaç:** Araştırma bağlamını, okunan kaynakları, kanıt sınırlarını ve bir sonraki teknik adımları tek yerde korumak.

## 1. Araştırmanın değişmeyen amacı
Momentum Radar, 2016–2026 kripto piyasasında güçlü hareketlerin öncesinde ölçülebilir bilgi taşıyan özellikler olup olmadığını araştırır. Tarihsel günlük olay etiketi UTC günlük kapanıştan kapanışa >=20% olabilir; ancak bu eşik erken hareket algılamasının zorunlu eşiği değildir. Küçük başlangıç hareketleri, güçlenme, zayıflama, çıkış/gözlem ve yeni bağımsız hareketin yeniden belirmesi araştırılabilir. Bu akış şimdilik bir araştırma hipotezidir; canlı strateji veya bot kuralı değildir.

## 2. Bilimsel çalışma ilkeleri
- Ham OHLCV mümkün olduğunca doğrulanır; tüm zamanlar UTC'dir.
- Borsa, sembol, quote currency, base/quote hacim ve veri metodolojileri birbirine karıştırılmaz.
- Günlük kapanış olayları intraday olaylardan ayrı tutulur.
- Tam piyasa taraması yapılmadıysa tam kapsam iddiası kurulmaz.
- Her sonuç doğrulanmış bulgu, araştırma hipotezi veya veri eksikliği/belirsizlik olarak sınıflandırılır.
- Korelasyon, eşzamanlılık veya haber eşleşmesi nedensellik olarak sunulmaz.
- Başarılı örneklerle birlikte matched controls, başarısız sinyaller ve false positives incelenir.
- Chronological/rolling-origin dış örneklem, veri sızıntısı denetimi, baz oranı, etki büyüklüğü, güven aralığı ve çoklu test düzeltmesi gerekir.
- Kaynak kullanım/saklama izni her kaynak için ayrıca doğrulanır. Phase 0.3 kapanışı yeni veri edinme veya saklama izni değildir.
- OKX CryptoScalp Pro ayrı projedir; Momentum Radar sonuçları otomatik aktarılmaz.

## 3. Kitap ve kaynak çalışma sicili
Aşağıdaki kayıtlar mevcut GitHub arşivinde bulunur. Kapsam notları önemlidir; her kayıt tam kitap okuması anlamına gelmez.

| No | Kaynak | Yapılan çalışma | Kayıt |
|---|---|---|---|
| 001 | Otto H. Kahn (1917), *The New York Stock Exchange and Public Opinion* | Tarihsel birincil kaynak incelemesi | `FULLTEXT_REVIEW_001_KAHN_1917.md` |
| 002 | G. C. Selden (1912), *Psychology of the Stock Market* | Sekiz bölümün tamamı; ilk iddia kodlama ve seçilmiş modern literatür karşılaştırması | `FULLTEXT_REVIEW_002_SELDEN_1912.md` |
| 003 | F. Straker (1904; 3. bs. 1920), *The Money Market* | 14 bölüm ve ek; ilk iddia sicili ve seçilmiş modern literatür çapraz kontrolü | `FULLTEXT_REVIEW_003_STRAKER_1904.md` |
| 004 | Thomas Gibson (1907), *The Cycles of Speculation* | HTML tam metin incelemesi; tarihsel iddia ve hipotez kaydı | `FULLTEXT_REVIEW_004_GIBSON_1907.md` |
| 005 | Hartley Withers (1916), *International Finance* | Sekiz bölümlü ilk geçiş eleştirel tarama; satır satır akademik inceleme değil | `FULLTEXT_REVIEW_005_WITHERS_1916.md` |
| 006 | Hubert D. Henderson (1922), *Supply and Demand* | Giriş ve on bölümden temsilî kısımlarla yapılandırılmış kısmi/ilk geçiş incelemesi; paragraf paragraf tam inceleme değil | `FULLTEXT_REVIEW_006_HENDERSON_1922.md` |
| 007 | Hyndman & Athanasopoulos (2021), *Forecasting: Principles and Practice*, 3. bs. | Bölüm 5 hedefli inceleme: benchmark, residual, prediction interval, test seti ve time-series cross-validation | `FULLTEXT_REVIEW_007_HYNDMAN_ATHANASOPOULOS_2021.md` |
| 008 | Aynı kitap | Bölüm 2–4 ve 13 hedefli inceleme: görselleştirme, ayrıştırma, özellikler ve pratik sorunlar | `FULLTEXT_REVIEW_008_HYNDMAN_ATHANASOPOULOS_2021_CH2-4_CH13.md` |
| 009 | Aynı kitap | Bölüm 4.1–4.4 derinleştirme: özet istatistikler, ACF, STL özellikleri ve diğer özellik aileleri | `FULLTEXT_REVIEW_009_HYNDMAN_ATHANASOPOULOS_2021_CH4_DEEPER.md` |

**Önemli:** FPP3 kitabının tamamı okunmuş değildir. 007–009 numaraları hedefli bölüm incelemeleridir. Kaynakların bibliyografik yılı 2021 üçüncü baskıdır; çevrimiçi kitap güncellenebildiğinden erişim tarihi ayrıca tutulur.

## 4. FPP3 Bölüm 4 derinleştirmesinin özü
Kaynakta incelenen özellik aileleri:
- Basit özetler: minimum, çeyrekler, medyan, maksimum.
- ACF: orijinal, farkı alınmış, ikinci farkı alınmış ve mevsimsel farkı alınmış serilerde otokorelasyon özetleri.
- STL: trend gücü, mevsimsellik gücü, tepe/dip zamanlaması, spikiness, trend doğrusallığı/eğriliği ve remainder ACF.
- Diğer: Hurst, spektral entropi, Box-Pierce/Ljung-Box, PACF, KPSS/Phillips-Perron, tiled mean/variance kararlılığı/lumpiness, seviye-varyans-dağılım kayması, median crossing, flat spot ve ARCH-LM.

**Yorum sınırı:** Bunlar seriyi tarif eden özellikler ve tanı araçlarıdır. Hiçbiri tek başına yön tahmini, erken uyarı veya al/sat sinyali değildir. Özellikle değişim noktası/shift özellikleri geçmişe bakan simetrik pencerelerle hesaplanırsa olaydan sonra bilgi kullanabilir; öncü testte yalnızca t anına kadar mevcut veriyi kullanan tek yönlü pencereler gerekir.

## 5. Güncel hipotez ve test kayıtları
- Doktrin not defteri: `research/doctrine/DOCTRINE_NOTEBOOK_v0.1.md`
  - D-CAND-01–07 önceki FPP3 incelemelerinden.
  - D-CAND-08–11 Bölüm 4 derinleştirmesinden.
  - Hepsi **aday** statüsünde; kabul edilmiş doktrin yok.
- Test kuyruğu: `research/phase1/VALIDATION_BACKLOG_v0.1.md`
  - WTP-H1–H3, HEN-H1–H5, FPP-H1–H7 ve FPP4-H1–H6 dahil.
  - Tüm ilgili test maddeleri açık; bu öğrenme çalışmasında OHLCV üzerinde test yapılmadı.
- İlgili yeni kaynak incelemesi: `research/book_archives/FULLTEXT_REVIEW_009_HYNDMAN_ATHANASOPOULOS_2021_CH4_DEEPER.md`

## 6. Veri ve araştırma durumu
- Phase 0.3, kullanıcı kararıyla 2026-12-09 tarihinde kapatıldı; rutin olarak yeniden açılmayacak.
- İlk Phase 1 kohortu sınırlı Binance Spot USDT aday evrenidir; tam piyasa taraması değildir.
- Kraken arşivinin konumu, kapsamı, bütünlüğü ve kullanım koşulları yeniden doğrulanmadan yeni analizde kullanıldığı varsayılmayacak.
- Binance ve Kraken verileri ayrı kaynak kimliğiyle tutulacak; çapraz doğrulama aynı sembol/gün/quote/interval eşleşmesiyle yapılacak.
- Bir önceki sınırlı repo denetiminde doğrulanmış ham OHLCV kohort artefaktı bulunamamıştı; bu, başka yerde hiç veri olmadığı anlamına gelmez.
- Henüz Momentum Radar ham OHLCV üzerinde FPP4 özellik analizi yapılmadı; bu rapor kaynak ve yöntem çalışmasıdır.

## 7. Sıradaki çalışma sırası
1. Aynı FPP3 kitabında Bölüm 5'i daha sistematik derinleştir: residual diagnostics, benchmark forecasts, forecast intervals, gerçek dış örneklem değerlendirmesi ve rolling-origin.
2. Ardından uygun model ailelerine geçmeden önce Bölüm 6 ve devamındaki bölüm yapısını kaynaktan doğrula; model seçimini aceleye getirme.
3. Veri edinim/saklama izinlerini kaynak bazında yeniden doğrula.
4. Kohort manifestini ve ham OHLCV dosyalarını doğrula; UTC, duplicate, gap, OHLC, volume units, trade count ve provenance kontrollerini tamamla.
5. Önce betimleyici analiz ve veri kalite/seasonality incelemesi; sonra FPP4 özelliklerini hesapla.
6. Olay ve matched-control pencerelerini önceden tanımla; tüm özellikleri yalnızca geçmiş veriden hesapla.
7. Baseline ve kronolojik dış örneklem testinden geçmeyen hiçbir özelliği sinyal olarak sunma.

## 8. Bu raporun kanıt statüsü
- **Doğrulanmış:** GitHub kaynak inceleme kayıtları ve doktrin/test dosyalarının mevcut içerikleri bu raporun yazımı öncesinde yeniden okundu.
- **Kaynak temelli yöntem özeti:** FPP3 Bölüm 4.1–4.4'te listelenen özellik aileleri.
- **Hipotez:** Bu özelliklerin kriptoda hareket öncesi bilgi taşıyabileceği.
- **Henüz bilinmiyor:** Hangi özelliğin, hangi varlıkta, hangi rejimde ve hangi ufukta gürültüden ayrıştığı.
- **Yapılmadı:** Bu oturumda ham OHLCV analizi, sinyal eşiği optimizasyonu veya canlı strateji testi.

**Ana ilke:** Kitaplardan fikir toplamakla yetinmiyoruz; fikirleri veriye karşı sınayıp karşı kanıtı da arıyoruz. Veri desteklemezse hipotezi reddedeceğiz veya askıya alacağız.

## 10. 10 Aralık 2026 — arşiv öncelikli doktrin sırası ve FPP3 Ch.4 sentezi
Kullanıcı yönlendirmesi: doktrin olgunlaşmadan testleri öne çekme. Doğru test zamanı, eldeki bilgi arşivi incelenip karşılaştırıldıktan ve özgün doktrin çerçevesi ortaya çıktıktan sonradır. Bu nedenle test listeleri şu aşamada bekleyen araştırma kayıtlarıdır; her yeni hipotez için hemen test başlatılmayacaktır.

Yeni sentez: `research/synthesis/FPP3_CH4_FEATURE_FAMILIES_CROSS_SOURCE_SYNTHESIS_v0.1.md`
- FPP3 Ch.4'ün basit istatistik, ACF/PACF, STL, Hurst, spektral entropi, durağanlık/birim kök, istikrar/lumpiness, değişim, flat-spot ve ARCH özellik aileleri tarihsel kaynakların marjinal katılım, likidite, güven, kalabalık davranışı ve spekülatif evre fikirleriyle karşılaştırıldı.
- Temel ayrımlar: özellik betimlemedir, mekanizma değildir; trend gücü gelecek getiri yönü değildir; istatistiksel değişim nedensel katalizör değildir; sıra dışı profil işlem fırsatı değildir; döngü anlatısı istatistiksel periyodiklik kanıtı değildir.
- Kaynak incelemesi 009'un kapsamı korunuyor: FPP3 Ch.4.1–4.4 hedefli derin inceleme; tam kitap okuması değil. Tarihsel yazarlarla karşılaştırma mevcut inceleme kayıtları üzerinden yapılmıştır; tüm özgün metinlerin satır satır denetimi tamamlanmış değildir.
- OHLCV üzerinde özellik hesaplama, test, backtest veya sinyal doğrulaması yapılmadı.

Doktrin not defterine arşiv incelemesi → karşılaştırma → kavramsal sentez → özgün doktrin taslağı → daha sonra uygun sınama sırası eklendi. Mevcut aday ilkeler aday olarak kalır.

## 11. Kullanıcı düzeltmesi ve yeni görev alanı — 2026-12-10
Kullanıcı özellikle şu epistemik düzeltmeyi yaptı: ihtiyatlı uyarılar, araştırma olasılığını kapatmak için kullanılmamalıdır. Yüksek trend gücü gelecekteki hareket hakkında koşullu bilgi taşıyabilir mi; Hurst devamlılık için kontrollü biçimde izlenebilir mi; düşük spektral entropi bazı bağlamlarda anlamlı olabilir mi; döngü ihtimali dışlanmadan incelenebilir mi? Bunlar açık sorulardır. Değişim noktası tek başına haber/aktör nedeni göstermez; ancak bu, olay bağlantılarının bağımsız kanıtla araştırılmasını engellemez.

Yeni kayıt: `research/synthesis/OPEN_RESEARCH_QUESTIONS_AND_AGENT_ASSIGNMENTS_v0.1.md`
- Q-001–Q-005: trend strength, Hurst, spectral entropy, change points/causal attribution, cycles.
- Q-006–Q-012: price/volume/trade count/aggressive buying, asset vs market drivers, pre-move vs post-move structure, liquidity-dependent feature meaning, latent economic concepts, feature redundancy, false-appearance mechanisms.
- Ajan görevleri BK-002–BK-010 arasında kaynak denetimi, teknik kavramlar, veri gözlenebilirliği, davranışsal mekanizmalar, haber, sosyal dikkat, vaka arşivi, bağımsız kavramsal eleştiri ve sentez olarak dağıtıldı.
- Görevler kademeli paketlenecek; GitHub kaydı ajanların gerçekten çalıştırıldığı anlamına gelmez.

Çalışma ilkesi: soruları erken kapatma; ihtimali kanıt gibi sunma; ihtiyatı ret gibi sunma. Önce arşiv, kavram, kaynak çatışması ve mekanizma incelemesi; özgün doktrin taslağı olgunlaştıktan sonra uygun sınama yaklaşımı belirlenir.

## 12. 10 Aralık 2026 — tarihsel mekanizma sentezi ve genişletilmiş sorular

Kullanıcının teyit ettiği temel ilke: **Bir ihtimali kanıtlanmadı diye reddetmeyeceğiz; mümkün görünüyor diye de doğru kabul etmeyeceğiz.** Cevapsız sorular araştırma varlığı olarak korunmalı, kaybolmadan saklanmalı, birbirine bağlanmalı ve daha iyi tanımlanmalıdır.

Yeni dosya: [HISTORICAL_MARKET_MECHANISM_CROSS_SOURCE_SYNTHESIS_v0.1.md](../synthesis/HISTORICAL_MARKET_MECHANISM_CROSS_SOURCE_SYNTHESIS_v0.1.md).

Bu çalışma Kahn 001, Selden 002, Straker 003, Gibson 004, Withers 005 ve Henderson 006 inceleme kayıtlarını; marjinal katılım, beklenti/pozisyon, aracılık, likidite ağı, fiyat oluşumu, kalabalık davranışı, spekülatif evreler ve önceden var olan kırılganlık açısından karşılaştırdı. Kaynak kapsamı korunmuştur: Withers ilk geçiş taraması, Henderson yapılandırılmış kısmi/ilk geçiş incelemesidir. Sentez, özgün eserlerin tümünün satır satır akademik denetiminin tamamlandığı anlamına gelmez.

Geçici mekanizma haritası: başlangıç koşulları → beklenti/bilgi → dikkat/katılım → emir ve sermaye akışı → yürütülebilir likidite/fiyat etkisi → geri besleme → devam, zayıflama veya tersine dönüş. Bu, araştırma haritasıdır; kanıtlanmış nedensel zincir değildir.

Açık soru sicili Q-001–Q-019'a genişletildi. Yeni Q-013–Q-019: hareket üretim zinciri, marjinal katılım, fiyat oluşumu/likidite tepkisi, organik ve aracılı talep ayrımı, spekülatif evreler, şok emilimi/önceden var olan kırılganlık, likidite sağlayıcı dayanıklılığı.

Ajan rolleri BK-002–BK-010'a bu soruların kaynak denetimi, kavramsal mekanizma, veri gözlenebilirliği, haber/sosyal ayrımı, mevcut vaka arşivi ve adversarial incelemesi için kademeli görevler eklendi. Bu GitHub görev kayıtları ajanların arka planda çalıştırıldığı veya çıktı ürettiği anlamına gelmez.

**Sıradaki iş:** Selden–Straker–Withers kavramlarını daha derin karşılaştırmak; ardından Gibson–Henderson'ın spekülatif evre, marjinal koşul, döngü ve piyasa grubu ayrışması fikirlerini bu haritaya bağlamak. Yeni bilgi paketi ancak bu karşılaştırma somutlaştığında hazırlanacak. Testler arşiv ve doktrin olgunlaşana kadar öne çekilmeyecek.
