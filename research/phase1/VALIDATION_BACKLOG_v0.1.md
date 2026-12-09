# Momentum Radar — Test ve Doğrulama Bekleyenler Kaydı
**Sürüm:** v0.1  
**Kayıt tarihi:** 2026-12-10  
**Durum:** Açık; hiçbir madde sonuçlanmış test olarak sunulmamıştır.  
**Amaç:** Kitaplardan ve teorik çalışmalardan türetilen her hipotezi, veri erişimi ve metodoloji koşulları sağlandığında sistematik biçimde sınamak. Bu dosya araştırma kontrol listesidir; işlem botu talimatı veya canlı al-sat stratejisi değildir.

## A. Ön koşullar — veri ve yöntem
- [ ] Kaynak bazında kullanım/indirme/saklama izinlerini yeniden doğrula; Phase 0.3 kapanışı yeni veri edinme izni anlamına gelmez.
- [ ] İlk Binance Spot USDT kohortu için sembol, listeleme/delist tarihleri, interval, quote currency ve veri sağlayıcısını manifestte sabitle.
- [ ] Mevcut Kraken OHLCVT arşivinin konumunu, bütünlüğünü, kapsamını ve kullanım koşullarını yeniden doğrula; Binance ile birleştirmeden ayrı tut.
- [ ] Her veri setinde UTC zaman damgası, sıralama, duplicate, eksik mum, 24 saatlik aralık, OHLC mantığı, sıfır/negatif hacim, quote/base hacim ve varsa trade-count/taker-buy alanlarını denetle.
- [ ] Kaynaklar arası aynı sembol/gün karşılaştırmasında farkları yüzde puan olarak raporla; borsa ve hacim metodolojilerini karıştırma.
- [ ] Ham veri SHA-256, indirme zamanı, kaynak URL/endpoint, parametreler ve dönüşüm kodu sürümünü kaydet.

## B. Olay tanımı ve örneklem
- [ ] UTC günlük kapanıştan kapanışa >=20% olayları intraday >=20% olaylarından ayrı etiketle.
- [ ] Erken hareket araştırmasında %20 eşiğini zorunlu sinyal yapma; düşük oranlı hareket başlangıçlarını da sürekli hedef değişken/çoklu eşik duyarlılığı ile incele.
- [ ] Olay pencerelerini T-24h, T-6h, T-1h, T-15m, T-5m olarak sabitle; olay anı ve sonrası pencereleri ayrı tut.
- [ ] Her pozitif olay için aynı varlık/rejim/likidite sınıfından eşleştirilmiş negatif kontrol pencereleri seç.
- [ ] Chronological train/validation/test bölünmesi uygula; geleceğe bakış ve veri sızıntısını engelle.
- [ ] Hayatta kalma/listelenme yanlılığı, delist olan varlıklar, eksik arşiv ve seçilmiş başarılı vaka yanlılığını ölç.

## C. Hipotez testleri — kitaplardan türetilen, henüz sınanmamış
### WTP — Withers'tan türetilen faaliyet ve fiyat etkisi
- [ ] **WTP-H1 / Faaliyet genişliği:** Fiyat hareketine eşlik eden işlem/faaliyet artışı tekil hacim artışından daha ayırt edici mi? Trade count ve mümkünse bağımsız işlem akışı ile test et.
- [ ] **WTP-H2 / Fiyat ilerlemesi başına faaliyet:** Birim quote-volume veya işlem faaliyeti başına fiyat ilerlemesi olay öncesinde değişiyor mu? Fiyat etkisi ölçüsünün tanımını önceden sabitle; likidite vekiliyle karıştırma.
- [ ] **WTP-H3 / Zayıflama ve yeniden giriş:** Hareket zayıfladığında çıkış/gözlem, yeni ve bağımsız hareket teyidinde yeniden giriş yaklaşımı tarihsel veride net sonuç üretiyor mu? İşlem maliyeti, spread/slippage, gecikme, stop/exit kuralı, yeniden giriş ve fırsat maliyetini dahil et. Bu bir strateji önerisi değil, retrospektif testtir.

### Henderson — arz/talep ve marjinal etki
- [ ] **HEN-H1:** Fiyatı aynı yönde taşıyan hacim/faaliyet artışı, fiyatın birim faaliyet başına ilerlemesiyle birlikte mi görülüyor?
- [ ] **HEN-H2:** Piyasa rejimi ve BTC yönü kontrol edildiğinde olay öncesi ilişkiler korunuyor mu?
- [ ] **HEN-H3:** Ortalama hacim yerine marjinal/son dönem faaliyet değişimi daha fazla bilgi taşıyor mu?
- [ ] **HEN-H4:** Aynı toplam hacimde faaliyet dağılımı ve fiyat tepkisi farklı sonuç veriyor mu? OHLCV tek başına katılımcı kimliği veya emir defteri baskısını tanımlamaz.
- [ ] **HEN-H5:** Likidite/varlık yaşam döngüsü ve borsa kurumları gözlenen fiyat-hacim ilişkisini değiştiriyor mu?

