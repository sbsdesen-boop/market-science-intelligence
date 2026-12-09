# Momentum Radar — Genel Hatırlatma ve Devam Raporu
**Tarih:** 2026-12-10  
**Proje:** Momentum Radar — Kripto Piyasa Araştırması  
**Ana yönetişim:** Master Research Roadmap v2.1  
**Durum:** Phase 1 yöntem/hipotez hazırlığı sürüyor; bu rapor yeni bir veri testi tamamlandığını göstermez.

## 1. Araştırmanın ana sorusu
Bir varlıkta hareket başlamadan önce gözlenen değişim, yaklaşan hareketin devam/zayıflama/tersine dönüş durumu hakkında ölçülebilir bilgi taşıyor mu, yoksa olağan piyasa gürültüsünden ayırt edilemiyor mu?

Bu soru kitaplardan cevaplanmayacak. Kitaplar hipotez kurma, ölçüm ve yanlışlama yöntemlerini öğretir; kanıtı yalnızca doğru tanımlanmış piyasa verisi ve karşılaştırmalı test sağlayabilir.

## 2. Korunan temel kararlar
- UTC günlük kapanıştan kapanışa >=20% etiketi tarihsel vaka uyumluluğu içindir; erken hareket algılamasının zorunlu eşiği değildir.
- Intraday olaylar, günlük kapanış olaylarından ayrı tutulur.
- UP_EARLY, UP_CONTINUATION, UP_DECAY, PROFIT_PROTECTION_RISK, DOWN_BREAKDOWN, PULLBACK, RE-ACCUMULATION_CANDIDATE, RE-ENTRY_CANDIDATE, FAILED_MOVE ve INTRADAY_ONLY etiketleri ayrı kavramlardır.
- Pozitif örneklerle birlikte başarısız hareketler ve matched-control dönemleri incelenir.
- Ham OHLCV, UTC, borsa, market type, sembol, quote currency ve hacim semantiği korunur.
- CONFIRMED / SUPPORTED / WEAK EVIDENCE / REJECTED / NOT TESTED / INSUFFICIENT DATA ayrımı korunur.
- Phase 0.3, 2026-12-09 kullanıcı teyidiyle CLOSED; rutin biçimde yeniden açılmaz. Bu kapanış tam piyasa kapsamı veya yeni veri kullanım hakkı kanıtı değildir.
- OKX CryptoScalp Pro ayrı kalır; kod, parametre, log, test veya otomatik entegrasyon değişikliği yapılmaz.

## 3. Kitap ve kaynak sicili
Çalışma sicilinde altı tarihsel kaynak ve FPP3'ün dört hedefli bölüm incelemesi vardır; bu on ayrı kitap demek değildir.

1. Otto H. Kahn (1917), The New York Stock Exchange and Public Opinion — Review 001.
2. G. C. Selden (1912), Psychology of the Stock Market — Review 002.
3. F. Straker (1904; 3. baskı 1920), The Money Market — Review 003.
4. Thomas Gibson (1907), The Cycles of Speculation — Review 004.
5. Hartley Withers (1916), International Finance — Review 005; ilk geçiş eleştirel tarama.
6. Hubert D. Henderson (1922), Supply and Demand — Review 006; yapılandırılmış kısmi/ilk geçiş.
7. Rob J. Hyndman & George Athanasopoulos, Forecasting: Principles and Practice, 3. baskı (2021):
   - Review 007: Chapter 5 hedefli ilk inceleme.
   - Review 008: Chapters 2–4 ve 13 hedefli inceleme.
   - Review 009: Chapter 4.1–4.4 derinleştirme.
   - Review 010: Chapter 5.1–5.10 hedefli inceleme.

FPP3 kitabının tamamı okunmuş gibi sunulmaz. Tarihsel kitapların iddiaları da modern kripto piyasasında otomatik geçerli sayılmaz.

## 4. Bu oturumda ilerletilen çalışma
### FPP3 Chapter 5 — forecaster's toolbox
Kaynak: https://otexts.robjhyndman.com/fpp3/toolbox.html

