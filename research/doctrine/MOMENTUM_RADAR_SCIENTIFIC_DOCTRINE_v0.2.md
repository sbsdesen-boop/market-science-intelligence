# Momentum Radar — Bilimsel Araştırma Doktrini v0.2 (Draft)

**Tarih:** 2026-12-08  
**Durum:** Araştırma doktrini taslağı; insan gözden geçirmesi ve bağımsız doğrulama bekliyor.  
**Üst çerçeve:** Master Research Roadmap v2.1; MR-01–MR-18, katman 0–11, Reaction Chain v2 ve Gate 0–9 korunur.

## 1. Amaç ve özgünlük ilkesi

Momentum Radar, kripto piyasalarında yönlü hareketlerin oluşumunu, erken aktivasyonunu, devamını, bozulmasını, geri çekilmesini, yeniden güçlenmesini ve terminal durumunu ham piyasa verileriyle araştırır. Amaç başka bir sistemin stratejisini kopyalamak değil; literatürden öğrenilen kavramları kendi veri evrenimizde ölçülebilir, yanlışlanabilir ve bağımsız olarak sınanabilir hipotezlere dönüştürmektir.

Kaynaklardan öğrenmek, kaynakların metinlerini, tablolarını, görsellerini veya özgün sunumlarını sahiplenmek anlamına gelmez. Kaynak kökeni korunur. Kendi sonuçlarımız kendi verimiz, kodumuz, hesaplamamız ve analizimizle üretilir.

## 2. Kaynak ve fikrî emek protokolü

Her dış kaynak için mümkün olduğunda şu alanlar tutulur: source_id, başlık, yazar/kurum, yayın tarihi, erişim tarihi (UTC), URL/DOI, kaynak türü, sürüm, lisans/terms durumu, kullanılma amacı, ilgili iddia/kavram, doğrulama kaynağı ve notlar.

Kaynak sınıfları:
- **A — Birincil bilimsel/teknik kaynak:** özgün makale, resmi veri dokümanı, standart, protokol veya düzenleyici metin.
- **B — Sistematik derleme/akademik sentez:** literatür haritası ve yöntem keşfi için.
- **C — Ansiklopedik/ikincil öğrenme kaynağı:** Wikipedia ve benzeri kaynaklar kavramı tanımak, terminoloji ve kaynak zinciri keşfetmek için; kritik iddia nihai kanıt olarak tek başına kullanılmaz.
- **D — Açık medya ve görsel kaynak:** Wikimedia Commons dahil; her dosyanın kendi lisansı, yazarı, atıf koşulu ve olası ek hakları ayrıca kontrol edilir.
- **E — Proje içi arşiv/kitap/not:** öğrenme ve hipotez üretme girdisi; yayınevi/telifli eserlerin tam metni veya geniş bölümleri yeniden yayımlanmaz. Kaynakça ve sınırlı notlarla izlenebilirlik korunur.

Lisans/erişim durumları birbirinden ayrılır: metadata_checked, terms_review_pending, rights_reviewed, approved_for_research, rejected. URL'den erişilebilmesi kullanım izni anlamına gelmez. Her dosya/seri/endpoint için kapsam ve koşullar ayrı değerlendirilir. Bilimsel amaç otomatik bir telif muafiyeti olarak varsayılmaz. Bu doktrin hukuki görüş değildir.

Wikipedia: başlangıç yönlendirmesi, kavram haritası ve referans keşfi. Önemli iddialar maddede gösterilen birincil/akademik kaynaklara kadar takip edilir. Wikipedia metni nihai rapora kopyalanmaz.

Wikimedia Commons: medya dosyası bazında yazar, kaynak, lisans sürümü, atıf ve ShareAlike/uyarlama şartları doğrulanmadan yeniden kullanım yapılmaz. Commons barındırması tek başına her dosyanın koşullarının aynı olduğu anlamına gelmez.

## 3. Bilimsel öğrenme → özgün araştırma dönüşümü

Her öğrenilen fikir için bir **Concept-to-Hypothesis Record** oluşturulur:
1. Kaynakta ileri sürülen kavram/iddia (kendi kelimelerimizle, atıflı özet).
2. Kaynağın veri evreni, örneklemi, zaman ufku ve yöntemi.
3. Sınırlılıklar, çelişen bulgular ve alternatif açıklamalar.
4. Momentum Radar bağlamında ölçülebilir proxy.
5. Proxy'nin ölçüm birimi, zaman damgası ve veri kullanılabilirlik anı.
6. Önceden belirlenmiş hipotez ve null/baseline.
7. Pozitif, negatif ve kontrol örnekleri.
8. Test tasarımı, çoklu test düzeltmesi ve bağımsız doğrulama.
9. Kabul/ret/kararsız sonuç ve sürüm geçmişi.

