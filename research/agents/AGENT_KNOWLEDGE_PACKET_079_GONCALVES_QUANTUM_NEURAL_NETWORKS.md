# Agent Knowledge Packet 079 — Gonçalves: Financial Market Modeling with Quantum Neural Networks

**Source:** Carlos Pedro Gonçalves (ISCSP, University of Lisbon), *Financial Market Modeling with Quantum Neural Networks*, arXiv:1508.06586v1 [q-fin.CP], 26 Aug 2015 (PDF içi tarih 27 Ağustos 2015; tek sürüm).
**Archive:** `research/book_archives/1508.06586 önwmli .pdf`
**Git blob SHA-1:** `e2f6edc45655133ee45f2dc356a6f38a87d4de4f`
**Review:** `FULLTEXT_REVIEW_071_GONCALVES_QUANTUM_NEURAL_NETWORKS.md`

## Provenance
Quantum Econophysics / computational finance (q-fin.CP; çapraz cs.NE, physics.soc-ph, q-fin.GN) — FİNANS makalesi, saf quant-ph değil. Tam metin okundu (40/40 sayfa; Bölüm 1–3 + kaynakça ~60 kayıt + Tablo 1–7 + Fig 1–3 caption). Gerçek piyasa verisi YOK: tüm sonuçlar sentetik QuANN/QuNA simülasyonu (Python 3.4 belirtilmiş, kod paylaşılmamış). Dosya adı artefaktı: "önwmli" notu + uzantı öncesi boşluk; kanonik kimlik arXiv:1508.06586. Kapsam sınırları review'den: figürler dijitleştirilmedi; tek-koşu istatistikleri; kuantum-biliş ampirik atıfları (Busemeyer, Khrennikov, Zuo vb.) bu oturumda doğrulanmadı — dış çapraz kontrol. Önceki artefakt: research/source_reviews/...GONCALVES_2015_REVIEW_v0.1.md mevcut; bu inceleme ondan bağımsız sıfırdan okuma. Hak: arXiv nonexclusive-distrib 1.0 (abs); PDF içi lisans metni yok.