- Benchmark yöntemler (mean, naïve, seasonal naïve, drift) karmaşık modellerin karşılaştırma tabanıdır.
- Residual tanıları modelin kalan yapısını/yanlılığını incelemeye yarar; tek başına model seçimi veya tahmin üstünlüğü değildir.
- Eğitim içi residual başarısı gerçek dış örneklem tahmin başarısı yerine geçmez.
- Tahmin aralıkları belirsizliği gösterir; normal dağılım varsayımı ve nominal coverage dış örneklemde sınanmalıdır.
- Rolling-origin/time-series cross-validation her test noktasında yalnızca geçmiş veriyi kullanır.
- Tahmin ufukları ayrı ölçülmelidir.

### Yeni kayıtlar
- research/book_archives/FULLTEXT_REVIEW_010_HYNDMAN_ATHANASOPOULOS_2021_CH5.md
- research/doctrine/DOCTRINE_NOTEBOOK_v0.1.md — D-CAND-12–13 eklendi; ikisi de aday.
- research/phase1/VALIDATION_BACKLOG_v0.1.md — FPP5-H1–H8 ve ajan görev kapıları eklendi.
- research/agents/BOOK_DERIVED_HYPOTHESIS_TASK_QUEUE_v0.1.md — BK-001–BK-010 uzman rol görev kuyruğu.

Tüm dört GitHub yazımı sonrasında dosyalar yeniden okunup SHA ile doğrulandı.

## 5. Kitap çıkarımlarının ajan rollerine dağıtılması
Operating Pack v0.2'de tanımlı uzman rollere göre BK-001–BK-010 görev paketi oluşturuldu:
- Orchestrator: görevleri ve bağımlılıkları yönetir.
- Provenance: kaynak hakları, alan ve lineage eşlemesini yapar.
- Universe/OHLCV: kohort ve veri kalite uygunluğunu salt-okunur denetler.
- Technical/Lifecycle: özellik ve etiketlerin operasyonel tanımlarını yazar.
- Behavioral/Cross-disciplinary: tarihsel fikirleri gözlenebilir proxy'lere dönüştürür.
- News/Social: zaman damgası ve veri erişim yanlılığı kontrollerini tanımlar.
- Case Autopsy: pozitif/başarısız/kontrol vaka şablonlarını hazırlar.
- Independent Validation: originating role'den ayrı metodoloji denetimi yapar.
- Research Advisor: yalnızca kanıt sınıflarına göre sentezler.

**Önemli yürütme sınırı:** Bu görev kuyruğu görevlerin rol bazında atanmasıdır. Bu oturumda kalıcı/bağımsız arka plan ajan runtime'ı başlatıldığına dair kanıt yoktur. Ham OHLCV üzerinde yeni ampirik test çalıştırılmadı. Dolayısıyla tüm BK görevleri tasarım/başlangıç statüsündedir; NOT TESTED veya DESIGN_ONLY olarak kalır.

## 6. Veri ve izin kapıları
Ampirik hesaplara geçmeden önce:
1. Kaynak bazında indirme/saklama/kullanım hakları teyit edilir.
2. İlk kohort, sembol yaşam döngüsü, interval ve quote currency ile manifestte sabitlenir.
3. Ham OHLCV bütünlüğü (UTC, gap, duplicate, OHLC mantığı, volume semantics, kapanmamış mum) denetlenir.
4. Her özellikte yalnızca karar anına kadar mevcut veri kullanılır.
5. Pozitif olaylar uygun negatif/matched-control pencereleriyle karşılaştırılır.
6. Kronolojik rolling-origin ve çoklu test düzeltmesi uygulanır.

Phase 0.3 kapanışı bu kapıları atlatmaz. Binance Vision toplu edinim hakları önceki HOLD kararına tabidir; Kraken BTC/USD 1440m için kaydedilmiş destek yanıtı diğer sembol/interval/amaçlara genellenmez.

## 7. Sıradaki öncelik
Önce BK-001 görev manifesti ve bağımlılıkları, ardından BK-002/BK-003 veri hakları ve veri kalite uygunluğu salt-okunur şekilde ele alınacak. Eşzamanlı olarak BK-004/BK-005 operasyonel tanım ve yanlışlama planı hazırlayacak. BK-009, originating role ile bağımsızlık sınırlaması açıkça belirtilerek denetim yapacak.

Veri kapıları geçmeden model/özellik performansı hesaplanmayacak; veri yoksa NOT TESTED denecek.

**Kapanış ilkesi:** DATA BEFORE INTERPRETATION • HYPOTHESIS BEFORE TESTING • WINNERS AND FAILURES TOGETHER
