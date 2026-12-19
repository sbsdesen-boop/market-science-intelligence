# Agent Knowledge Packet 074 — Theissen et al.: Order Flow Regularities (NASDAQ ITCH, 2016)

**Source:** Martin Theissen, Sebastian M. Krause, Thomas Guhr, *Regularities and Irregularities in Order Flow Data*, arXiv:1702.04289v1 [q-fin.TR] (14 Şubat 2017).
**Archive:** `research/book_archives/1702.04289.pdf`
**Git blob SHA-1:** `dd84ef6c95fe8530d30fc37db7c5f9254ec7ed1f`
**Review:** `FULLTEXT_REVIEW_066_THEISSEN_ORDER_FLOW_REGULARITIES.md`

## Provenance
Ekonofizik / piyasa mikroyapısı; v1 preprint, v1'de dergi referansı yok. Arşiv PDF'i açıldı, v1 damgası doğrulandı; 10/10 sayfa, Bölüm I–IV + kaynakça 1–38 okundu; SI yok. Şekiller görsel incelenmedi; değerler basılı metinden okundu. Dayanak veri ticari NASDAQ Historical TotalView-ITCH (TradingPhysics); veri indirilmedi, hak alınmadı. Role C aynı oturumda mekanik kontroldür, bağımsız değerlendirme değildir.

## Concepts and Candidate Mappings
- **Silme baskınlığı:** limit emirlerin ort. yalnız %4,4'ü en az kısmen işlem görür; market emir payı ~%3,7. Kitap çoğunlukla işlemle değil iptalle temizlenir. Paris 2002'de silinme %10 idi [27] → oranlar dönem-bağımlı (non-stationarity); tek pencere sabiti taşınamaz.
- **Spread-koşullu yerleşim:** in-spread pay ort. ~%8,5; göreli fiyat p̃=(p−p_q)/s dağılımını spread dinamiği koşullar. AAPL'de in-spread anında spread %97 olasılıkla 2 tick → p̃=0,5 zorunlu. Discretization, davranışsal görünen tepeler üretir; yorumdan önce mekanik kısıt elenmelidir.
- **Dört rejimin biraradalığı:** CDF-KS mesafesi + relational k-means, silhouette ile k=4; C1 %33 large-tick kuyruk rejimi, C4 %20 small-tick geniş-spread rejimi, C2/C3 ara. İki farklı mikroyapı aynı anda aynı piyasada yaşar → pazar-geneli ortalamalara dikkat; tek sabit-mekanizmalı model şüpheli.
- **Hacim-quote eşleşmesi + gap impact:** AAPL'de market hacmi quote hacmine tam eşit %40,5, altında %53,1 (sıfır getiri), üstünde %6,4; sıfır olmayan impact çoğunlukla quote arkasındaki ilk gap'ten gelir (Eq. 1; [32] LSE mekanizması, [37] ABM desteği). Tüm market emirlerinde hacim korelasyonu ort. 0,36; [32]'de koşullu 0,86 / koşulsuz <0,01 — koşullandırma sayıyı tamamen değiştirir.
- **Aday imza (çıkarım, ölçüm değil):** yüksek emir sayımı + düşük market payı → algoritmik varlığa işaret (yazar yorumu, "hints at"); kripto katılımcı yapısına doğrudan taşınamaz.

## THE-H1 & THE-H2 & THE-H3 — OPEN / NOT TESTED
(Bkz. Review 066, Role B.) H1: spread-koşullu yerleşim dağılımları KS-kümelemesiyle ayrık rejimler oluşturur ve rejim, kitap seyrekliği ile tek-emir impact dağılımını havuzlanmış ortalamadan iyi açıklar. H2: taker hacmi görünür quote hacmine ayarlanır (göreli hacim ≈1'de kütle) ve midpoint değişimi ilk gap ile açıklanır. H3: işlem gören limit payı düşüktür ve pencereler arası kayar. Test için emir-ID'li L3 ekle/sil/işlem + aggressor tarafı + quote/derinlik + ms saat gerekir. Hak-kapılı; tarihsel indirme HOLD (WF-MR-002). Hiçbiri bizim verimizde test edilmedi; hipotez yükseltmesi yok.

## Evidence and Action Boundary
Piyasa verisi analizi YAPILMADI. OHLCV analizi, sinyal/eşik optimizasyonu, işlem, OKX değişikliği YOK. Hiçbir kohort, eşik, ufuk veya işlem kuralı DOGRULANMADI. 2016 NASDAQ sabitleri (%4,4; %3,7; %40,5; 0,36; %97) kriptoya mekanik taşınamaz. Bot entegrasyonu yok; MomentumRadarCollector ve QuANN_Forecast'a dokunulmadı.
## Scientific Audit Addendum — 2026-12-19

### Agent-safe interpretation
- Doğrudan kanıt 96 NASDAQ-100 large-cap hissesi, 7–11 Mart 2016, 10:00–15:30 NY, 480 hisse-gün ile sınırlıdır. Makale öngörü veya strateji testi İÇERMEZ; betimsel mikroyapı istatistiğidir.
- Market emirleri trade print'lerden yaklaşık yeniden kurulur; N trade → 1..N emir belirsizliği veriden çözülemez; yönsüz MO'lar (~%12, gizli emirlere karşı) analiz dışıdır. "%58 tek trade" ve "%40,5" AAPL 20160307 tek veri setine aittir; "diğer hisselerde değişmez" yazar genellemesidir.
- Kaynak artefaktları korunur: Fig 7 başlığı "in-spread" der, gövde off-spread bağlamındadır; küme paylarında stock/data-set birimi karışık kullanılır; [26] URL'si "homw.stm" olarak basılıdır. Uydurma düzeltme yapılmadı.
- Power-law fit bu örneklemde ikna edici DEĞİL (olumsuz sonuç kaydı); yazarlar 5 günlük pencere ve discretization'ı olası neden sayar, fit'i gelecek işe bırakır.

### Evidence labels
- **Verified (kaynak içi):** 2016 örneklemindeki betimsel oranlar, dağılım farkları, alış-satış simetrisi; yeniden kurma penceresi dayanıklılığı (1 ms → 0,5 s, küçük değişim).
- **Source claim:** [32] LSE 0,86 / <0,01 ve [27] Paris %10 ikincil sayıları; "çoğu limit quote'ta" literatür uzlaşısı [9,36].
- **Hypothesis:** THE-H1/H2/H3; algoritmik-varlık imzası; her kripto transferi.
- **Not established:** öngörü edge'i, yön tahmini, nedensel tanımlama, venue/dönem genelliği, küme atamalarının örneklem-dışı geçerliliği.

### Test contract (prospective only)
Venue, enstrüman, saat konvansiyonu, derinlik bantları, tick rejimi, ufuk ve metrikler önceden bildirilir; her özellik yalnız kesim anından önce gözlenmiş olaylardan hesaplanır; kronolojik walk-forward + dokunulmamış holdout; iptal oranı, göreli hacim dağılımı ve KS-kümeleri basit baseline'larla (havuzlanmış ortalama, rastgele yerleşim null'u) karşılaştırılır; rejim/venue ayrımları, gecikme ve belirsizlik raporlanır. Makalenin 2016 sabitleri mekanik taşınmaz. Bu packet tarihsel kripto verisi, backtest veya bot entegrasyonu YETKİLENDİRMEZ; canlı ileri toplama ayrı sahip yetkisine tabidir (WF-MR-002 HOLD'u sürer).