## Concepts and Candidate Mappings
- **Kuantum-benzeri olasılık:** lineer üniter durum geçişi + kare-modül kuralı → olasılıklar için NONLINEER deterministik güncelleme; girişim terimleri (√(AB)·sin2φ) olasılık düzeyinde açık (Eq 33–38, 83–89). Literal fiziksel kuantum mekanizma iddiası YOK; yapı matematiksel.
- **Fiyat oluşumu (ikincil):** Farmer/Ilinski S(t)=S(t−Δt)e^(M/λ); M=(∏Vk)·σ; Vk∈{v0, 2−v0}, σ=±1 polarizasyon (Eq 1–8).
- **QuNA market modeli:** N+1 site × 3 nöron (koşullar/beklenti/durum); follow-the-news vs contrarian uyarlamalı kurallar n2 ateşlemesiyle seçilir; n1–n3 dolanık; siteler TENSÖR çarpımı (siteler-arası dolanıklık yok).
- **Sentetik bulgular:** geniş parametre aralığında aşırı kurtosis + volatilite kümelenmesi + sıçramalar; v0 arttıkça kurtosis düşer (Tablo 3); bileşen SAYISI baskın sürücü (Tablo 7: N+1=10→50, kurtosis −1.34→10.1/16.0); gürültülü kapılar zayıf etki (Tablo 6); Gaussian yakınlığı (v0≈0.87) KIRILGAN, örneklem-yoluna bağımlı (yazar beyanı); kuyruk-riski deseni görece robust.
- **Aday market eşlemeleri:** attention/emir-akışı serilerinde girişim-terimli iki-durumlu model (klasik Markov null'una karşı); kural-değişim yoğunluğu ↔ rejim anahtarlama; sürücü genişliği ↔ bileşen sayısı (zayıf vekil).
- **Tehlike:** sentetik kurtosis'i gerçek kuyruk riski sanmak; v0≈0.87'yi gerçek enstrümana kalibre etmek; Everett/Bohm yorum tartışmasını kanıt saymak; "QuANN klasikten üstün" demek (baz çizgi karşılaştırması YOK).

## GON-H1 & GON-H2 & GON-H3 — OPEN / NOT TESTED
(See Review 071.) H1: girişim-terimli model, kripto attention/akış serilerinde klasik Markov baz çizgisini örneklem-DIŞI iyileştirir (sıfır-girişim null'u açık). H2: follow-the-news/contrarian seçimi stylized facts üretimine katkı sağlar — daha basit baz çizgilerle (MSM, GARCH ailesi) kontrollü simülasyon karşılaştırması. H3: bileşen/sürücü sayısı ↔ kurtosis ilişkisi. H1/H3 olay-düzeyi veri gerektirir (hak-kapılı, tarihsel HOLD WF-MR-002); H2 sentetik simülasyonla sınırlı, gerçek-piyasa iddiası üretmez.

## Evidence and Action Boundary
No market data analysis. No hypothesis promoted. OHLCV analizi, eşik optimizasyonu, işlem, OKX değişikliği YOK. Kanıt tavanı: sentetik model simülasyonu, tek-koşu istatistikleri, ampirik kalibrasyon yok. İsim benzerliği notu: makaledeki "QuANN" kısaltması repodaki QuANN_Forecast motoruyla ilişkili DEĞİLDİR; motor kodu/loglarına dokunulmadı.

## Scientific Audit Addendum — 2026-12-20

### Agent-safe interpretation
- Tüm nicel değerler (kurtosis 585–1923, v0≈0.87 Gaussian noktası, Tablo 3–7 ızgarası) SENTETİK simülasyon çıktısıdır; hiçbir gerçek piyasadan ölçüm değildir ve gerçek kripto kuyruk riskine kalibre edilemez.
- Girişim terimleri olasılık matematiğidir; piyasaların fiziksel kuantum süreci olduğu iddia edilmez. Yazarın Everett/Bohm yorum çerçevesi metafizik tercihtir, kanıt değildir; karar ağırlığı ↔ olasılık eşleşmesi mixed-strategy benzetmesidir.
- Kuantum-biliş ampirik bulguları (insan kararlarında girişim imzaları) makalede İKİNCİL atıftır; bu oturumda doğrulanmadı ve finansal karar verilerine genellenebilirliği çözülmemiştir.
- Yazarın kendi dürüstlük kayıtları taşınır: Gaussian yaklaşımı robust değildir, aynı parametrelerle farklı koşular sapabilir; QuAI/QuANN "henüz erken aşamada"; JB testleri tek koşudur, çoklu-test düzeltmesi yoktur.
- Kaynak artefaktları review'de kayıtlı (yazım hataları, (24) bağıntı sembolü belirsizliği, Δt→"4t" çıkarma kaybı); düzeltilmedi, olgu olarak taşınmadı.

### Evidence labels
- **Verified (kaynak-içi):** QuANN/QuNA formalizmi ve türetimler (Eq 9–38, 39–82, 83–95); Tablo 1–2 dönüşüm tabloları; rapor edilen simülasyon değerleri (tek koşu, figürler dijitleştirilmedi).
- **Source claim (dış, yeniden doğrulanmadı):** Farmer/Ilinski fiyat-etki formülü; kuantum-biliş deney bulguları; Vaga/MMAR/Ising literatürü.
- **Hypothesis:** GON-H1/H2/H3; kuantum-biliş→finans transferi; kural-seçiminin gerçek kripto davranışını açıklaması; QuAI birleştirici çerçeve vaadi.
- **Not established:** gerçek piyasada kalibrasyon; örneklem-dışı üstünlük; literalfiziksel kuantum mekanizması; gerçek sürücü sayısının gözlenebilirliği; koşu-belirsizliği nicelendirmesi.

### Test contract (prospective only)
H1/H3 için olay-düzeyi defter veya attention/sosyal akış verisi gerekir (platform şartları, hak-kapılı); borsa, enstrüman, saat, durum tanımı, girişim terimi parametrizasyonu, lookback, hedef ufuk ve metrikler ÖNCEDEN bildirilir; uyum yalnız eğitim verisinde; özellikler yalnız zaten gözlenmiş olaylardan; kronolojik walk-forward + dokunulmamış holdout; baz çizgiler: sıfır-girişim klasik Markov, basit rejim modelleri; çoklu-test düzeltmesi, rejim/borsa ayrımları, belirsizlik raporlanır. H2 sentetik karşılaştırmadır: aynı stylized-fact hedefleri, eşit parametre bütçesi, çok-koşu belirsizlik, MSM/GARCH baz çizgileri; gerçek veri iddiası üretmez. v0, φ, λ veya bileşen sayısı sabitleri gerçek piyasaya mekanik TAŞINMAZ. Bu packet hiçbir tarihsel kripto indirmesi, backtest veya bot entegrasyonuna izin vermez.
