# Agent Knowledge Packet 076 — Guasoni & Mayerhofer: The Limits of Leverage (Theory)

**Source:** Paolo Guasoni, Eberhard Mayerhofer, *The Limits of Leverage*, arXiv:1506.02802v2 [q-fin.PM] (18 Şubat 2016).
**Archive:** `research/book_archives/1506.02802.pdf`
**Git blob SHA-1:** `56b48bec8317c73ff581c4ec2f3dcf6231aa39a4`
**Review:** `FULLTEXT_REVIEW_068_GUASONI_MAYERHOFER_LIMITS_OF_LEVERAGE.md`

## Provenance
TEORİK matematiksel finans; v2 preprint, dergi referansı v2'de yok ([53] SSRN öz-atfı). Arşiv PDF'i açıldı, v2 damgası doğrulandı; 42/42 sayfa; Bölüm 1–6 + Ek A–E + kaynakça 1–113 okundu. Ampirik piyasa verisi YOK; Tablo 1 (3.1)'in sayısal çözümüdür. Şekiller görsel incelenmedi. Gövde tarihi damgadan 1 gün farklı (artefakt). Role C aynı oturumda mekanik kontroldür, bağımsız değildir. Veri indirilmedi.

## Concepts and Candidate Mappings
- **Kaldıraç çarpanı (leverage multiplier):** Orantılı maliyetlerde getiri sonlu çarpanla ölçeklenebilir: Teorem 3.2'ye göre ≈(1−κ)√κ·(μ/σ²)^{1/2}·ε^{−1/2}, κ≈0,5828 ((3/2)ξ+log(1−ξ)=0 kökü). Sabit (1−κ)√κ≈0,3185. Kaldıraç arttıkça rebalans maliyeti önce Sharpe'ı, kritik düzeyden sonra GETİRİYİ düşürür. Risk-nötr yatırımcı bile sonlu kaldıraç alır → içsel risk tavanı.
- **(1.1) iç tutarsızlığı (artefakt):** Girişteki (1.1) sabiti 0,3815 basılı; Tablo 1 yaklaşık değerleri ve Teorem 3.2 0,3185 ile tutarlı (0,3185×√5×100=71,22=tablo değeri). Çözülmedi, düzeltilmedi; packet teorem-tutarlı 0,3185'i kullanır, basılı değeri not eder.
- **Tablo 1 (Sharpe 0,5; model çıktısı, piyasa ölçümü DEĞİL):** ε=0,10% ve σ=10% → çarpan 23,15; σ=50% → 10,54. ε=1%: σ=10% → 7,72; σ=50% → 3,66. İllikitlik tavanı sert düşürür.
- **Eşit Sharpe ≠ eşit frontier:** Maliyetlerle yüksek-vol varlık üstündür: %1 spread'de 50%vol/25%getiri → ~%92 maks; 10%vol/5%getiri → ~%39. Aynı getiriye daha düşük kaldıraçla, daha ucuz ulaşır. Embedded-leverage primi rebalans maliyetlerinden de doğabilir (model önerisi; ampirik test YOK).
- **Pertürbasyon sınıfı teşhisi (yöntem dersi):** Risk-averse: bant O(ε^{1/3}), refah kaybı O(ε^{2/3}) — düzenli. Risk-nötr: kaldıraç O(ε^{−1/2}) — TEKİL; sürtünmesiz limit ill-posed. Sürtünme, optimizasyonun yapısını niteliksel değiştirir; "küçük maliyet ≈ küçük düzeltme" varsayılamaz.
- **Evrensel bant oranı:** Risk-nötr optimal bantlarda π−/π+≈0,4172 (4.3), varlıktan bağımsız; maks kaldıraç ≈ min'in ~2,5 katı (basılı). Daha sık rebalans maks getiriyi artıramaz. Maliyet altında getiri-maks ≠ servet-maks; bantlar Merton etrafında asimetrik.
- **Kaynak artefaktları:** Girişte 9 çözülmemiş atıf anahtarı ([]MR0469196 vb.) + kaynakçada 11 çift kayıt. Uydurma referans üretilmedi; anahtarlar çözülmedi.

