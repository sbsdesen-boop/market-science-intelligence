# Momentum Radar — Kitap ve Araştırma Arşivi Envanteri
**Canlı denetim:** 2026-12-09  
**Kaynak:** GitHub Contents API, `research/book_archives/`  
**Amaç:** Kaynak kapsamını sabitlemek; dosya varlığı, bibliyografik kimlik, okunma ve iddia incelemesini birbirinden ayırmak.

## 1. Canlı dizin sayımı

| Tür | Dosya girdisi |
|---|---:|
| PDF | 322 |
| HTML | 95 |
| RAR | 2 |
| Markdown | 10 |
| CSV | 1 |
| **Toplam** | **430** |

Bu canlı sayım, arşivdeki kaynak dosyalarıyla birlikte araştırma denetim/indeks belgelerini de içerir. 430 dosya girdisi, 430 bağımsız kitap/makale demek değildir.

## 2. SHA-tekilleştirme

- Dosya girdisi: **430**
- Benzersiz Git blob SHA: **384**
- Birden fazla dosya adıyla temsil edilen SHA grubu: **42**
- Yinelenen ek dosya adı girdisi: **46**

Aynı Git blob SHA, içerik baytlarının Git nesnesi düzeyinde aynı olduğunu gösterir. Farklı SHA'lı iki PDF aynı makalenin farklı sürümü olabilir; bunun için DOI, başlık, yazar, sürüm ve sayfa karşılaştırması gerekir. Dolayısıyla 383 benzersiz blob sayısı da 383 bağımsız eser anlamına gelmez.

## 3. Dosya bazlı okuma envanteri

Her dizin girdisi için yol, dosya adı, uzantı, Git SHA, byte boyutu, SHA kopya grubu, ilk kaynak türü, geçici konu açıklaması ve inceleme durumları kaydedildi.

**Dosya bazlı kayıt:** [SOURCE_READING_INVENTORY_2026-12-09.csv](./SOURCE_READING_INVENTORY_2026-12-09.csv)

CSV'deki `provisional` sınıflandırma yalnızca dosya adı/uzantı örüntüsüne dayanır. Özellikle arXiv biçimine benzeyen numaralı PDF adları başlık ve konu doğrulaması yapılmadan konu sınıfı sayılmaz. İç araştırma raporları kaynak eserlerden ayrı tutulur.

## 4. İlk tematik yönlendirme — henüz kaynak içeriği sınıflandırması değildir

Arşivdeki dosyalar şu araştırma eksenlerine yönlendirilecek; bir dosya bu eksene ancak başlık/özet/tam metin incelendikten sonra atanacaktır:

1. Olasılık, istatistik, tahmin ve belirsizlik.
2. Piyasa mikro yapısı, emir defteri, likidite, spread ve işlem akışı.
3. Momentum, trend, teknik analiz ve zaman serileri.
4. Hacim-fiyat ilişkisi, fiyat etkisi ve piyasa etkinliği.
5. Volatilite, jump, rejim değişimi ve kuyruk riski.
6. Davranışsal finans, sürü davranışı, dikkat ve sosyal yayılım.
7. Ağ teorisi, varlıklar arası etkileşim, liderlik ve rotasyon.
8. Makine öğrenmesi, istatistiksel öğrenme, ABM ve stratejik etkileşim.
9. Risk, kaldıraç, türev piyasalar, fonlama ve likidasyon.
10. Tarihsel/piyasa pratiği, biyografi, kişisel gelişim veya metafizik iddialar — bunlar ampirik piyasa bilimiyle aynı kanıt statüsüne alınmaz.

## 5. Okuma ve kanıt durumları

Her kaynakta şu durumlar ayrı tutulur:
- `metadata_checked`: başlık/yazar/yıl/yayın/kimlik doğrulandı.
- `text_access_checked`: metin çıkarılabilir mi, OCR/görsel mi, bozuk mu?
- `full_text_reviewed`: tam metnin tamamı gerçekten incelendi.
- `claims_coded`: iddialar sayfa/bölüm referansıyla kaydedildi.
- `external_evidence_checked`: iddialar bağımsız literatür ve karşı kanıtla karşılaştırıldı.

Dosyanın indirilmesi, açılması veya başlığının görülmesi tam metin okuması değildir. Özet/abstract incelemesi de tam metin incelemesi olarak işaretlenmez. İç raporlar orijinal kaynak okuması yerine geçmez.

## 6. Kanıt sınıfları

