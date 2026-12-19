# FULLTEXT_REVIEW_066 — Theissen, Krause, Guhr (2017), Regularities and Irregularities in Order Flow Data

**İnceleme tarihi:** 2026-12-19 (erişim 2026-12-19T01:04Z UTC)
**Eser:** Martin Theissen, Sebastian M. Krause, Thomas Guhr, *Regularities and Irregularities in Order Flow Data*, arXiv:1702.04289v1 [q-fin.TR], 14 Şubat 2017. Faculty of Physics, University of Duisburg-Essen.
**Okunan sürüm:** v1. PDF akışında "arXiv:1702.04289v1 [q-fin.TR] 14 Feb 2017" damgası doğrulandı. v1'de dergi referansı yok; hakemli yayın durumu artefaktta belirtilmedi.
**Arşiv dosyası:** `research/book_archives/1702.04289.pdf` (388229 bayt)
**Git blob SHA-1:** `dd84ef6c95fe8530d30fc37db7c5f9254ec7ed1f` (origin/main ile aynı)
**Okunan kaynak:** Arşiv PDF'inin kendisi; 10/10 sayfa metin katmanı çıkarıldı (pdfjs). Şekiller görsel olarak incelenmedi; şekil değerleri basılı metinden okundu, dijitleştirme yapılmadı.
**Hak durumu:** arXiv açık erişim PDF; lisans metni çıkarılan metinde görünmedi. Okuma ve özetleme araştırma amaçlı. Dayanak veri (NASDAQ Historical TotalView-ITCH, TradingPhysics üzerinden) ticari; veri indirilmedi, veri hakkı alınmadı.
**Kapsam:** Bölüm I–IV tam metin + kaynakça 1–38. SI yok (v1'de bulunmuyor). Spec envanteriyle uyumlu.
**Yöntem:** Tek asistan oturumunda manuel Role A/B/C geçişleri. Role C MEKANİK KONTROLDÜR; bağımsız değerlendirme iddia edilmez (ROLE_PROMPTS: aynı oturumda bağımsızlık simüle edilmez).

## Üç-Fonksiyon Değerlendirme Tablosu (ROLE_PROMPTS)

| Fonksiyon | Desteklenen | Desteklenmeyen | Kanıt tavanı | Test durumu | Referans |
|---|---|---|---|---|---|
| 1. Doğrudan alan kanıtı | 2016 NASDAQ örneğinde: limit emirlerin ezici çoğunluğu silinir (ortalama yalnız %4,4 en az kısmen işlem görür); market emir payı ~%3,7; in-spread limit payı ~%8,5 ve spread dinamiği tarafından koşullanır; in-spread yerleşim dağılımlarına göre 4 küme (C1 large-tick kuyruk rejimi ile C4 small-tick geniş-spread rejimi aynı anda aynı piyasada); market hacmi quote hacmine ayarlanır (AAPL'de %40,5 tam eşleşme); tek market emri impact'i quote arkasındaki gap yapısına bağlı; on-quote yerleşimde alış-satış simetrisi | Kripto veya başka venue'ya genelleme; öngörü/edge iddiası (makale tahmin veya strateji testi yapmaz); nedensel tanımlama; 2016 dışı dönem geçerliliği (yazarlar non-stationarity uyarısı yapar) | Örneklem-içi betimsel istatistik (MSI ölçeğinde E2-eşdeğeri, tarafımızdan yeniden üretilmedi); ticari feed, 96 büyük-cap, 5 gün | Kripto transferi NOT TESTED; hipotezler OPEN | Sec II; III A–D; Fig 1–9; refs [9,11,12,25–33,36–38] |
| 2. Bilimsel yöntem ve kavramsal çerçeve | Gizli market emirlerini trade print'lerden açık kısıtlarla yeniden kurma + pencere duyarlılık kontrolü (1 ms → 0,5 s, küçük değişim); çözülemeyen belirsizliğin açıkça beyanı (N trade → 1..N emir); keskin tepeli karma dağılımlar için CDF üzerinden KS mesafesi; relational k-means + silhouette ile k seçimi; gözlenebilir seçimin gerekçelendirilmesi (mutlak sapma, çünkü tick tüm hisselerde 0,01 $); pseudo-discretization farkındalığı; olumsuz sonucun kaydı (power-law fit ikna edici değil, gelecek işe bırakıldı) | Küme seçiminin örneklem-dışı doğrulaması; küme atamalarına belirsizlik nicelendirmesi; 5 günlük pencerenin temsil gücü | Yöntem deseni olarak güçlü; istatistiksel çıkarım sınırlı örneklem | Yöntem transferi tasarım düzeyinde kabul; uygulamalı test NOT TESTED | III A p2; III B p3–5; III C p6–7; refs [25,26,28,29,38] |
| 3. Keşifçi fikirler ve analojiler | Rejim-koşullu impact: aynı emir türü farklı kitap rejimlerinde farklı fiyat etkisi üretir → tek mekanizmalı modellerin çeşitliliği üretemeyeceği tezi; yüksek emir sayımı + düşük market payı imzasının algoritmik varlığa işaret etmesi (yazar yorumu); pazar-geneli ortalamalara karşı uyarı; ABM'lerin heterojenliği içermesi gereği | Algoritmik varlığın doğrudan ölçümü (çıkarım, ölçüm değil); imzanın kripto katılımcı yapısına taşınması; analojinin mekanizma veya sinyal sayılması | Hipotez üretici; analoji sınırı: 2016 NASDAQ large-cap → kripto tick/ücret/gizli emir rejimleri farklı | OPEN / NOT TESTED | III B p5 Fig 5; III D; IV p8–9; refs [34,35,37] |
## Role A — Knowledge & Provenance

**Kimlik/provenance:** PASS. Başlık, üç yazar, kurum, arXiv kimliği ve v1 damgası PDF içinde doğrulandı. Arşiv blob'u origin/main'de mevcut (388229 bayt). Sayfa sayısı 10; kaynakça 38 kayıt, numaralar eksiksiz sayıldı.

**İddia → referans haritası** (tür: K=kaynak bulgusu, İ=ikincil iddia, Y=yazar yorumu):

| # | İddia | Konum | Tür |
|---|---|---|---|
| A1 | 96 hisse (NASDAQ-100'ün 100 bileşeninden 4'ü veri sağlayıcıda yok), 7–11 Mart 2016, 480 hisse-gün; 10:00–15:30 NY; ms damga, aynı-ms olaylar sıralı | Sec II p1–2; [19–21] | K |
| A2 | Market emri yeniden kurma: [25] uyarlaması; aynı tip ardışık trade'ler, araya başka olay girmemeli, kısmi dolum yalnız son olay, ≤1 ms pencere ([26] "execution <1 ms"); 1 ms→0,5 s dayanıklılık | III A p2 | K+yanıt |
| A3 | N trade kümesi 1..N market emrinden gelebilir; veriden çözülemez; ardışık iki market emri nadir varsayımı | III A p2 | K (sınır beyanı) |
| A4 | AAPL 20160307: market emirlerinin %58'i tek trade; >80 trade'lik kümeler var | Fig 1, p2 | K (tek veri seti) |
| A5 | Yönsüz market emirleri (yalnız gizli emirlere karşı) ort. ~%12, IQR %6,6–16,1; analizden çıkarıldı | Fig 2 MOU, p2–3 | K |
| A6 | Market emir payı ort. ~%3,7; limit emirlerin ort. %4,4'ü en az kısmen işlem görür; çoğunluk silinir; kitap hacmi gün içinde sistematik artmaz/azalmaz | Fig 2 MO/ACT, p3 | K |
| A7 | Paris 2002'de silinme payı yalnız %10 idi → non-stationarity örneği | p3, [27] üzerinden | İ |
| A8 | In-spread limit payı ort. %8,5, yüksek saçılım; spread her zaman in-spread'a izin vermez | Fig 2 SPRD, p3 | K |
| A9 | p̃=(p−p_q)/s; AAPL'de keskin 0,5 tepesi; in-spread anında spread %97 olasılıkla 2 tick | III B, Fig 3ad, p3–4 | K |
| A10 | KS mesafesi + relational k-means [28]; silhouette [29] ile k=4; paylar C1 %33, C2 %21, C3 %26, C4 %20 | III B p3–4, Fig 4 | K (birim belirsizliği: metin C1 için "stocks", C2–C4 için "data sets" der — artefakt, aşağıda) |
| A11 | C1 large-tick kuyruk rejimi [12,30,31]; C4 small-tick (~1/5), eski LSE/Paris profili [32,33]; iki rejim 2016'da aynı anda aynı piyasada | III B p4–5 | K+İ |
| A12 | C1: yüksek emir sayımı + düşük market payı → algoritmik ticaret varlığına işaret; C4 tersi | Fig 5, p5, [34,35] | Y ("hints at", "might be due to") |
| A13 | On-quote yerleşimde alış-satış simetrisi; çoğu limit emrin quote'ta olması ~20 yıldır raporlanır | III C Fig 6, [9,36] | K+İ |
| A14 | d̃=|p−p_q| tercihi: tick sabit 0,01 $, quote fiyatları iki büyüklük mertebesi yayılır; göreli sapmanın pseudo-discretization'ı hisseye göre değişir | III C p6 | K (yöntem gerekçesi) |
| A15 | AAPL: quote'ta ~%56, bir sonraki seviyede ~%14, ilk üç seviyede %75; GOOG: ~%6, ~%2, <%9; C4'te derin seviyeler önemli | Fig 7 metni p6 | K (Fig 7 başlığı "in-spread" der, bağlem off-spread — artefakt) |
| A16 | Power-law fit ikna edici değil; 5 günlük pencere olası neden; C1'de discretization baskın olabilir; fit gelecek işe bırakıldı | III C p6–7; [9,11] karşılaştırması | K (olumsuz sonuç kaydı) |
| A17 | r=(p_a−p_p)/p_p, Eq. (1); gap mekanizması [32]'den (LSE 1999–2002); ABM'de yeniden üretildi [37] | III D p7 | K tanım + İ mekanizma |
| A18 | [32]: midpoint değiştiren emirlerde hacim-korelasyon 0,86, koşulsuz <0,01; bu çalışmada tüm market emirleriyle ort. 0,36 | p7 | İ + K |
| A19 | Göreli hacim (market hacmi / tüketilen quote hacmi), AAPL: =1 %40,5, <1 %53,1, >1 %6,4; diğer hisselerde belirgin değişmez; ~%53,1 sıfır getiri beklentisi; sıfır olmayan getirilerin çoğu gap'ten | Fig 8, p7 | K (tek set + yazar genellemesi) |
| A20 | Getiri dağılımlarında pseudo-discretization [38]; C1 yoğun kitap → impact birkaç tick'e sıkışır; C4 seyrek → geniş dağılım | Fig 9, p7–8 | K |
| A21 | Tek sabit-mekanizmalı modelin bu çeşitliliği üretmesi şüpheli; pazar-geneli ortalamalar dikkatle kullanılmalı | IV p8–9 | Y |

**Boşluklar:** SI yok; dergi/hakem durumu v1'de yok; şekiller dijitleştirilmedi; ham ITCH verisi incelenmedi (ticari, HOLD); Fig 7 başlık/gövde tutarsızlığı ve A10 birim belirsizliği kaynak artefaktı olarak kaydedildi, düzeltilmedi; [26] URL'si basılı haliyle "homw.stm" (kaynak yazım hatası, aynen not edildi).
**Durum:** Kabul. Provenance ve iddia haritası tamam.
## Role B — Technical Science

**Kavramlar:** in-spread/off-spread/crossing yerleşim üçlemesi; spread-koşullu agresiflik p̃; silme baskınlığı (order-to-trade oranı); large-tick/small-tick rejimi; göreli hacim; gap-koşullu tek-emir impact'i; KS+relational kümeleme ile rejim çıkarımı.

**Ölçülebilir konstrüktlar:** iptal oranı (silinen / gelen limit); market payı (MO / tüm emir); in-spread payı; p̃ dağılımı ve CDF-KS matrisi; on-quote payı (off-spread içinde); mutlak sapma d̃ dağılımı; göreli hacim dağılımı (1'de kütle); gap-boyutu koşullu impact r (Eq. 1); küme bazlı silhouette.

**Yanlışlanabilir aday sorular (tümü OPEN / NOT TESTED):**
- **THE-H1 (rejim kümelenmesi):** Kripto enstrümanlarında spread-koşullu in-spread yerleşim dağılımları KS-mesafesi kümelemesiyle ayrık rejimler oluşturur ve küme üyeliği kitap seyrekliği ile tek-taker-emir impact dağılımını havuzlanmış ortalamadan daha iyi açıklar. Yanlışlama: ayrık zaman pencerelerinde silhouette ~0 veya kümeler kararsız, ya da kümeler arası impact farkı yok.
- **THE-H2 (hacim-quote eşleşmesi + gap impact):** Taker hacmi görünür quote hacmine ayarlanır (göreli hacim ≈1'de kütle, önceden bildirilmiş null'a karşı) ve midpoint değişimleri quote arkasındaki ilk gap ile açıklanır. Yanlışlama: 1'de kütle yok; gap impact büyüklüğünü açıklamıyor.
- **THE-H3 (silme baskınlığı + non-stationarity):** Kripto L3 akışında işlem gören limit payı düşüktür ve pencereler arasında kayar; tek pencere sabiti taşınamaz. Yanlışlama: işlem payı yüksek ve zaman içinde kararlı.

**Kontroller/alternatifler:** tick rejimi, gün-içi saat, volatilite rejimi, venue ve ücret (maker-taker) yapısı, gizli/iceberg emirler, feed çözünürlüğü ve saat konvansiyonu, endeks survivorship'i, pencere uzunluğu; sıradan emir akışı, mekanik periyodiklik, venue parçalanması alternatif açıklamaları. Sızıntı-güvenli kronolojik doğrulama; eşik optimizasyonu YOK.
**Veri ihtiyacı:** emir-ID'li L3 ekle/sil/işlem olayları + aggressor tarafı + quote/derinlik, ms saat. Hak-kapılı. Tarihsel indirme HOLD (WF-MR-002 / TASK-MR002-DOCTRINE); yalnız sahip yetkisiyle prospektif canlı toplama düşünülebilir. Bu görevde hiçbir veri indirilmedi.
**Test edilemeyen:** algoritmik katılımcı varlığı doğrudan gözlenemez (A12 imzası çıkarımdır); gizli emir hacmi; emir niyeti. **Durum:** Kabul; hipotezler OPEN.
## Role C — Mekanik Red-Team Kontrolü (aynı oturum — bağımsız DEĞİL)

| Madde | Sonuç | İncelenen kanıt / sınır |
|---|---|---|
| Kimlik, sürüm, hash | PASS | PDF akışında v1 damgası; git ls-tree blob dd84ef6c…, 388229 bayt |
| Kapsam tamlığı | PASS | 10/10 sayfa; refs 1–38 sayıldı; SI yok |
| Sayı izlenebilirliği | PASS (sınırlı) | Tüm sayılar sayfa/bölüme bağlı; şekil değerleri basılı metinden, dijitleştirme yok |
| Konstrükt geçerliliği (MO kurma) | PASS (sınırlı) | Yazarlar yaklaşık olduğunu beyan eder; 1..N belirsizliği; %12 yönsüz dışlama; hidden-trade yönü bilinmez |
| İç tutarlılık | PASS (artefakt kaydı) | Fig 7 başlığı "in-spread" vs gövde off-spread; A10 stocks/data-sets birimi; [26] URL yazımı — kaynakta bırakıldı, uydurma düzeltme yapılmadı |
| Nedensel dil | PASS | A12 "hints at" olarak işaretli; gap ilişkisi korelasyonel + ABM desteği [37], nedensel tanımlama iddiası yok |
| Seçilim/survivorship | PASS (sınırlı) | 96 large-cap, 4 eksik ticker, 5 gün, ilk/son 30 dk dışarıda; sınırlar taşındı |
| Kripto transferi | NOT TESTED | Veri yok, hak yok, HOLD; hiçbir hipotez yükseltilmedi |
| Bağımsızlık | FAIL (tasarım gereği) | Aynı oturum mekanik kontrolü; ROLE_PROMPTS gereği bağımsız doğrulama İDDİA EDİLMEZ |

**Kapsam:** yalnız bu PDF ve repo içi metadata. **Reviewer sınırı:** tek model/oturum; insan veya istatistiksel bağımsızlık yok.

## Orchestrator Uzlaştırması

- **Kabul edilen (kaynak sınırı içinde, 2016 NASDAQ örneklemi):** silme baskınlığı; spread-koşullu yerleşim; 4-küme rejim çeşitliliği ve aynı-anda biraradalık; hacim-quote eşleşmesi; gap-impact ilişkisi; alış-satış simetrisi; power-law fit'in bu örneklemde ikna edici olmadığı (olumsuz sonuç korunur).
- **Yalnız hipotez:** THE-H1/H2/H3; algoritmik-varlık imzası; her kripto transferi.
- **Reddedilen/yükseltilmeyen:** sinyal/edge okuması; 2016 sabitlerinin (%40,5; 0,36; %97; %4,4) kriptoya mekanik taşınması; "doğrulanmış eşik/kohort/ufuk" dili; A12'nin ölçüm sayılması.
- **Çözülmemiş:** Fig 7 başlık/gövde birimi; A10 stocks/data-sets belirsizliği; uzun pencerede power-law (yazarlar gelecek işe bıraktı).
- **Sonraki adım:** AGENT_KNOWLEDGE_PACKET_074 üretimi; ardından kaynak 2: 1504.04354 v2 (review 067). 064/065 retrofit kuyrukta (spec §2).
- **Kabul durumu:** ROLE_PROMPTS yedi zorunlu içerik karşılandı; review kabul.

## Kanıt ve Eylem Sınırı

Açık beyan: OHLCV analizi YAPILMADI; sinyal/eşik optimizasyonu YAPILMADI; işlem YAPILMADI; OKX CryptoScalp Pro'da değişiklik YAPILMADI; MomentumRadarCollector ve QuANN_Forecast'a dokunulmadı. Tarihsel veri indirme HOLD'u (WF-MR-002) ihlal edilmedi — hiçbir piyasa verisi indirilmedi. Hiçbir hipotez yükseltilmedi; hiçbir kohort, eşik, ufuk veya işlem kuralı doğrulanmadı. Kanıt tavanı: kaynak-içi betimsel bulgu (E2-eşdeğeri, yeniden üretilmedi); kripto uygulaması OPEN / NOT TESTED.