Fizik, kimya, biyoloji veya davranış bilimlerinden gelen benzetmeler doğa yasası gibi aktarılmaz. Örneğin “sürtünme”, “atalet”, “faz geçişi”, “zincirleme reaksiyon” gibi kavramlar ancak operasyonel tanım ve geçerli proxy ile araştırma hipotezi olabilir; mecaz tek başına kanıt değildir.

## 4. Araştırma nesnesi ve olay yaşam döngüsü

Yönlü hareket, tek bir günlük yüzde eşiğine indirgenmez. Tarihsel arşivle uyum için UTC günlük kapanıştan kapanışa ≥ +20% etiketi korunur; intraday olaylar ayrı sınıflanır. +1%, +5%, +9%, +12% gibi gözlemler keşif kohortu olabilir; sabit işlem kuralı değildir.

Reaction Chain v2:
- A — PRECONDITION: rejim, likidite, volatilite, önceki trend, sıkışma, haber/sosyal temel çizgisi.
- B — ACTIVATION: fiyat impulsu, aktivite/hacim anomalisi, akış veya likidite değişimi.
- C — REACTION: kırılım/başarısızlık, hız/ivme, volatilite genişlemesi, katılım cevabı.
- D — CONTINUATION / PROPAGATION: takip, geri çekilme kalitesi, kalıcılık, tema/varlık yayılımı.
- E — TERMINAL STATE: devam, konsolidasyon, başarısız kırılım, aşağı dönüş, ivme kaybı, toparlanma veya bilinmiyor.

Araştırma etiketleri: UP_EARLY, UP_CONTINUATION, UP_DECAY, PROFIT_PROTECTION_RISK, DOWN_BREAKDOWN, PULLBACK, RE-ACCUMULATION_CANDIDATE, RE-ENTRY_CANDIDATE, FAILED_MOVE, INTRADAY_ONLY. Etiketler emir değildir; olay başlangıç/bitiş ve örtüşme kuralları önceden sürümlenir.

## 5. Ölçüm ilkeleri

- Ham OHLCV ve mümkün olduğunda işlemler/order-book verisi; UTC ve kaynak kökeni korunur.
- Venue, market_type, symbol, base/quote, contract_id ve hacim semantiği karıştırılmaz.
- Takvim getirisi ve bar sayısı getirisi farklı değişkenlerdir.
- RVOL, EMA, RSI, MACD, ATR/volatilite, sıkışma-genişleme, fiyat ilerleme verimliliği, geri çekilme derinliği/süresi, likidite ve spread için formül ve warm-up kuralları açıkça sürümlenir.
- MFE, MAE, tepe/dip sonrası drawdown, toparlanma süresi ve +24h/+48h/+72h/+7d sonuç pencereleri kaydedilir.
- Eksik mumlar doldurulmaz; boşluklar olay sürekliliği sayılmaz.
- Gözlem zamanı, yayın zamanı, olay zamanı, veri erişilebilirlik zamanı ve retrieval zamanı ayrılır.
- Açık mumlar kapanmış mum gibi kullanılmaz.

## 6. Zorunlu yanlılık ve sağlamlık kontrolleri

Survivorship bias, look-ahead/leakage, selection/hindsight bias, multiple testing, overfitting, label overlap, regime drift, delist/alias kaybı, venue/quote farkı, likidite ve maliyet etkileri incelenir. Başarılı, başarısız ve kontrol vakalarına aynı dahil etme/ölçme kuralı uygulanır. Sonradan seçilmiş kazananlar üzerinden eşik optimize edilmez.

CONFIRMED, SUPPORTED, WEAK EVIDENCE, REJECTED, NOT TESTED ve INSUFFICIENT DATA etiketleri kanıt durumunu belirtir; tahmin gücü veya kârlılık anlamına gelmez. Bağımsız doğrulama, analizden ayrı reviewer/işlem gerektirir; aynı modelin kendi çıktısını tekrar okuması bağımsız doğrulama değildir.

## 7. İlk veri kümesine ilişkin sınır

Kraken 1440m arşivi: 1,758 dosya, 1,686,086 geçerli satır; 17,263 bir günden büyük boşluk ve 37,395 tahmini eksik günlük slot. Kaynak arşiv SHA-256: bc273e9027470b07d790a7fa4df9bb43f0dfc52720c6ecae48402e123e7b1c7. Market subtype ve filename-symbol kanonikliği doğrulanmış değildir. Bu arşiv tam piyasa kapsamı olarak sunulmaz.