- **E1:** Bağımsız örneklemlerde tekrarlanmış, uygun karşılaştırma ve sağlamlık testleri bulunan ampirik bulgu.
- **E2:** Sınırlı örneklem, tek/az sayıda piyasa veya rejim; genellenebilirlik belirsiz.
- **T:** Teorik/mekanizma; ampirik doğrulama değildir.
- **H:** Test edilmesi gereken hipotez.
- **N:** Desteklenmiyor, çelişkili veya karşı kanıtı baskın.
- **U:** Henüz incelenmedi veya iddiayı değerlendirecek veri yok.

## 7. Tam metin inceleme kayıtları

- **001 — Otto H. Kahn (1917), The New York Stock Exchange and Public Opinion:** `FULLTEXT_REVIEW_001_KAHN_1917.md`. Tarihsel birincil söylem kaynağı; bağımsız ampirik çalışma değil.
- **002 — G. C. Selden (1912), Psychology of the Stock Market:** `FULLTEXT_REVIEW_002_SELDEN_1912.md`. Sekiz bölümün tamamı incelendi; ilk iddia kodlaması ve seçilmiş modern literatür karşılaştırması yapıldı. Sistematik literatür taraması değildir.

- **003 — F. Straker (1904; 3rd ed. 1920), The Money Market:** `FULLTEXT_REVIEW_003_STRAKER_1904.md`. All 14 chapters and the Gold Reserve appendix inspected; first-pass claim register, internal tension review, crypto-transfer boundaries, and selected modern literature cross-check completed. Not a systematic literature review.
- **004 — Thomas Gibson (1907), The Cycles of Speculation:** `FULLTEXT_REVIEW_004_GIBSON_1907.md`. Full HTML text inspected; first-pass claim register GIB-01–GIB-18 and hypotheses GIB-H1–H7 recorded. Historical primary source, not modern empirical validation.


- **005 — Hartley Withers (1916), *International Finance*:** `FULLTEXT_REVIEW_005_WITHERS_1916.md`. Eight-chapter first-pass critical full-text survey; claim register WIT-01–WIT-14 and crypto-transfer boundaries recorded. Explicitly not a line-by-line scholarly review or modern empirical validation.
- **006 — Hubert D. Henderson (1922), *Supply and Demand*:** `FULLTEXT_REVIEW_006_HENDERSON_1922.md`. Full HTML text inspected across the introduction and ten chapters; claim register HEN-01–HEN-14 and hypotheses HEN-H1–HEN-H5 recorded. Historical economic theory, not crypto empirical validation.

- **007 — Rob J. Hyndman & George Athanasopoulos (2021), *Forecasting: Principles and Practice*, 3rd ed.:** `FULLTEXT_REVIEW_007_HYNDMAN_ATHANASOPOULOS_2021.md`. Chapter 5 targeted review; not a full-book review.
- **008 — Rob J. Hyndman & George Athanasopoulos (2021), *Forecasting: Principles and Practice*, 3rd ed.:** `FULLTEXT_REVIEW_008_HYNDMAN_ATHANASOPOULOS_2021_CH2-4_CH13.md`. Targeted review of Chapters 2–4 and 13; not a full-book review.
- **009 — Rob J. Hyndman & George Athanasopoulos (2021), *Forecasting: Principles and Practice*, 3rd ed.:** `FULLTEXT_REVIEW_009_HYNDMAN_ATHANASOPOULOS_2021_CH4_DEEPER.md`. Deeper targeted review of Chapter 4 sections 4.1–4.4; not a full-book review.

## 8. Sonraki işlem sırası

1. RAR içeriğini ayrı bir dosya listesi ve SHA zinciriyle açığa çıkarmak.
2. 95 HTML kaynağının başlık/yazar/ana metin ve görsel oranını tek tek kontrol etmek.
3. 322 PDF için DOI/arXiv/başlık metadata eşleştirmesi yapmak; aynı eserin farklı sürüm/kopyalarını ayırmak.
4. Öncelikli temalarda tam metin okuması ve iddia çıkarımı yapmak.
5. Örtüşen ve çelişen iddiaları aynı operasyonel tanım ve hedef değişken üzerinden karşılaştırmak.
6. Doktrin maddelerini yalnızca kaynak, karşı kanıt, sınır ve yanlışlama testi ile kabul etmek.

