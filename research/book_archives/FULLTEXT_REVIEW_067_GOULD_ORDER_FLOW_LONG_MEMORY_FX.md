# FULLTEXT_REVIEW_067 — Gould, Porter, Howison (2015), The Long Memory of Order Flow in the Foreign Exchange Spot Market

**İnceleme tarihi:** 2026-12-19 (erişim 2026-12-19T01:10Z UTC)
**Eser:** Martin D. Gould, Mason A. Porter, Sam D. Howison, *The Long Memory of Order Flow in the Foreign Exchange Spot Market*, arXiv:1504.04354v2 [q-fin.TR], 22 Ekim 2015. CFM–Imperial Institute of Quantitative Finance; Oxford (OCIAM, CABDyN, Oxford–Man).
**Okunan sürüm:** v2. PDF akışında "arXiv:1504.04354v2 [q-fin.TR] 22 Oct 2015" damgası doğrulandı. Gövde başlığında "October 23, 2015" yazar (damga ile 1 gün fark — artefakt, düzeltilmedi). v2'de dergi referansı yok; hakemli yayın durumu artefaktta belirtilmedi.
**Arşiv dosyası:** `research/book_archives/1504.04354.pdf` (988768 bayt)
**Git blob SHA-1:** `b3d87b3dfbc67d2b420a08acb4c20fbbfbae08b3` (origin/main ile aynı)
**Okunan kaynak:** Arşiv PDF'inin kendisi; 38/38 sayfa metin katmanı çıkarıldı (pdfjs). Şekiller görsel incelenmedi; şekil değerleri basılı metinden okundu, dijitleştirme yapılmadı.
**Hak durumu:** arXiv açık erişim PDF; lisans metni çıkarılan metinde görünmedi. Dayanak veri Hotspot FX'ten yazarlara özel izinle sağlanmış (Acknowledgements); veri tarafımızdan indirilmedi, hak alınmadı.
**Kapsam:** Bölüm 1–7 + Ek A/B/C + kaynakça 1–72 + Tablo 1–4. Spec envanteriyle birebir uyumlu.
**Yöntem:** Tek asistan oturumunda manuel Role A/B/C geçişleri. Role C MEKANİK KONTROLDÜR; bağımsız değerlendirme iddia edilmez (ROLE_PROMPTS).

## Üç-Fonksiyon Değerlendirme Tablosu (ROLE_PROMPTS)