Scanner v0.2 çıktısında iki CSV parçası birlikte 1,497,246 satır, 34 sütun; şema eşleşmesi, (source_member,timestamp_utc) anahtar tekilliği ve manifest satır sayısıyla mutabakat yapısal olarak kontrol edilmiştir. Bu kontroller indikatör formüllerini veya olay etiketlerinin doğruluğunu kanıtlamaz. 1.5 milyon satır 1.5 milyon olay/vaka değildir.

## 8. İlk uygulama sırası

1. Kaynak doktrinini ve kaynak kayıt sözleşmesini onayla.
2. Scanner v0.2 formüllerini, look-ahead ve zaman pencerelerini kod üzerinden denetle.
3. Aday satırlarını sembol + UTC gün + kesintisiz veri segmenti temelinde olay kümelerine ayır; boşlukta kümeyi kapat.
4. Bayrak kesişimlerini ve olay sınıflarını hesapla; aynı anda birden çok bayrak taşıyan kayıtları tekil vaka sayma.
5. Örnek olayları ham Kraken 1440m ve ilgili intraday OHLCV ile yeniden hesapla.
6. Yükseliş öncesi/sonrası davranış, MFE/MAE ve başarısız örnekleri incele.
7. Ayrı reviewer bağımsız validasyon yapana kadar sonuçları keşifsel tut.

## 9. Araştırma ajanlarına görev ayrımı

- Research Orchestrator: kapsam, bağımlılık, görev defteri, kanıt kapıları.
- Knowledge & Data Provenance: kaynak sicili, lisans/terms, hash ve lineage.
- Market Universe & OHLCV: sembol/market kapsamı, ham mum ve boşluklar.
- Technical & Lifecycle Science: formül denetimi, olay kümeleri ve yaşam döngüsü.
- News & Catalyst Intelligence: yayın/olay zamanları ve birincil kaynak doğrulaması.
- Social & Attention Intelligence: erişim ve tarihsel kapsama kapısı geçmeden veri toplamaz.
- Behavioral & Cross-Disciplinary Science: proxy ve yanlışlanabilir hipotez.
- Case Autopsy & Archive Curator: pozitif/negatif/kontrol vakaları ve arşiv.
- Independent Validation: bağımsız metodoloji ve veri denetimi.
- Research Advisor: yalnızca kanıta dayalı araştırma özeti.

Operating Pack v0.2 bir rol ve sözleşme tanımıdır; kalıcı ajan runtime'ı veya bağımsız model örneklerinin çalıştığı iddiası değildir. Bu görevler ilk aşamada yerel Python worker'ları, JSON görev kayıtları ve denetlenebilir çıktılar olarak uygulanacaktır.

## 10. Dış literatür başlangıç listesi (öğrenme kuyruğu; henüz doktrine kanıt olarak kabul edilmedi)

- Almeida, J. & Cruz Gonçalves, T. (2024). “Cryptocurrency market microstructure: a systematic literature review.” Annals of Operations Research. DOI: 10.1007/s10479-023-05627-5. DOI sayfası: https://doi.org/10.1007/s10479-023-05627-5
- Ahmed, M. S. et al. (2024). “Cryptocurrency volatility: A review, synthesis, and research agenda.” Research in International Business and Finance. DOI: 10.1016/j.ribaf.2024.102472.
- “Dynamic time series momentum of cryptocurrencies” (2021). North American Journal of Economics and Finance. DOI: 10.1016/j.najef.2021.101428.
- Han, C., Kang, B. & Ryu, J. “Time-Series and Cross-Sectional Momentum in the Cryptocurrency Market: A Comprehensive Analysis under Realistic Assumptions.” Çalışma; gerçekçi maliyet ve likidasyon varsayımlarının sonuçları nasıl değiştirebildiğini incelemek için.
- Wikipedia maddeleri: kavram ve kaynak zinciri keşfi için; iddia bazında birincil kaynaklara in.
- Wikimedia Commons: görsel öğrenme/inceleme; dosya bazında lisans kontrolü.

## 11. Dış kaynaklardan ilk öğrenme notları (ön bulgu, henüz kendi veri testimiz değil)

Literatür taramaları kripto piyasa mikro yapısı, likidite, volatilite yayılımı ve piyasa verimliliğinin zamana göre değişmesi gibi araştırma alanlarını gösteriyor. Momentum literatürü kısa vadeli devamlılık ile kısa vadeli tersine dönüşün birlikte bulunabileceğini ve işlem maliyetlerinin teorik sonuçları değiştirebileceğini düşündürüyor. Bunlar Momentum Radar'da doğrulanmış sonuç değil; test edilecek hipotez alanlarıdır.

