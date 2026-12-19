# FULLTEXT_REVIEW_069 — Garcia, Tessone, Mavrodiev, Perony (2014), The Digital Traces of Bubbles: Feedback Cycles in the Bitcoin Economy

**İnceleme tarihi:** 2026-12-19 (erişim 2026-12-19T01:30Z UTC)
**Eser:** David Garcia, Claudio J. Tessone, Pavlin Mavrodiev, Nicolas Perony, *The digital traces of bubbles: feedback cycles between socio-economic signals in the Bitcoin economy*, arXiv:1408.1494v1 [physics.soc-ph], 7 Ağustos 2014. Chair of Systems Design, ETH Zurich.
**Okunan sürüm:** v1. PDF akışında "arXiv:1408.1494v1 [physics.soc-ph] 7 Aug 2014" damgası doğrulandı. v1'de dergi referansı yok; hakemli yayın durumu artefaktta belirtilmedi. NOT: Bu, 064'te incelenen Garcia–Schweitzer (1506.01513) çalışmasından FARKLI bir makaledir.
**Arşiv dosyası:** `research/book_archives/1408.1494.pdf` (1710166 bayt)
**Git blob SHA-1:** `d3e721eef4239856b5a3cb54b2e3bb8c33641a86` (origin/main ile aynı)
**Okunan kaynak:** Arşiv PDF'inin kendisi; 28/28 sayfa (16 ana + 12 ESM) metin katmanı çıkarıldı (pdfjs). Şekiller görsel incelenmedi; caption ve gövde tarifleri okundu. ESM'de fi/fl ligatürleri çıkarma sırasında düştü (ör. "identi\u001cer"→identifier) — ÇIKARMA artefaktı, kaynak hatası değil; anlamlar bağlamdan tam.
**Hak durumu:** arXiv açık erişim PDF; lisans metni çıkarılan metinde görünmedi. Dayanak veriler halka açık kaynaklardan (blockchain, Google Trends, Topsy, Facebook, bitcoincharts, SourceForge, stats.grok.se) yazarlarca 2013'te indirilmiş; tarafımızdan hiçbir veri indirilmedi.
**Kapsam:** Ana Bölüm 1–4 + kaynakça 1–40 + ESM S1–S7 (Tablo S1–S7, Şekil S1–S5). Spec envanteriyle birebir uyumlu.
**Yöntem:** Tek asistan oturumunda manuel Role A/B/C. Role C MEKANİK KONTROLDÜR; bağımsız değerlendirme iddia edilmez (ROLE_PROMPTS).

## Üç-Fonksiyon Değerlendirme Tablosu (ROLE_PROMPTS)