**Mevcut sonuç:** Canlı dosya envanteri 430 girdidir; 384 benzersiz Git blob SHA'sı vardır. Altı tarihsel kaynak ve FPP3 için üç hedefli bölüm incelemesi (007–009) kayıtlıdır; bunların kapsam ve derinlikleri ilgili inceleme dosyalarında ayrı ayrı etiketlenmiştir. Arşivin tamamı okunmuş değildir; tematik yönlendirme kesin sınıflandırma değildir. Doktrin tamamlanmış ilan edilmemiştir.


## 9. Sonradan eklenen FPP3 incelemeleri — 2026-12-10 katalog senkronizasyonu

- **011 — Rob J. Hyndman & George Athanasopoulos (2021), FPP3 Chapter 6, Judgmental Forecasts:** `FULLTEXT_REVIEW_011_HYNDMAN_ATHANASOPOULOS_2021_CH6_JUDGMENTAL_FORECASTS.md`. §§6.1–6.8 hedefli inceleme; yargısal tahmin sınırlamaları, Delphi, analoji, senaryo ve judgmental adjustment. Tam kitap incelemesi değildir.
- **012 — Aynı eser, FPP3 Chapter 7, Time Series Regression Models:** `FULLTEXT_REVIEW_012_HYNDMAN_ATHANASOPOULOS_2021_CH7_TIME_SERIES_REGRESSION.md`. §§7.1–7.11 hedefli inceleme; regresyon, residual/spurious regression, predictor selection, ex-ante/ex-post, lagged predictors, causation/forecasting ayrımı ve multicollinearity. Tam kitap incelemesi değildir.

**Katalog notu:** 011 ve 012, önceki 2026-12-09 canlı dosya sayımından sonra eklendi. 430 dosyalık sayım tarihsel snapshot olarak kalır; güncel canlı sayım olarak kullanılmamalıdır.


## 10. Sonradan eklenen FPP3 incelemeleri ve sentez — 2026-12-10

- **013 — Rob J. Hyndman & George Athanasopoulos (2021), FPP3 Chapter 8, Exponential Smoothing:** FULLTEXT_REVIEW_013_HYNDMAN_ATHANASOPOULOS_2021_CH8_EXPONENTIAL_SMOOTHING.md. §§8.1–8.9 hedefli inceleme; SES, Holt, damped trend, Holt-Winters, ETS state-space, estimation/model selection ve prediction intervals. Tam kitap incelemesi değildir.
- **Cross-chapter synthesis:** research/synthesis/FPP3_CH5-7_INTEGRATED_FORECAST_EVALUATION_FRAMEWORK_v0.1.md. Reviews 007, 011, 012'yi ortak değerlendirme çerçevesinde birleştirir; ampirik test değildir.
- **Agent context:** research/agents/AGENT_KNOWLEDGE_PACKET_004_FPP3_CH5-8_FORECASTING_METHOD_v0.1.md. Staged context only; autonomous execution evidence değildir.

**Katalog notu:** Bu eklemeler 2026-12-09 tarihli canlı sayım snapshot'ından sonradır. 430 girdilik tarihsel sayı güncel canlı dosya sayımı olarak kullanılmamalıdır.


## 11. Archive-closed corpus reconciliation — live tree audit 2026-12-10

The user has frozen the source universe: the existing archive is sufficient and no further additions are expected. See `research/book_archives/ARCHIVE_CLOSED_CORPUS_RECONCILIATION_2026-12-10.md` for the full path/hash/status audit.

Current live reconciliation: 446 paths under `research/book_archives/` comprise 429 source-inventory rows, 16 derived full-text review documents and the inventory CSV itself. The 429 source rows contain 322 PDF, 95 HTML, 2 RAR and 10 Markdown objects. They collapse to 383 unique Git blob SHAs across 42 duplicate groups (46 extra path aliases). All 429 inventory paths exist in the live tree; the 17 extra live paths are exactly the 16 review files and the CSV inventory itself. The 383 unique blobs are not a count of books: source types and scope remain provisional.

Reading inventory status snapshot: metadata not_checked 411 / metadata_checked 18; full_text not_read 411 / full_text_reviewed 10 / partial_reviewed 2 / not_applicable 6; claim_coding not_coded 411 / first_pass_coded 16 / not_applicable 2. These are current labels from the reading inventory at audit time, not a claim that the source universe has been fully classified or reviewed. The two RAR containers and all unique objects still require explicit triage. No further archive additions are to be requested. Direct project relevance determines reading priority, not silent exclusion from the denominator.