## D. İstatistiksel güvenilirlik ve yanlış pozitif denetimi
- [ ] Baz oranı (base rate) ve koşullu olasılıkları raporla; “sinyal sonrası yükseliş” tek başına öngörü kanıtı değildir.
- [ ] Precision, recall, false-positive rate, false-discovery rate ve PR-AUC gibi sınıf dengesizliğine uygun ölçüleri hesapla.
- [ ] Etki büyüklüğü ve güven aralıklarını raporla; yalnız p-değerine dayanma.
- [ ] Çoklu hipotez/çoklu eşik/çoklu varlık denemeleri için ailewise hata veya FDR kontrolü uygula.
- [ ] Otokorelasyon, volatilite kümelenmesi, rejim değişimi ve olayların örtüşmesini dikkate alan blok bootstrap/permutation veya uygun zaman serisi yöntemi kullan.
- [ ] Eşik ve parametreleri test setinde seçme; geliştirme/validasyon sürecini önceden kaydet.
- [ ] Varlık, dönem, likidite ve piyasa rejimi bazında dış örneklem sağlamlığını incele.
- [ ] İşlem maliyeti, spread, slippage, gecikme, market impact ve uygulanabilirlik sınırlarını eklemeden ekonomik başarı iddiasında bulunma.

## E. Teknik özellikler
- [ ] RVOL hesaplamasında referans pencereyi, gün içi saat etkisini ve geçmiş veri gereksinimini sabitle.
- [ ] EMA/RSI/MACD hesaplama konvansiyonlarını ve warm-up dönemini sabitle.
- [ ] Volatilite, sıkışma, momentum kalıcılığı/ivmesi ve drawdown ölçülerini tanımla.
- [ ] Quote-volume fiyat ilerlemesi, trade count ve taker-buy quote share alanları gerçekten mevcut mu ve kaynaklar arasında tutarlı mı kontrol et.
- [ ] BTC-relative return ve kohort breadth özelliklerini yalnız eşzamanlı, erişilebilir verilerle hesapla.

## F. Sonuç sonrası inceleme
- [ ] Her olayda 24h/48h/72h/7d performansı ve maksimum olumlu/olumsuz hareketi ölç.
- [ ] Başarısız sinyalleri ve yükseliş gerçekleşmeyen kontrol pencerelerini başarılarla aynı ayrıntıda incele.
- [ ] Haber/sosyal katalizörleri zaman damgası ve kaynak kalitesiyle eşleştir; korelasyonu nedensellik diye sunma.
- [ ] Sonuçları “doğrulanmış bulgu / araştırma hipotezi / veri eksikliği-belirsiz” sınıflarına ayır.

## G. Kontrol kuralı
Bir madde ancak veri kaynağı, örneklem, formül, kod/sürüm, sonuç ve sınırlamalar kaydedilip bağımsız yeniden üretilebilir olduğunda tamamlandı işaretlenebilir. Sadece kitapta okunmuş olması testin tamamlandığı anlamına gelmez. Hiçbir eşik veya bileşik skor yeterli dış örneklem kanıtı olmadan operasyonel sinyal ilan edilmeyecektir.

## İlerleme kaydı
- 2026-12-10: İlk kontrol listesi oluşturuldu. WTP-H1–H3 ve HEN-H1–H5 test bekleyen hipotezler olarak eklendi. Henüz bu dosyada hiçbir test sonucu yok.


## H. FPP — Forecasting: Principles and Practice (Hyndman & Athanasopoulos)
- [ ] **FPP-H1 / Chronological generalisation:** Candidate movement features add value on strictly later unseen periods versus simple baselines.
- [ ] **FPP-H2 / Rolling-origin stability:** Relationships persist across successive chronological test windows, assets and market regimes.
- [ ] **FPP-H3 / Probability calibration:** Estimated continuation/weakening/reversal probabilities match observed frequencies; evaluate calibration curves, Brier/log loss and reliability by horizon/regime.
- [ ] **FPP-H4 / Interval coverage:** Empirical 80%/95% forecast intervals achieve nominal out-of-sample coverage, including high-volatility regimes.
- [ ] **FPP-H5 / Residual dependence:** Candidate model residuals are checked for autocorrelation and volatility clustering with dependence-aware diagnostics.
- [ ] **FPP-H6 / Baseline superiority:** Candidate features outperform naïve/random-walk and simple rule baselines after costs and across multiple test windows.
- [ ] **FPP-H7 / Multiple testing:** Quantify performance loss after accounting for all tried assets, features, horizons, thresholds and model variants.