## GUA-H1 & GUA-H2 & GUA-H3 — OPEN / NOT TESTED
(Bkz. Review 068, Role B.) H1: kripto kaldıraçlı pozisyonlarda net getiri hedef kaldıraçla monoton değildir; sonlu maksimum ε^{−1/2}·(μ/σ²)^{1/2} ölçeklemesiyle niteliksel uyumludur. H2: risk-nötr bant oranı ≈0,4172 model-null'una karşı gözlenen rebalans sapmaları risk-kaçınma/ayrık rebalans/sıçrama/funding ile açıklanabilir olmalıdır. H3: benzer Sharpe'da yüksek vol, optimal kaldıraçta maliyet-sonrası daha yüksek getiri üretir. Test için ücret/funding/tick spesifikasyonları, σ kestirimi ve gerçekleşen maliyet kayıtları gerekir. Hak-kapılı; tarihsel indirme HOLD (WF-MR-002). Hiçbiri bizim verimizde test edilmedi.

## Evidence and Action Boundary
Piyasa verisi analizi YAPILMADI. OHLCV analizi, sinyal/eşik optimizasyonu, işlem, OKX değişikliği YOK. Hiçbir kohort, eşik, ufuk veya işlem kuralı DOGRULANMADI. Kanıt tavanı E1 (ispatlı model sonucu); Tablo 1 ampirik ölçüm sayılamaz. κ, 0,3185/0,3815, 0,4172 ve çarpan değerleri kripto maliyet yapısına (ücret+funding+likidasyon) yeniden türetilmeden taşınamaz. Bot entegrasyonu yok; korunan yollara dokunulmadı.
## Scientific Audit Addendum — 2026-12-19

### Agent-safe interpretation
- Model varsayımları sert: tek riskli varlık, GBM (sıçrama yok), sabit μ/σ/r ve sabit göreli spread, sonsuz derinlik (fiyat etkisi yok), sürekli işlem, sıfır sermaye şartı, long-only WLOG (μ≥0). Kripto perp'lerde funding, likidasyon motoru, değişken ücret ve sonlu derinlik model DIŞIDIR.
- Asimptotikler küçük ε için geçerli (ε<ε0(γ)); kaldıraç arttıkça ve γ küçüldükçe hata büyür; frontier çarpandan sonra DÜŞER. Sayısal Tablo 1 değerleri tam çözümden, parantezler asimptotikten.
- "VaR/marj kuralları çarpanın üstünde gereksizdir" ve "Tobin vergisi örtük tavan indirir" MODEL ÇIKARIMIDIR; ampirik doğrulama makalede yoktur. Embedded-leverage maliyet kanalı da öneridir (Frazzini–Pedersen kısıt-kanalı ikincil atıftır).
- (1.1) sabit tutarsızlığı çapraz kontrolle doğrulandı: PDF metin katmanı ve geç-sürüm LaTeX renderi ikisi de 0,3815 basar; tablo aritmetiği 0,3185'i destekler. Kaynak hatası olarak kaydedildi; sessiz düzeltme yapılmadı.

### Evidence labels
- **Verified (model içi, ispatlı):** Teorem 3.1/3.2/4.1; bant açılımları; ATC/ESR formülleri; κ tekliği; bant oranı 0,4172; asimptotik mertebeler.
- **Source claim:** LTCM 30–40× [38]; Sharpe alıntısı [101]; fayda-literatürü O(ε^{1/3})/O(ε^{2/3}) uyumu [42 vb.]; embedded-leverage ampirik bulguları [39,40] (ikincil).
- **Hypothesis:** GUA-H1/H2/H3; VaR-gereksizlik; vergi-tavanı; maliyet-kanalı primi; her kripto transferi.
- **Not established:** ampirik geçerlilik (hiçbir piyasada test yok), kripto çarpan değerleri, çok-varlıklı genelleme, sıçramalı/sonlu-derinlikli piyasalarda sonuçların korunması.

### Test contract (prospective only)
Etkin maliyet ε (spread+ücret+funding bileşimi) ÖNCEDEN tanımlanır; μ/σ kestirim pencereleri, hedef kaldıraç ızgarası, rebalans kuralı ve metrikler önceden bildirilir; her özellik yalnız kesim öncesi veriden hesaplanır; kronolojik walk-forward + dokunulmamış holdout; naif sabit-kaldıraç ve günlük-reset baseline'ları; rejim/venue ayrımları, likidasyon olayları ve belirsizlik raporlanır. Model sabitleri mekanik taşınmaz; yeniden türetim/kestirim zorunlu. Bu packet tarihsel kripto verisi, backtest veya bot entegrasyonu YETKİLENDİRMEZ; canlı ileri toplama ayrı sahip yetkisine tabidir (WF-MR-002 HOLD'u sürer).