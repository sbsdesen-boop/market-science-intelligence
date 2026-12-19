# Agent Knowledge Packet 075 — Gould et al.: FX Order Flow Long Memory (Hotspot FX, 2010)

**Source:** Martin D. Gould, Mason A. Porter, Sam D. Howison, *The Long Memory of Order Flow in the Foreign Exchange Spot Market*, arXiv:1504.04354v2 [q-fin.TR] (22 Ekim 2015).
**Archive:** `research/book_archives/1504.04354.pdf`
**Git blob SHA-1:** `b3d87b3dfbc67d2b420a08acb4c20fbbfbae08b3`
**Review:** `FULLTEXT_REVIEW_067_GOULD_ORDER_FLOW_LONG_MEMORY_FX.md`

## Provenance
Ekonofizik / mikroyapı; v2 preprint, dergi referansı v2'de yok. Arşiv PDF'i açıldı, v2 damgası doğrulandı; 38/38 sayfa; Bölüm 1–7 + Ek A/B/C + kaynakça 1–72 + Tablo 1–4 okundu. Şekiller görsel incelenmedi; değerler basılı metinden. Gövde tarihi "October 23, 2015" damgadan 1 gün farklı (artefakt, kaydedildi). Dayanak veri Hotspot FX'ten yazarlara özel izinli; tarafımızdan veri indirilmedi. Role C aynı oturumda mekanik kontroldür, bağımsız değildir.

## Concepts and Candidate Mappings
- **Uzun bellek, gün içinde bile:** EUR/USD, GBP/USD, EUR/GBP emir-işaret serilerinde H≈0,7; 30 günün her gününde, tek-gün verisiyle (birleştirme YOK) Lo testi kısa belleği %5'te reddeder. Günlük 4,5M+ limit geliş sayesinde istatistiksel kararlılık birleştirme gerektirmez.
- **Birleştirme-artefaktı hipotezinin reddi:** Axioglou–Skouras "uzun bellek günlük sınır artefaktıdır" tezine karşı: gün-aşırı seriler (ikinci yarı + ilk yarı, 29 çift) aynı H'yi verir; Berkes testi 0/1/2 kırılma null'unu %1'de tüm serilerde reddeder. SINIR: yalnız 0–2 kırılma test edildi; çok-kırılma dışlanmaz; uzun bellek + kırılma birarada olabilir.
- **Çok-estimatörlü üçgenleme + itiraf:** DFA (m_min=100) H 0,70–0,72; LPR (c=√N) 0,74–0,79 ama c=0,1×(N/2) ile H≈0,5'e düşer — LPR nokta kestirimi tek başına kanıt DEĞİL. Parametre duyarlılığı açıkça raporlanır; bu, MSI estimator-disiplini için yöntem şablonudur.
- **Kısa-lag negatif ACF:** ~25 olaya kadar zayıf negatif otokorelasyon (<~0,1), her günde; konjektür: çok katılımcının emirleri araya girer (Tóth broker-içi pozitif / broker-arası negatif bulgusu, ikincil). Aktivite düzeyine bağlı imza adayı.
- **Mekanizma argümanı (ölçüm değil):** QCLOB ikili-kredi görünürlüğü herding'i zayıflatmalı; H yine de diğer platformlarla benzer → order-splitting baskın aday. Bu veride broker kimliği YOK; atıf doğrudan ölçülmedi.
- **Etkinlik paradoksu:** akış öngörülebilir, getiri değil; iki rakip açıklama (kritik denge vs likidite ofseti), uzlaşı yok. Akış belleği ≠ işlem sinyali.

## GOU-H1 & GOU-H2 & GOU-H3 — OPEN / NOT TESTED
(Bkz. Review 067, Role B.) H1: kripto işaret serilerinde tek-seans uzun bellek, DFA+Lo+Berkes üçgenlemesiyle. H2: kısa-lag negatif ACF çukuru aktiviteyle ölçeklenir. H3: akış belleği + ≈0 getiri otokorelasyonu birarada (likidite ofseti adayı). Test için emir-ID'li tam geliş/gidiş L3 akışı (iptal/işlem ayrımı), ms saat, venue izni gerekir. Hak-kapılı; tarihsel indirme HOLD (WF-MR-002). Hiçbiri bizim verimizde test edilmedi.