**Method note:** The book's generic test-set proportion is not adopted mechanically. Use chronological splits sized for event counts and horizons. Do not assume iid residuals or normal prediction intervals for crypto returns without empirical checks. All FPP items remain untested.


## I. FPP3 Chapters 2–4 and 13 / Doctrine candidates
- [ ] **D-CAND-01:** Explore and visualise time series before model/feature selection; validate visual observations independently.
- [ ] **D-CAND-02:** Separate trend-cycle, seasonality and remainder; test multiple seasonalities empirically by asset and regime.
- [ ] **D-CAND-03:** Treat extracted time-series features as summaries, not signals, until chronological out-of-sample value is demonstrated.
- [ ] **D-CAND-04:** Do not delete/smooth outliers until data error versus genuine market event is classified and raw values retained.
- [ ] **D-CAND-05:** Identify the cause and pattern of missingness before imputation/exclusion.
- [ ] **D-CAND-06:** Evaluate 5m/15m/1h/6h/24h horizons separately; do not pool unlike forecast horizons without adjustment.
- [ ] **D-CAND-07:** Compare forecast combinations against individual and simple baseline models under identical out-of-sample and cost conditions.

All eleven are doctrine candidates only, not accepted principles. See `research/doctrine/DOCTRINE_NOTEBOOK_v0.1.md` and reviews 008–009.


## J. FPP3 Chapter 4 — deeper feature-family tests (all open)
- [ ] **FPP4-H1 / ACF transformation sensitivity:** Compare ACF summaries on levels, log returns, first differences and seasonal differences; quantify stability and incremental value against matched controls.
- [ ] **FPP4-H2 / STL component features:** Test trend strength, seasonal strength, spikiness, trend linearity/curvature and remainder ACF using frozen decomposition settings; run window/period sensitivity.
- [ ] **FPP4-H3 / Regime-shift detection:** Evaluate one-sided level, variance and distribution shift features; measure detection delay, false-alarm rate and out-of-sample contribution.
- [ ] **FPP4-H4 / Noise and dependence descriptors:** Test Hurst, spectral entropy, PACF, Ljung-Box/Box-Pierce and ARCH-LM descriptors with uncertainty and matched controls; do not interpret diagnostics as directional forecasts.
- [ ] **FPP4-H5 / Feature stability and cross-asset comparability:** Evaluate tiled-mean/tiled-variance stability and feature-vector comparisons with train-only scaling/dimension reduction; prevent future leakage.
- [ ] **FPP4-H6 / Causal precursor timing:** Ensure every feature at timestamp t uses only data available at or before t; explicitly measure whether shift/spikiness features detect before, during or after event onset.

**Chapter 4 method note:** Feature definitions depend on the input series, sampling interval, window length, transformations and decomposition settings. Short-window estimates may be unstable. All FPP4 tests remain unrun; no precursor feature is validated.


## K. FPP3 Chapter 5 — tahmin araçları ve pratik sınırlamalar (hepsi açık)
- [ ] **FPP5-H1 / Benchmark discipline:** Her aday özellik/modeli uygun naïve, random-walk, zero-return/base-rate ve basit persistence referanslarına karşı değerlendir; hedefe uygun benchmark seçimini önceden kaydet.
- [ ] **FPP5-H2 / Residual-vs-forecast separation:** Residual ortalaması/otokorelasyonu/variance tanılarını model adequacy için raporla; bunları gerçek dış örneklem tahmin başarısıyla karıştırma.
- [ ] **FPP5-H3 / Genuine out-of-sample:** Parametre, özellik ve eşik seçimini test verisinden ayır; test penceresini model geliştirmede kullanma.
- [ ] **FPP5-H4 / Rolling-origin:** Ardışık kronolojik origin'lerde performansı ölç; olay outcome penceresi çakışmaları ve etiket sızıntısı için purge/embargo uygula.
- [ ] **FPP5-H5 / Horizon-specific accuracy:** 5m/15m/1h/6h/24h hedeflerini ayrı değerlendir; bir ufuktaki başarıyı diğerine genelleme.
- [ ] **FPP5-H6 / Interval coverage:** 80%/95% gibi önceden belirlenmiş aralıkların ampirik coverage değerlerini dış örneklemde, ufuk ve rejim bazında ölç; normal dağılım varsayımını doğrulamadan kullanma.
- [ ] **FPP5-H7 / Probability calibration:** Devam/zayıflama/tersine dönüş olasılıklarını Brier score, log loss ve reliability/calibration analiziyle değerlendir.
- [ ] **FPP5-H8 / Baseline superiority after costs:** Aday modelin baselines'a göre artı değerini, maliyet verisi mevcutsa spread/fee/slippage/latency/market impact sonrası incele; maliyet verisi yoksa kârlılık iddiası kurma.