| Fonksiyon | Desteklenen | Desteklenmeyen | Kanıt tavanı | Test durumu | Referans |
|---|---|---|---|---|---|
| 1. Doğrudan alan kanıtı | Bitcoin 2010–2013 örneğinde (kripto-YERLİ tarihsel kanıt): iki pozitif geri besleme döngüsü — sosyal (P→S 0,386; S→W 0,243; W→P 0,100) ve benimseme (P→S; S→U 0,158; U→P 0,137) — durağan farklar üzerinde VAR(1) ile; NEGATİF S→P (−0,233): en büyük 4 günlük fiyat düşüşünün 3'ünü bir önceki günün 1., 4., 8. en büyük arama sıçraması önceler; döngüler vekil-sinyal (Wikipedia/Facebook/blokzincir kullanıcı) ve market/para-birimi (EUR/CNY; BTC-China/BTC-de) değişimlerinde dayanıklı; döngüler P3'te (2012 sonu–2013) var, P1+P2'de yok; madencilik-maliyeti taban değeri fiyatı neredeyse hep alttan sınırlar, iki temas olayı dönemleri ayırır (≈18 Eki 2011; 28 Kas 2012 halving) | Nedensel tanımlama (Granger-öngörü ilişkisi, müdahale kanıtı değil); örneklem-DIŞI tahmin doğrulaması (P3 rekonstrüksiyonu örneklem-içi); 2013 sonrası / modern çok-borsalı kripto rejimine genelleme; çöküşlerin açıklanması (döngüler yükselişi açıklar; çöküşler dış olaylara atfedilir) | Kaynak-içi kontrollü VAR + dayanıklılık (E2/E3-eşdeğeri tasarım; tarafımızdan yeniden üretilmedi); Mt. Gox referanslı, 2010–2013 | Modern kriptoya transfer NOT TESTED; hipotezler OPEN | Sec 2–3, Tablo 1–2, Fig 1–3; ESM S2–S7 |
| 2. Bilimsel yöntem ve kavramsal çerçeve | Sinyal başına çok-vekilli üçgenleme (P: 4 market; S: Google+Wikipedia; W: Twitter+Facebook; U: indirme+blokzincir kullanıcı+adres); durağanlık disiplini (ADF+KPSS, I(1), fark alma); VAR+IRF, HAC düzeltmesi, 10000 bootstrap, Bonferroni (%97,5→%95); ikili korelasyonun yetersizliğinin açık gösterimi (S3); Google Trends haftalık+günlük dikiş yönteminin sentetik serilerde doğrulanması (Brownian <%0,2; beyaz/pembe gürültü <%0,05 varyans kaybı); blokzincir kullanıcı sezgiselleri (çok-girdi birleştirme + tek-kullanımlık change adresi; muhafazakâr etiketleme); madencilik maliyetiyle taban-değer inşası; ESM dürüstlüğü (Shapiro-Wilk normallik reddi açık) | Örneklem-dışı holdout; Google Trends revizyon/normalizasyon sorunlarının ele alınması (bu makalede yok); vekil kapsama hatalarının nicelendirilmesi (Topsy örnekleme, sezgisel kullanıcı hatası) | Yöntem şablonu güçlü ve taşınabilir; çıkarım örneklem-içi | Tasarım düzeyinde kabul; uygulamalı test NOT TESTED | Sec 2; ESM S1.1–S1.2, S2–S3, S6.2, S7 |
| 3. Keşifçi fikirler ve analojiler | P→S bağının medya haberciliğiyle aracılıklanması (açık hipotez); arama sıçramalarının olumsuz olaylara fiyattan hızlı tepki vermesi → düşüş öncü göstergesi adayı; sabit/deflasyonist arz → benimseme-fiyat bağı; dış uyaran olmadan balon üreten geri besleme mekanizması; dijital ayak izlerinin sosyo-ekonomik sistem ölçümüne genellenmesi [39,40]; kripto için maliyet-tabanı kavramı | Bu mekanizmaların doğrudan ölçümü; arama sıçramasının işlem sinyaline dönüşmesi; 2010–13 rejiminden modern rejime (ASIC, türev, kurumsal, çok-borsa) otomatik transfer; taban-değerin sabit GPU verimliliği varsayımının sağlamlığı | Hipotez üretici; analoji sınırı açık | OPEN / NOT TESTED | Sec 1, 3–4; Fig 1b; refs [9,13–19,29–32,39,40] |
## Role A — Knowledge & Provenance

**Kimlik/provenance:** PASS. Dört yazar, ETH Zurich, v1 damgası doğrulandı. Blob origin/main'de (1710166 bayt). 28 sayfa = 16 ana + 12 ESM; kaynakça 40 kayıt; ESM S1–S7 tamam.

**İddia → referans haritası** (K=kaynak bulgusu, İ=ikincil iddia, Y=yazar yorumu/hipotezi):