## Evidence and Action Boundary
Piyasa verisi analizi YAPILMADI. OHLCV analizi, sinyal/eşik optimizasyonu, işlem, OKX değişikliği YOK. Hiçbir kohort, eşik, ufuk veya işlem kuralı DOGRULANMADI. H≈0,7, m_min=100, c=√N ve [0,809; 1,862] kritik bölge gibi sabitler kriptoya yeniden-kestirimsiz taşınamaz. "Uzun bellek var" bulgusu yön tahmini veya edge İMA ETMEZ (etkinlik paradoksu açık). Bot entegrasyonu yok; korunan yollara dokunulmadı.
## Scientific Audit Addendum — 2026-12-19

### Agent-safe interpretation
- Kanıt tabanı: Hotspot FX, 3 likit parite, Mayıs–Haziran 2010, 30 gün, 08:00–17:00 GMT (hacmin >%70'i). FX 7/24'tür; pencere yapaydır ama kapanış-baskısı yoktur. Kripto da 7/24'tür — benzerlik hipotez üretir, otomatik transfer değil; funding/bakım pencereleri yeni aday sınırlardır.
- Çalışılan nesne ±1 emir-işaret serisidir (geliş ve gidiş ayrı); fiyat, getiri veya emir boyutu DEĞİL. Boyut yerine işaret seçimi moment garantisi içindir (Eq. 9).
- H kestirimi yöntem-bağımlıdır: DFA ve LPR farklı değerler verir; LPR c-seçimine ağır bağımlıdır. Tek estimatorle "H şudur" demek kaynak disiplinine aykırıdır.
- Kırılma testleri 0/1/2 kırılmayla sınırlıdır; yazarlar çok-kırılmalı alternatifin dışlanmadığını, ancak aşırı-uydurma ve öngörü-elverişsizliği nedeniyle uzun-bellek modelini tercih ettiklerini açıkça yazar. Bu bir model-seçim argümanıdır, mutlak dışlama değildir.
- Kaynak artefaktları: gövde/damga tarih farkı; Eq. (10) paydasında tanımsız görünen r (olası dizgi hatası, düzeltilmedi); [29] QCLOB companion'ı arXiv:1310.8387 olarak anar — spec 080 kaynağı (1502.00680) okunduğunda kimlik eşleşmesi doğrulanacak.

### Evidence labels
- **Verified (kaynak içi):** Tablo 1–4 sayıları; Lo ve Berkes retleri (örneklem içi); kısa-lag negatif ACF; ≈%50 satış dengesi; gün-içi/gün-aşırı benzerlik.
- **Source claim:** BIS 2010 hacim sayıları [4,39]; LSE H≈0,7 [41], Euronext H 0,65–0,9 [13], LSE DFA H 0,75–0,88 [55]; Gerig/Tóth broker-ID bulguları [25,67,69]; Axioglou–Skouras LSE sonucu [2].
- **Hypothesis:** GOU-H1/H2/H3; order-splitting atfı; herding-zayıflığı; aktivite-imzası; her kripto transferi.
- **Not established:** getiri öngörülebilirliği, işlem edge'i, nedensel mekanizma, 3+ kırılmanın yokluğu, venue/dönem genelliği, kripto QCLOB-benzeri görünürlük etkisi.

### Test contract (prospective only)
Seans/pencere tanımı, olay-zamanı vs saat-zamanı, işaret serisi inşası (geliş/gidiş ayrı), m_min, c, q seçimleri ve duyarlılık taramaları ÖNCEDEN bildirilir; her özellik yalnız kesim öncesi olaylardan hesaplanır; kronolojik walk-forward + dokunulmamış holdout; DFA+Lo+Berkes üçgenlemesi ve surrogate/null seriler zorunlu; aktivite, rejim ve venue ayrımları raporlanır. Getiri iddiası ayrı tasarım gerektirir (maliyet, gecikme, baseline). Bu packet tarihsel kripto verisi, backtest veya bot entegrasyonu YETKİLENDİRMEZ; canlı ileri toplama ayrı sahip yetkisine tabidir (WF-MR-002 HOLD'u sürer).