**Chapter 5 notu:** Residual tanıları, forecast evaluation ve economic evaluation ayrı katmanlardır. Residual testini geçmek, out-of-sample üstünlük veya kârlılık kanıtı değildir. Tüm FPP5 maddeleri NOT TESTED durumundadır.

## L. Kitap çıkarımları uzman rol görevleri
- [ ] BK-001–BK-010 görev manifestini incele; görev bağımlılıklarını ve önceliklerini sabitle.
- [ ] BK-002/BK-003 kaynak hakları, kohort ve veri alanı ön koşullarını salt-okunur doğrula.
- [ ] BK-004/BK-005 FPP ve tarihsel kitap fikirlerini ölçülebilir, yanlışlanabilir tanımlara çevir.
- [ ] BK-008 pozitif, başarısız ve matched-control vaka seçimini tanımla.
- [ ] BK-009 bağımsız metodoloji denetimini originating role'den ayrı yap; bağımsızlık yoksa NOT TESTED de.
- [ ] Her görevde evidence_grade ve execution_status alanlarını zorunlu tut; eksik kanıtı tamamlanmış gibi sunma.

**Ajan görevlendirme sınırı:** Görev kuyruğu ve uzman rol dağılımı oluşturulmuştur; kalıcı/bağımsız arka plan ajan runtime'ı veya ham veri üzerinde tamamlanmış test sonucu anlamına gelmez.


## M. Withers + Henderson × FPP3 karşılaştırmasından türetilen test kuyruğu (2026-12-10)

Kaynak sentezi: [WITHERS_HENDERSON_FPP3_COMPARATIVE_MATRIX_v0.1.md](../synthesis/WITHERS_HENDERSON_FPP3_COMPARATIVE_MATRIX_v0.1.md) ve [Agent Knowledge Packet 002](../agents/AGENT_KNOWLEDGE_PACKET_002_v0.1.md). Aşağıdaki maddeler tarihsel kaynaklardan türetilmiş araştırma hipotezleridir; hiçbiri doğrulanmış bulgu veya doktrin değildir.

- [ ] **WH-F1 / Venue concentration & depth fragility:** Venue bazlı hacim yoğunlaşması, spread ve executable depth resilience; pozitif hareket, başarısız hareket ve matched-control pencerelerinde karşılaştır. OHLCV-only veriyle depth sonucu çıkarma.
- [ ] **WH-F2 / Marginal-vs-average activity proxy:** 5m/15m/1h fiyat ilerlemesi / quote-volume oranlarını, geçmişe dayalı 24h rolling baseline ve saat-gün mevsimselliğiyle karşılaştır. Bu oranı literal market impact veya gerçek marjinal talep diye adlandırma.
- [ ] **WH-F3 / Regime & breadth conditioning:** BTC getiri/volatilite rejimi, cohort breadth ve BTC-relative return etkileşimlerini point-in-time evren ve matched controls ile test et. Ortak BTC faktörünü ayır.
- [ ] **WH-F4 / Pre-event fragility × news:** Haber/olay öncesi spread, depth, volatility ve izinli ise funding/OI koşullarının olay sonrası tepkiyi değiştirip değiştirmediğini timestamp doğrulamasıyla incele. Eşzamanlılık nedensellik değildir.
- [ ] **WH-F5 / Intermediary-like flow proxies:** Venue concentration, trade-size distribution, taker imbalance ve depth replenishment proxy'lerinin bağımsız katkısını test et. Bu proxy'lerden beneficial owner, insider, market maker inventory veya niyet çıkarma.
- [ ] **WH-F6 / Lifecycle state transitions:** Aktivasyon, devam, zayıflama, başarısızlık ve yeniden aktivasyon etiketlerini yalnızca karar anında bilinen verilerle tanımla; state sırası zorunlu değil. Replay tutarlılığı ve inter-rater uyumu değerlendir.

**Ortak metodoloji kapıları:** Önce veri hakkı ve alan erişimi; sonra veri kalite/UTC/venue/quote doğrulaması; one-sided feature cutoff; sabit target; pozitif + başarısız + matched-control örnekler; chronological rolling-origin; overlapping-label purge/embargo; train-only normalization; multiple-testing correction; ufuk ve rejim bazında etki büyüklüğü/belirsizlik. Ekonomik değer iddiası için gerçekçi fee/spread/slippage/latency/market-impact verisi gerekir.

**Şimdiki durum:** WH-F1–WH-F6 = NOT TESTED. Ham OHLCV üzerinde yeni hesaplama yapılmadı. L2 depth, beneficial ownership, issuer/market-maker inventory, derivatives funding/OI ve sosyal/haber arşivi erişimleri doğrulanmadan bu alanlar varsayılamaz. Bu liste Phase 0.3'ü yeniden açmaz ve veri edinme izni vermez.