## 12. Değişmez proje sınırları

- Otomatik emir, BUY/SELL/SHORT, kâr al veya yeniden giriş komutu yok.
- OKX CryptoScalp Pro kodu, parametreleri, eşikleri, logları ve testleri değiştirilmez; entegrasyon yok.
- API/servis ücretli çağrıları ve ücretli otomasyonlar kullanıcı açıkça onaylamadan çalıştırılmaz.
- Kaynak erişimi, veri yeniden dağıtım hakkı anlamına gelmez.
- Her bulgu kaynak, zaman, yöntem, belirsizlik ve kapsamla birlikte sunulur.

**İlke:** DATA BEFORE INTERPRETATION • HYPOTHESIS BEFORE TESTING • WINNERS AND FAILURES TOGETHER


## 13. Genişletilmiş öğrenme alanı: web, metin, görsel ve çoklu kaynak

Web araması yalnızca metin araması değildir. Görseller, diyagramlar, grafikler, şemalar, açık veri portalları, teknik dokümantasyon, ansiklopediler, kitap katalogları, akademik yayınlar, arşivler ve diğer erişilebilir kaynaklar öğrenme ve araştırma keşfi için kullanılabilir.

Bu kaynaklar otorite veya değişmez doğru olarak kabul edilmez. Her kaynak eleştirel süzgeçten geçirilir:
- Kaynağın kimliği, uzmanlığı, amacı, tarihi, sürümü ve bağlamı.
- Birincil kanıt mı, ikincil yorum mu, popüler anlatım mı?
- Veri ve yöntem şeffaf mı; örneklem ve sınırlılıklar neler?
- Başka bağımsız kaynaklar destekliyor mu, çelişiyor mu?
- Görselin açıklaması, ölçeği, eksenleri, veri kaynağı ve üretim yöntemi doğrulanabiliyor mu?
- Görsel/şema kavramsal öğrenme için mi kullanılacak, yoksa yeniden yayımlanacak mı?

Görseller bilimsel kavramları anlamak, süreçleri karşılaştırmak, mekanizma hipotezleri geliştirmek ve kendi özgün şemalarımızı tasarlamak için incelenebilir. Bir görselin internette bulunması veya arama sonucunda görünmesi, onu kopyalama/yeniden dağıtma izni vermez. Yeniden kullanım gerekirse dosyanın asıl kaynağı, lisansı, izinleri ve atıf koşulları ayrı incelenir. Öğrenme notlarında bağlantı ve bibliyografik atıf tercih edilir; görselin kendisini arşive almak zorunlu değildir.

## 14. Kullanıcı çalışma ilkesi ve uygulama disiplini

Kullanıcının açık çalışma niyeti: kaynakları ve görselleri öğrenmek, sorgulamak, karşılaştırmak ve geliştirmek için kullanmak; hiçbir kaynağı sorgulanamaz otorite saymamak; kendi büyük arşivimiz ve kendi hesaplamalarımızla özgün araştırma üretmek; başkasının eserini kendimizinmiş gibi sunmamak; hukuki/etik belirsizlikleri gizlememek.

Asistanın uygulama sorumluluğu:
1. Kullanıcının açıkça belirttiği amacı yeniden tekrar tekrar sordurmadan iş akışına çevirmek.
2. Önceki proje kararlarını ve kayıtlı görevleri dikkate almak; kullanıcıya rutin proje yöneticiliği yüklememek.
3. Her adımda mümkün olan en somut çıktıyı üretmek: doğrulanmış kayıt, kod, görev dosyası, test, analiz veya açık engel.
4. Yapılmamış yerel işlemi yapılmış gibi sunmamak. GitHub kuyruğuna görev yazmak, yerel worker'ın gerçekten çalıştığı anlamına gelmez.
5. Kullanıcının açık izni olmadan ücretli API/servis çalıştırmamak veya OKX projesine dokunmamak.
6. Kaynaklardan öğrenilen bilgiyi, model çıkarımını, proje verisinden çıkan bulguyu ve henüz test edilmemiş hipotezi açıkça ayırmak.

Bu çalışma ilkesi, kaynakların hukuki statüsünü peşinen çözmüş sayılmaz; öğrenme ve özgün araştırma yaklaşımını tanımlar. Yeniden üretim, yayın, dağıtım veya ticari kullanım gerektiğinde ilgili hak ve lisans koşulları ayrıca değerlendirilir.