| # | İddia | Konum | Tür |
|---|---|---|---|
| A1 | Dört sinyal: P (Mt. Gox BTC/USD referans; Mt. Gox EUR, BTC-China CNY, BTC-de EUR), W (milyon tweet başına Bitcoin tweet oranı, Topsy; Facebook reshare alternatifi), S (Google Trends "bitcoin" terimi; Wikipedia görüntüleme alternatifi), U (SourceForge istemci indirmeleri; blokzincir kullanıcı rekonstrüksiyonu alternatifi) | Sec 1–2, Fig 1b | K |
| A2 | Tablo 1: 2009-01-09 – 2013-10-31; 6.827.894 BTC tweet / 266.306.726.448 toplam tweet; 6.330.676 Wikipedia görüntüleme; 4.717.713 kullanıcı; 2.461 Facebook reshare; 3.817.506 indirme; Mt. Gox USD 2010-07-17'den, 52.273.038,8 BTC / 1.663.743.940,58 USD; BTC-China 2.062.919,84 BTC / 1.383.924.703,13 CNY; Mt. Gox EUR 2.748.706,19 BTC; BTC-de 958.257,95 BTC | Tablo 1 p4 | K |
| A3 | Piyasa değeri ~277K USD (Tem 2010) → >14B USD (Ara 2013), ~50.000×; Google araması >%10.000 artış | Sec 1, [5,6] | İ |
| A4 | Veri erişimi: blokzincir blockexplorer.com 5 Kas 2013'e kadar; Google Trends 5 Kas 2013 (haftalık + 2-aylık kayan günlük dikiş); Topsy 5 Kas 2013 ("BTC", "#BTC", "bitcoin", "#bitcoin"); bitcoincharts; stats.grok.se | Sec 2, ESM S1.1 | K |
| A5 | Durağanlık: düzeyler I(1); farklar durağan (ADF+KPSS, 0,01'de); MtGox düzey ADF 0,92; ΔP MtGox KPSS 0,0822 (sınırda, basılı) | Sec 2, Tablo S1 | K |
| A6 | VAR(1) normalize Tablo 2: ΔP: P 0,153 (7,2e−8), U 0,137 (5,3e−5), W 0,100 (4,4e−4), S −0,233 (2,3e−11); ΔU: P 0,184 (1,6e−10), S 0,158 (5,8e−6); ΔW: S 0,243 (1,3e−14), W −0,320 (9,4e−34); ΔS: P 0,386 (1,5e−46), S 0,293 (5,0e−20) | Tablo 2 p7 | K |
| A7 | Sosyal döngü P→S→W→P; benimseme döngüsü P→S→U→P; çok-değişkenli analiz W→P bağını ikili korelasyondan güçlü gösterir (S3) | Sec 3, ESM S3 | K |
| A8 | Negatif S→P: en büyük 4 düşüşün 3'ü önceki günün 1./4./8. arama sıçramasıyla öncelenir | Sec 3 p7 | K |
| A9 | Normalize-edilmemiş VAR (S2): 10.000 indirme artışı → +3,80 USD fiyat (katsayı 0,00038) | ESM Tablo S2 | K |
| A10 | Vekil değişimleri (S3) ve market/para-birimi değişimleri (S4) döngüleri korur; HAM ADRESLER U→P 0,040 (p 0,18) anlamsız → kullanıcı kimlikleme önemli | ESM Tablo S3–S4; Sec 4 | K || A11 | IRF: 10000 bootstrap, HAC [28]; arama fiyat şokundan 2–4 gün sonra; W ve U arama şokundan 1–2 gün sonra; fiyat W/U şoklarıyla artar; negatif S→P belirgin; Bonferroni %97,5→%95 (S7); Wikipedia IRF benzer (önceki dönem bulgusundan [17] farklı) | Fig 2, ESM S7 | K |
| A12 | Taban değer = günlük toplam hash / üretilen BTC × 0,5 W per MHash/s (GPU ort. [24]) × 0,15 USD/kWh (ABD/AB ort. [25]); fiyat neredeyse hep üstünde; iki temas: ≈18 Eki 2011 [31] ve 28 Kas 2012 halving [32]; P1/P2/P3 | Sec 2–3, Fig 3a | K (varsayımlı inşa) |
| A13 | Döngüler tüm dönemde ve P3'te var; P1+P2'de YOK (S5) — ya yeni ortaya çıktı ya da P3 veri bolluğu SNR artırdı (iki açık hipotez) | Sec 3–4, Tablo S5 | K+Y |
| A14 | P3 rekonstrüksiyon: Schwarz ile optimal lag 4 (S4 figürü, 1–30 tarandı); kümülatif korelasyonlar ρ: fiyat 0,8422; W 0,6155; S 0,6838; U 0,2261 (hepsi p<1e−10); en büyük 10 artışın 10/10, 10 düşüşün 9/10 işareti doğru (S6; tek ıskalama −30,02 → +3,54) | Sec 3, ESM S6.2 | K (örneklem-İÇİ) |
| A15 | Artıklar "yaklaşık normal" (ana metin: yapısal eksik yok); ESM Fig S5: Shapiro-Wilk normalliği REDDEDER, özellikle aykırılarda iyileştirme mümkün → ana metin/ESM gerilimi (artefakt kaydı) | Sec 3 vs ESM S6.2 | K (gerilim notu) |
| A16 | Google dikiş doğrulaması: Brownian <%0,2, beyaz/pembe gürültü <%0,05 varyans kaybı | ESM S1.1, Fig S1–2 | K |
| A17 | Kullanıcı sezgiselleri: çok-girdi adresleri tek kullanıcı (özel anahtar varsayımı); tek-kullanımlık çıktı = change adresi; birden çok adayda etiketleme YOK (muhafazakâr) | ESM S1.2 | K (yaklaşık) |
| A18 | P→S aracılığı medya haberciliği hipotezi; çöküşler dış uyaranlara atfedilir (Haz 2011 Mt. Gox saldırısı); arama olumsuz olaya fiyattan hızlı tepki verir | Sec 4 | Y |
| A19 | Deflasyonist arz: işlem için BTC arzı talepten bağımsız, zamanla doğrusal büyür → benimseme fiyatı yukarı iter | Sec 4 | Y+K (protokol) |
| A20 | Madencilik ~7e19 FLOPS ≈ top500'ün ~300 katı (Ara 2013) [38]; düzenleme politikası motivasyonu; çevrimiçi topluluk benimsemesine genelleme [39,40] | Sec 4 | İ+Y |

**Artefaktlar/boşluklar:** ana metin yazım hataları "Due do" (p10), "nee dnot" (p4) — basılı, düzeltilmedi; ESM ligatür düşmesi ÇIKARMA artefaktı (kaynak hatası değil); "üç dönem (Fig. 1b)" atfı Fig 1a arka planları/Fig 3a ile daha uyumlu (çapraz-referans belirsizliği, not edildi); Şekil S5 gerilimi A15'te; şekiller dijitleştirilmedi; ham veriler incelenmedi; dergi durumu v1'de yok.
**Durum:** Kabul.
## Role B — Technical Science

**Kavramlar:** sosyo-ekonomik sinyal dörtlüsü (fiyat/söylenti/arama/benimseme); pozitif geri besleme ile balon; Granger-öngörü (nedensellik DEĞİL); arama sıçraması öncülü; maliyet-tabanı taban değer; dönem ayrıştırma; çok-vekilli sağlamlık.

**Ölçülebilir konstrüktlar:** ΔP, ΔS, ΔW, ΔU (durağan farklar); VAR katsayı matrisi + p-değerleri; IRF + HAC/bootstrap GA; arama-sıçrama yüzdelikleri (eşik = önceden bildirilmiş quantile); düşüş-öncülük oranı (permutasyon null'una karşı); madencilik maliyeti tabanı (hash/BTC × W/MHash × USD/kWh); dönem temas olayları.

**Yanlışlanabilir aday sorular (tümü OPEN / NOT TESTED):**
- **GAB-H1 (modern kripto geri besleme):** Modern kripto enstrümanlarında fiyat↔arama↔söylenti↔benimseme pozitif döngüleri durağan farklar üzerinde VAR ile saptanır ve vekil/market değişimlerinde dayanıklıdır. Yanlışlama: döngü katsayıları anlamsız veya vekiller/pencereler arası kararsız.
- **GAB-H2 (arama sıçraması düşüş öncülü):** Aşırı pozitif arama/değişim sıçramaları büyük negatif getirileri permutasyon null'undan fazla önceler. Yanlışlama: öncülük oranı null'dan farksız. Eşikler quantile olarak ÖNCEDEN bildirilir, optimize edilmez.
- **GAB-H3 (maliyet tabanı):** Fiyat, marjinal üretim maliyeti tabanının altında uzun süre kalmaz; temas olayları rejim sınırıdır. Yanlışlama: taban altında uzun kalış + hash tepkisi yok. Modern ASIC/ücret-dönemi için taban YENİDEN türetilmelidir (sabit GPU varsayımı taşınamaz).

**Kontroller/alternatifler:** Google Trends revizyon/normalizasyon (proje-içi 065 kataloğuna çapraz-not); bot/koordine sosyal aktivite; borsa-özgül artefaktlar (Mt. Gox referansı); Topsy örneklem kapsaması; kullanıcı sezgisel hatası; survivorship; rejim ayrımları; çoklu-test (Bonferroni); örneklem-içi/DIŞI ayrımı (bu makalede holdout YOK — bizde zorunlu); HAC hatalar; medya aracılığı alternatifleri. Eşik optimizasyonu YOK.
**Veri ihtiyacı:** borsa fiyat/işlem (hak-kapılı, HOLD), sosyal akış (platform şartları), arama trendleri (revizyon notlu), zincir-içi (sezgisel notlu), madencilik maliyet girdileri. Bu görevde hiçbir veri indirilmedi.
**Test edilemeyen:** medya aracılığının doğrudan ölçümü; bireysel satın alma niyeti; 2013 vekil kapsama hatalarının bugün tekrarı. **Durum:** Kabul; hipotezler OPEN.
## Role C — Mekanik Red-Team Kontrolü (aynı oturum — bağımsız DEĞİL)

| Madde | Sonuç | İncelenen kanıt / sınır |
|---|---|---|
| Kimlik, sürüm, hash | PASS | v1 damgası; blob d3e721ee…, 1710166 bayt, 28 sayfa (16+12) |
| Kapsam tamlığı | PASS | 1–4 + refs 1–40 + ESM S1–S7, Tablo S1–S7 sayıldı |
| Sayı izlenebilirliği | PASS (sınırlı) | Tablo 1–2 ve S1–S7 basılı değerlerden; şekiller dijitleştirilmedi |
| Granger ≠ nedensellik | PASS | VAR anlamlılığı öngörü-öncülük olarak etiketli; medya aracılığı Y olarak işaretli |
| Örneklem-içi aşırı-iddia riski | PASS (kayıt) | Tartışmadaki "gelecek düzeyleri doğru kestirir" ifadesi holdout'suz örneklem-içi uyuma dayanır — sınır olarak kaydedildi, yükseltilmedi |
| Ana metin/ESM gerilimi | PASS (kayıt) | "Yapısal eksik yok" vs Shapiro-Wilk reddi (A15); ρ=0,2261'e "accurate" denmesi cömert (ρ²≈%5) — not edildi |
| Artefakt kaydı | PASS | "Due do", "nee dnot", ligatür düşmesi (çıkarma), Fig 1b dönem atfı — düzeltilmedi |
| Taban-değer varsayımı | PASS (sınırlı) | Tek sabit GPU verimliliği + sabit elektrik fiyatı; donanım bileşimi değişimine karşı kırılganlık reviewer notu (makalede tartışılmıyor) |
| Modern kriptoya transfer | NOT TESTED | Veri yok, hak yok, HOLD; 2010–13 rejimi sınırı taşındı |
| Bağımsızlık | FAIL (tasarım gereği) | Aynı oturum mekanik kontrolü; bağımsız doğrulama İDDİA EDİLMEZ |

**Kapsam:** yalnız bu PDF ve repo metadata. **Reviewer sınırı:** tek model/oturum.

## Orchestrator Uzlaştırması

- **Kabul edilen (kaynak sınırı içinde, Bitcoin 2010–2013):** iki pozitif döngü + negatif arama→fiyat ilişkisi (örneklem-içi, Granger düzeyinde); vekil/market sağlamlığı; P3 yoğunlaşması; arama sıçraması–düşüş öncülüğü deseni (4 düşüşün 3'ü — küçük örneklem); maliyet-tabanı inşası ve dönem ayrımı; dikiş yöntemi doğrulaması.
- **Yalnız hipotez:** GAB-H1/H2/H3; medya aracılığı; deflasyonist arz kanalı; arama sıçraması öncü göstergesi; modern kriptoya her transfer.
- **Reddedilen/yükseltilmeyen:** "VAR geleceği öngörüyor" (holdout yok); döngülere nedensel okuma; katsayıların (0,386; 0,243; 0,100; −0,233) modern piyasaya mekanik taşınması; arama sıçramasını doğrulanmış işlem sinyali saymak; 3/4 öncülüğün genelleştirilmesi; taban-değerin sabit-varsayımla bugüne taşınması.
- **Çözülmemiş:** P1+P2'de döngü yokluğu (yeni ortaya çıkma mı, SNR mı — yazarların iki hipotezi); medya aracılığı; normallik gerilimi (ana metin vs ESM); ρ=0,2261'in pratik yeterliliği.
- **Sonraki adım:** AGENT_KNOWLEDGE_PACKET_077; ardından kaynak 5: 1612.00981 v1 (review 070, Perzina–Swart; başlık farkı provenance notu spec'te). 064/065 retrofit kuyrukta.
- **Kabul durumu:** ROLE_PROMPTS yedi zorunlu içerik karşılandı; review kabul.

## Kanıt ve Eylem Sınırı

Açık beyan: OHLCV analizi YAPILMADI; sinyal/eşik optimizasyonu YAPILMADI; işlem YAPILMADI; OKX CryptoScalp Pro'da değişiklik YAPILMADI; MomentumRadarCollector ve QuANN_Forecast'a dokunulmadı. Tarihsel veri indirme HOLD'u (WF-MR-002) ihlal edilmedi — hiçbir piyasa verisi indirilmedi. Hiçbir hipotez yükseltilmedi; hiçbir kohort, eşik, ufuk veya işlem kuralı doğrulanmadı. Kanıt tavanı: kaynak-içi örneklem-içi VAR bulgusu (E2/E3-eşdeğeri, yeniden üretilmedi); modern kripto uygulaması OPEN / NOT TESTED.