| Fonksiyon | Desteklenen | Desteklenmeyen | Kanıt tavanı | Test durumu | Referans |
|---|---|---|---|---|---|
| 1. Doğrudan alan kanıtı | Hotspot FX 2010 örneğinde: emir-işaret serilerinde uzun bellek, H≈0,7 (DFA 0,70–0,72; LPR 0,74–0,79), üç paritede ve 30 günün her gününde; gün-içi tek-gün serilerinde bile (birleştirme olmadan) Lo testi kısa belleği %5'te reddeder; gün-aşırı serilerde sonuçlar aynı (Tablo 3/4); Berkes testi 0/1/2 kırılma null'unu %1'de tüm serilerde reddeder → günlük-sınır artefaktı hipotezi bu örneklemde reddedilir; kısa laglarda (~25 olaya kadar) zayıf negatif ACF; satış payı ≈%50; gelişler gidişleri azıcık aşar (gün içi birikim) | Getiri öngörülebilirliği (etkinlik paradoksu açık bırakılır); emir boyutları/fiyatlar (yalnız işaret serisi); kripto veya başka venue genellemesi; mekanizmanın doğrudan ölçümü (bu veride broker kimliği YOK) | Örneklem-içi çok-estimatörlü istatistiksel test (E2/E3-eşdeğeri tasarım, tarafımızdan yeniden üretilmedi); 2010, 3 parite, 08–17 GMT | Kripto transferi NOT TESTED; hipotezler OPEN | Sec 4–5, Tablo 1–4, Fig 1–10; Ek B/C |
| 2. Bilimsel yöntem ve kavramsal çerçeve | Birleştirme-artefaktı hipotezini tasarım düzeyinde dışlama (tek-gün yeterli N); çok-estimatörlü üçgenleme (ACF, pox, Lo+Andrews plug-in, DFA, LPR) ve parametre duyarlılığının açık raporu (LPR'de c seçimi H'yi 0,5'e kadar indirir — estimator zayıflığı itirafı); CUSUM ECDF + ampirik null (100000 seri × 1000000 N(0,1)); Berkes kırılma testi; işaret dönüşümüyle moment garantisi; test kapsamının dürüst sınırı (yalnız 0–2 kırılma; çok-kırılmalı modeller aşırı-uydurma riski) | Evrensel q/c seçim kuralı (yok, kaynak beyanı); 3+ kırılmanın dışlanması; örneklem-dışı tahmin performansı | Yöntem deseni güçlü ve taşınabilir; H kestirimi yöntem-bağımlı | Sızıntı/non-stationarity kontrol tasarımı olarak kabul; uygulamalı test NOT TESTED | Sec 2.3, 5.1–5.3; Ek A/B/C; Eq 9–10, 25–29, 38–40 |
| 3. Keşifçi fikirler ve analojiler | Order-splitting (meta-emir bölme) kalıcılığın aday kaynağı; QCLOB kredi-görünürlüğü → herding zayıf argümanı; kısa-lag negatif ACF'nin çok-katılımcı araya-girmesinden doğması (aktivite düzeyine bağlı imza); 7/24 piyasada günlük sınırın zayıflığı (unwind deadline yok, saat-dilimi heterojenliği); etkinlik paradoksu: akış öngörülebilir ama getiri değil (likidite ofseti hipotezleri) | Mekanizma atamasının bu veriyle kanıtlanması (broker-ID yok; Gerig/Tóth ikincil); 7/24 kripto = FX benzerliğinin otomatik geçerliliği; akış belleğinin işlem sinyaline dönüşmesi | Hipotez üretici; analoji sınırı: 2010 FX QCLOB → kripto venue/ücret/görünürlük farklı | OPEN / NOT TESTED | Sec 3, 6–7; refs [2,13,14,24,25,35,41,45,67,69] |
## Role A — Knowledge & Provenance

**Kimlik/provenance:** PASS. Üç yazar, kurumlar, v2 damgası PDF içinde doğrulandı. Arşiv blob'u origin/main'de mevcut (988768 bayt). 38 sayfa; kaynakça 72 kayıt; Tablo 1–4 tamam.

**İddia → referans haritası** (K=kaynak bulgusu, İ=ikincil iddia, Y=yazar yorumu/konjektürü):

| # | İddia | Konum | Tür |
|---|---|---|---|
| A1 | Hotspot FX; EUR/USD, GBP/USD, EUR/GBP; Mayıs–Haziran 2010, 30 işlem günü; 08:00–17:00 GMT (hacmin >%70'i); FX 7/24 | Sec 4 p8 | K |
| A2 | BIS 2010: FX ~4,0 trilyon USD/gün; spot ~%37; spotun ~%40'ı elektronik; çok-kurumlu elektronik platformlar ~0,6 trilyon; Hotspot ~21,5 milyar ≈ ~%4 | Sec 4, [4,39] | İ |
| A3 | QCLOB: ikili kredi limitleri → her kurum havuzun farklı altkümesini görür; >60 parite; parite başına ayrı LOB, fiyat-zaman önceliği | Sec 4, [29,37,38] | K+İ |
| A4 | Tablo 1: ort. geliş 4533550,8 / 4340345,4 / 2932726,8 (EUR/USD, GBP/USD, EUR/GBP); min–max verilir; gelişler gidişleri azıcık aşar → aktif emir birikimi | Tablo 1 p9 | K |
| A5 | Tablo 2: satış payı ort. %50,008 / %50,135 / %49,894 (geliş); gidiş benzer; her gün ≈%50 | Tablo 2 p9 | K |
| A6 | İşaret serisi L_i=±1 (alış −1, satış +1), Eq. (9); boyut yerine işaret: boyutlar mertebelerce değişir, işaret tüm momentleri garanti eder | Sec 2.3 p5–6 | K (yöntem) |
| A7 | ~25 olaya kadar ACF ± salınır, negatif kısa-lag, büyüklük <~0,1; her günde mevcut → dayanıklı | Fig 1, Sec 5.1 p10 | K |
| A8 | Lag ~50 sonrası ortalama ACF binlerce olay boyunca pozitif (log-log) | Fig 2 p12 | K |
| A9 | R/S eğimi k<~10000 için ≈0,5, üstünde >0,5; B=100 blok, B∈[10,1000] benzer | Fig 3 p13 | K |
| A10 | Lo testi: incelenen tüm q'larda VE Andrews AR(1) plug-in q̂ (Eq. 29) ile %5'te kısa-bellek null'u reddi, 3 parite × 30 gün | Fig 4 p14, Sec 5.1 | K |
| A11 | DFA m_min=100: m<~25'te negatif ACF baskın, m>~100'de log-log doğrusal | Fig 5 p15 | K (parametre gerekçesi) |
| A12 | LPR: plato yok; c=√N [26] seçildi; c=0,1×(N/2) [62] ile H≈0,5 çıkar — yazarlar diğer testler ışığında makul bulmaz; c-duyarlılığı LPR zayıflığı | Fig 6 p15–16 | K+Y |
| A13 | Tablo 3 (gün-içi): DFA geliş 0,70(0,04) / 0,72(0,04) / 0,72(0,02); gidiş 0,70/0,72/0,71; LPR geliş 0,74(0,03) / 0,74(0,03) / 0,79(0,04); ortalamalar 0,5'in çok SD üstünde; H≈0,7 iyi kestirim | Tablo 3 p18 | K |
| A14 | Gün-aşırı: D_i ikinci yarı + D_{i+1} ilk yarı, 29 çift; aynı parametreler; Tablo 4 DFA 0,71–0,73, LPR 0,74–0,79 → gün-içi ile çok benzer | Sec 5.2, Tablo 4 p19 | K |
| A15 | Normalize CUSUM r̃ (Eq. 10): EUR/GBP'de 0 civarı sıçrama yok (sınır tespiti çok zayıf); EUR/USD ve GBP/USD'de küçük sıçrama; null 100000 seri × 1000000 iid N(0,1) | Fig 9 p21, Sec 5.3 | K |
| A16 | Berkes M testi (0/1/2 kırılma): tüm gün-içi ve gün-aşırı serilerde %1'de null reddi → Axioglou–Skouras artefakt hipotezi güçlü reddedilir | Fig 10 p22, Ek C, Eq 38–40; %1 kritik ≈1,72 | K |
| A17 | Order-splitting > herding: QCLOB görünürlüğü herding'i zayıflatır ama H diğer platformlarla benzer → splitting baskın aday; broker-ID kanıtı Gerig [25] ve Tóth [67,69]'dan (LSE) | Sec 6 p23 | Y+İ (bu veride broker-ID yok) |
| A18 | Kısa-lag negatif ACF konjektürü: çok katılımcı → farklı brokerlardan emirler araya girer (Tóth: broker-içi pozitif, broker-arası negatif); düşük aktiviteli piyasalarda gözlenemez | Sec 6 p23–24, [67] | Y+İ |
| A19 | FX 7/24 vs LSE 08:00–16:30: zorunlu gün-sonu unwind yok; saat-dilimi heterojenliği; günlük strateji sıfırlama yok → günlük sınır daha az belirgin | Sec 6 p24, [35,45,65] | Y |
| A20 | Sınır: yalnız 0–2 kırılma test edildi; çok sayıda kırılma dışlanamaz; çok-kırılmalı modeller zor kestirilir, öngörüye elverişsiz, aşırı-uydurma riskli; uzun bellek + kırılma birarada olabilir; hisse piyasalarında kırılma etkisi daha büyük olabilir | Sec 6 p24–25 | K (sınır beyanı)+Y |
| A21 | Etkinlik paradoksu: akış uzun-bellekli iken getiri neden öngörülemez? İki rakip hipotez: self-organized kritik denge [13,14] vs akış-likidite negatif korelasyon ofseti [24,41]; uzlaşı yok | Sec 7 p26 | İ+Y |
| A22 | Ek A: ρ(k)~k^(−α)L(k); H=1−α/2 (Eq. 18), H=(β+1)/2 (Eq. 19); Mandelbrot Teorem A.1 (fBm limiti); H=1/2 kısa bellek. Ek B: Lo V(q), %5 asimptotik kritik bölge [0,809; 1,862]; Newey–West σ̂(q); DFA Eq. 30–32; LPR Eq. 33–37, Robinson optimal c bilinmeyen H'ye bağlı | Ek A/B p26–31 | K (teknik) |

**Boşluklar / artefaktlar:** gövde tarihi 23 Oct vs damga 22 Oct (1 gün); Eq. (10) ikinci dal paydası "(r − r*)" olarak basılı, r tanımsız görünüyor (olası dizgi hatası — uydurma düzeltme YAPILMADI); [29] QCLOB companion arXiv:1310.8387 olarak anılır (spec envanterindeki 080 kaynağı 1502.00680 ile kimlik eşleşmesi o kaynak okunduğunda doğrulanacak); şekiller dijitleştirilmedi; ham Hotspot verisi incelenmedi; dergi durumu v2'de yok.
**Durum:** Kabul.
## Role B — Technical Science

**Kavramlar:** uzun bellek (ACF toplamı ıraksar); Hurst üsteli; emir-işaret serisi (geliş/gidiş); birleştirme artefaktı vs gerçek uzun bellek; yapısal kırılma; QCLOB görünürlük yapısı; order-splitting; etkinlik paradoksu.

**Ölçülebilir konstrüktlar:** ±1 işaret serisi; örneklem ACF; DFA-H (m_min önceden bildirilmiş); LPR-H (c duyarlılık eğrisiyle); Lo V(q) (q taraması + AR(1) plug-in); Berkes M (0/1/2 kırılma); normalize CUSUM r̃; satış payı; geliş−gidiş farkı.

**Yanlışlanabilir aday sorular (tümü OPEN / NOT TESTED):**
- **GOU-H1 (gün-içi uzun bellek):** Kripto emir-işaret serileri tek-seans pencerelerinde (birleştirme olmadan) uzun bellek gösterir; DFA, Lo ve Berkes üçgenlemesi aynı yönde olur. Yanlışlama: Lo reddetmez ve/veya Berkes kırılma lehine döner; estimatorler arası H≈0,5.
- **GOU-H2 (aktivite-koşullu kısa-lag negatif ACF):** Yüksek olay-hızlı enstrümanlarda ilk ~onlarca olay lagında negatif ACF çukuru, uzun lagda pozitif kalıcılık; çukur derinliği aktiviteyle artar. Yanlışlama: yüksek aktivitede çukura rastlanmaz veya aktiviteyle ilişkisizdir.
- **GOU-H3 (etkinlik paradoksu tasarımı):** Akış işaret belleği pozitifken eşzamanlı midpoint getiri otokorelasyonu ≈0 kalır (likidite ofseti adayı). Yanlışlama: maliyet-sonrası basit akış-takibi öngörülebilirlik üretir (paradoks bu örneklemde çözülür) veya akış belleği yoktur. Yalnız tasarım; strateji testi YOK.

**Kontroller/alternatifler:** olay-zamanı vs saat-zamanı; 7/24 kriptoda seans tanımı (günlük kapanış yok — FX'e benzer; funding/bakım pencereleri aday yapay sınır); haber/rejim kırılmaları; tick/lot discretization; venue görünürlük ve ücret yapısı (kriptoda ikili kredi yok → herding kanalı farklı); aktivite düzeyi; m_min/c/q önceden bildirimi + duyarlılık taraması; surrogate/null seriler; kronolojik walk-forward. Eşik optimizasyonu YOK.
**Veri ihtiyacı:** emir-ID'li tam geliş/gidiş L3 akışı (iptal vs işlem ayrımı), ms saat, venue izni. Hak-kapılı; tarihsel indirme HOLD (WF-MR-002). Bu görevde veri indirilmedi.
**Test edilemeyen:** broker/katılımcı kimliği (veri yok); order-splitting'in doğrudan atfı; gizli meta-emir programı. **Durum:** Kabul; hipotezler OPEN.
## Role C — Mekanik Red-Team Kontrolü (aynı oturum — bağımsız DEĞİL)

| Madde | Sonuç | İncelenen kanıt / sınır |
|---|---|---|
| Kimlik, sürüm, hash | PASS | v2 damgası PDF akışında; blob b3d87b3d…, 988768 bayt, 38 sayfa |
| Kapsam tamlığı | PASS | 1–7 + Ek A/B/C + refs 1–72 + Tablo 1–4 sayıldı |
| Sayı izlenebilirliği | PASS (sınırlı) | Tablo değerleri basılı metinden; şekil eğimleri metindeki ifadelerden; dijitleştirme yok |
| Estimator duyarlılığı | PASS | LPR c-bağımlılığı ve H≈0,5 alternatifi açıkça kaydedildi; DFA tercih gerekçesi taşındı |
| Nedensel dil | PASS | splitting/herding atfı argüman olarak etiketli; bu veride broker-ID olmadığı belirtildi; Gerig/Tóth ikincil |
| Test kapsamı dürüstlüğü | PASS (sınırlı) | 0–2 kırılma sınırı ve çok-kırılma olasılığı kaynakta açık; review'da korundu |
| İç tutarlılık / artefakt | PASS (kayıt) | Tarih 1-gün farkı; Eq. 10 "(r−r*)" paydası; [29] kimlik notu — düzeltilmedi, kaydedildi |
| Seçilim | PASS (sınırlı) | 3 likit parite, 30 gün, 08–17 GMT penceresi; 2010 dönemi; QCLOB kurumsal venue |
| Kripto transferi | NOT TESTED | Veri yok, hak yok, HOLD; hipotez yükseltilmedi |
| Bağımsızlık | FAIL (tasarım gereği) | Aynı oturum mekanik kontrolü; bağımsız doğrulama İDDİA EDİLMEZ |

**Kapsam:** yalnız bu PDF ve repo metadata. **Reviewer sınırı:** tek model/oturum.

## Orchestrator Uzlaştırması

- **Kabul edilen (kaynak sınırı içinde, Hotspot FX 2010):** gün-içi ve gün-aşırı işaret serilerinde H≈0,7 uzun bellek; Lo ve Berkes testlerinin reddi; kısa-lag negatif ACF; ≈%50 satış dengesi; LPR'nin c-duyarlılığı (olumsuz yöntem bulgusu korunur).
- **Yalnız hipotez:** GOU-H1/H2/H3; splitting-mekanizma atfı; herding-zayıflığı argümanı; 7/24 kripto benzerliği; her kripto transferi.
- **Reddedilen/yükseltilmeyen:** "H=0,7 işlem sinyalidir" okuması; getiri öngörülebilirliği iddiası (paradoks açık); H≈0,7 / m_min=100 / c=√N sabitlerinin kriptoya yeniden-kestirimsiz taşınması; LPR nokta kestirimlerinin tek başına kanıt sayılması; "tüm kırılma hipotezleri dışlandı" genellemesi (yalnız 0–2).
- **Çözülmemiş:** etkinlik paradoksunun hangi mekanizmayla çözüldüğü; uzun bellek + çok-kırılma birlikteliği; [29] (1310.8387) ile spec 080 (1502.00680) kimlik eşleşmesi — kaynak 080 okunduğunda netleşecek.
- **Sonraki adım:** AGENT_KNOWLEDGE_PACKET_075; ardından kaynak 3: 1506.02802 v2 (review 068, TEORİK). 064/065 retrofit kuyrukta.
- **Kabul durumu:** ROLE_PROMPTS yedi zorunlu içerik karşılandı; review kabul.

## Kanıt ve Eylem Sınırı

Açık beyan: OHLCV analizi YAPILMADI; sinyal/eşik optimizasyonu YAPILMADI; işlem YAPILMADI; OKX CryptoScalp Pro'da değişiklik YAPILMADI; MomentumRadarCollector ve QuANN_Forecast'a dokunulmadı. Tarihsel veri indirme HOLD'u (WF-MR-002) ihlal edilmedi — hiçbir piyasa verisi indirilmedi. Hiçbir hipotez yükseltilmedi; hiçbir kohort, eşik, ufuk veya işlem kuralı doğrulanmadı. Kanıt tavanı: kaynak-içi istatistiksel test bulgusu (yeniden üretilmedi); kripto uygulaması OPEN / NOT TESTED.