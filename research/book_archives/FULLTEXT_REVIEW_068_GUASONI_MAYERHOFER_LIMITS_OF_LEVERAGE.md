# FULLTEXT_REVIEW_068 — Guasoni & Mayerhofer (2016), The Limits of Leverage

**İnceleme tarihi:** 2026-12-19 (erişim 2026-12-19T01:20Z UTC)
**Eser:** Paolo Guasoni, Eberhard Mayerhofer, *The Limits of Leverage*, arXiv:1506.02802v2 [q-fin.PM], 18 Şubat 2016. Boston University (Math & Stats) + Dublin City University (School of Mathematical Sciences). JEL G11, G12; MSC 91G10, 91G80.
**Okunan sürüm:** v2. PDF akışında "arXiv:1506.02802v2 [q-fin.PM] 18 Feb 2016" damgası doğrulandı. Gövde başlığı "February 19, 2016" (damga ile 1 gün fark — artefakt). v2'de dergi referansı yok; hakemli yayın durumu artefaktta belirtilmedi (kaynakça [53] aynı çalışmanın SSRN 2446817 sürümüne öz-atıftır).
**Arşiv dosyası:** `research/book_archives/1506.02802.pdf` (1282809 bayt)
**Git blob SHA-1:** `56b48bec8317c73ff581c4ec2f3dcf6231aa39a4` (origin/main ile aynı)
**Okunan kaynak:** Arşiv PDF'inin kendisi; 42/42 sayfa metin katmanı çıkarıldı (pdfjs). Şekiller (Fig 1–4) görsel incelenmedi; caption ve gövde tarifleri okundu. Tek çapraz kontrol: (1.1) sabitinin basılı değeri ar5iv LaTeX renderinde de doğrulandı (ar5iv GEÇ sürüm renderidir — kurumlar farklı; içerik okuması yalnız v2 PDF'ten).
**Hak durumu:** arXiv açık erişim PDF; lisans metni çıkarılan metinde görünmedi. TEORİK çalışma: ampirik piyasa verisi İÇERMEZ; Tablo 1 modelin sayısal çözümüdür, piyasa ölçümü değildir. Veri indirilmedi.
**Kapsam:** Bölüm 1–6 + Ek A–E + kaynakça 1–113. Spec envanteriyle birebir uyumlu.
**Yöntem:** Tek asistan oturumunda manuel Role A/B/C. Role C MEKANİK KONTROLDÜR; bağımsız değerlendirme iddia edilmez (ROLE_PROMPTS).

## Üç-Fonksiyon Değerlendirme Tablosu (ROLE_PROMPTS)

| Fonksiyon | Desteklenen | Desteklenmeyen | Kanıt tavanı | Test durumu | Referans |
|---|---|---|---|---|---|
| 1. Doğrudan alan kanıtı | TEORİK, ampirik değil. Model-içi kanıtlanmış sonuçlar: orantılı maliyetlerde kaldıraç getiriyi sonlu bir çarpanla sınırlar (leverage multiplier ~ (1−κ)√κ·(μ/σ²)^{1/2}·ε^{−1/2}, κ≈0,5828); kaldıraç arttıkça rebalans maliyeti Sharpe'ı düşürür, kritik düzeyden sonra getiriyi de düşürür; eşit Sharpe'lı iki varlıktan yüksek volatiliteli olan maliyet-sonrası üstün frontier üretir; risk-nötr yatırımcı bile sonlu kaldıraç alır (içsel risk tavanı) | Ampirik doğrulama (makalede YOK); kripto/genel piyasa geçerliliği; sonsuz derinlik, sabit spread, GBM, sıfır sermaye şartı varsayımlarının gerçek piyasada geçerliliği; Tablo 1'in piyasa ölçümü sayılması | E1: literatür-destekli, ispatlı model sonucu (MSI ölçeğinde kanıt tavanı); sayısal örnekler model çıktısı | Kripto uygulaması NOT TESTED; hipotezler OPEN | Sec 2–4; Teorem 3.1/3.2/4.1; Tablo 1; Ek A–E |
| 2. Bilimsel yöntem ve kavramsal çerçeve | Tekil (singular) vs düzenli (regular) pertürbasyon ayrımı: risk-averse sınır O(ε^{1/3}) bant / O(ε^{2/3}) refah kaybı düzenli; risk-nötr O(ε^{−1/2}) tekil — sürtünmesiz limit ill-posed; HJB + serbest-sınır + smooth-pasting + yansıtılmış difüzyon + ergodik kapanışlarla doğrulama (verification) disiplini; asimptotik geçerlilik sınırının açık beyanı (ε<ε0(γ); kaldıraç arttıkça hata büyür); maliyet altında getiri-maks ≠ servet-maks ayrımı; evrensel bant oranı π−/π+≈0,4172 model-değişmezi | Asimptotiklerin büyük ε / yüksek kaldıraçta geçerliliği (kaynak beyanı); tek-varlıklı modelin çok-varlıklı genellemesi; sayısal çözüm hassasiyetinin bağımsız tekrarı | Yöntem deseni güçlü: pertürbasyon sınıfı teşhisi ve doğrulama zinciri taşınabilir | Uygulamalı test NOT TESTED | Teorem 3.1(iv), 3.2(iv); Sec 5; Ek B/C/D; Eq 3.7–3.14, 4.3 |
| 3. Keşifçi fikirler ve analojiler | Kaldıraç çarpanı = içsel risk tavanı → VaR/marj kuralları yalnız çarpanın altına inerse bağlayıcı, aksi halde gereksiz (model çıkarımı); işlem vergisi/ücret artışı örtük kaldıraç tavanı indirir; embedded-leverage primi kısıtlara EK olarak rebalans maliyetlerinden doğabilir ve illikit varlıklarda daha büyük olmalı (model önerisi, test edilmedi); kaldıraçlı ETF/token rebalans kayması literatürüne köprü [5,6,17,45,58,63,83,93,108,109]; bant oranı 0,4172 rebalans davranışı için aday null | Bu çıkarımların ampirik kanıtı (makalede yok); kripto perp/funding/likidasyon motorlarının modelde olmaması; analojinin mekanizma sayılması | Hipotez üretici; analoji sınırı: sabit spread + sonsuz derinlik + GBM vs kripto sıçrama, değişken ücret, funding, sonlu derinlik | OPEN / NOT TESTED | Sec 1, 4.1–4.3, 6; refs [2,38,39,40] |
## Role A — Knowledge & Provenance

**Kimlik/provenance:** PASS. İki yazar, kurumlar, v2 damgası PDF içinde doğrulandı. Blob origin/main'de (1282809 bayt). 42 sayfa; kaynakça 113 kayıt sayıldı; Ek A–E tamam.

**İddia → referans haritası** (K=kaynak sonucu [model-içi], İ=ikincil iddia, Y=model çıkarımı/yorum):

| # | İddia | Konum | Tür |
|---|---|---|---|
| A1 | Model: güvenli varlık r≥0; riskli varlık ask dS/S=(μ+r)dt+σdB, bid (1−ε)S; sabit göreli spread ε>0; sonsuz derinlik (her miktar bid/ask'tan işlem görür); sürekli işlem; sıfır sermaye şartı | Sec 1–2 | K (varsayım) |
| A2 | Amaç: ESR (2.3) = uzun-dönem ortalama getiri − (γ/2)·gerçekleşen varyans; γ>0 risk-kaçınma vekili, γ=0 ortalama getiri, γ=1 log-fayda; sürtünmesiz halde Merton π*=μ/(γσ²) | Sec 2, Eq 2.1–2.3 | K |
| A3 | Teorem 3.1 (γ>0, γ≠μ/σ²): küçük ε için serbest-sınır problemi (3.1)–(3.5) tek çözümlü; optimal politika π'yi [π−,π+] içinde tutan minimal işlem; maksimum performans μπ−−(γσ²/2)π−² (3.6) | Sec 3.1 | K (ispatlı) |
| A4 | Bant açılımı (3.7): π±=π*±((3/4γ)π*²(π*−1)²)^{1/3}ε^{1/3}−((1−γ)π*/γ)(γπ*(π*−1)/6)^{1/3}ε^{2/3}+O(ε); γ=1'de ε^{2/3} terimi kaybolur; ESR birinci mertebede CRRA fayda ESR'siyle çakışır [42, Eq 2.4] | Sec 3.1, 4.1–4.2 | K |
| A5 | m̂ (3.8), ŝ (3.9), ATC (3.10)=(3σ²/γ)(γπ*(π*−1)/6)^{4/3}ε^{2/3}+O(ε), ESR (3.11): refah kaybı O(ε^{2/3}); maliyetler getiriyi düşürür, oynaklığı artırır | Sec 3.1 | K |
| A6 | Teorem 3.2 (γ=0): π−=(1−κ)κ^{1/2}(μ/σ²)^{1/2}ε^{−1/2}+1+O(ε^{1/2}); π+=κ^{1/2}(μ/σ²)^{1/2}ε^{−1/2}+1+O(ε^{1/2}); κ≈0,5828, (3/2)ξ+log(1−ξ)=0'ın (0,1)'deki tek kökü; maks beklenen getiri r+μπ− (3.12) | Sec 3.2, Ek D | K (ispatlı) |
| A7 | (1.1) çarpan ≈ 0,3815·(μ/σ²)^{1/2}·ε^{−1/2} BASILI; Teorem 3.2 sabiti (1−κ)√κ≈0,3185; Tablo 1 parantez değerleri 0,3185 ile tutarlı (0,3185×√5×100=71,22) → İÇ TUTARSIZLIK artefaktı (rakam transpozisyonu şüphesi); çözülmedi, düzeltilmedi | Eq 1.1 vs Tablo 1, Teorem 3.2 | K (artefakt kaydı) |
| A8 | Tablo 1 (Sharpe 0,5 sabit; sayısal (yaklaşık)): σ=10%: 71,85(71,22) / 23,15(22,58) / 7,72(7,12); σ=20%: 50,88(50,36) / 16,45(15,92) / 5,56(5,04); σ=50%: 32,30(31,85) / 10,54(10,07) / 3,66(3,18) — (3.1)'in sayısal çözümü; PİYASA VERİSİ DEĞİL | Tablo 1 p3 | K (model çıktısı) |
| A9 | Risk-nötr seçim anlamlı: sonlu kaldıraç; çarpan içsel risk tavanı; VaR-benzeri marj kuralları yalnız çarpanın altında bağlayıcı; Tobin vergisi örtük tavan indirir | Sec 1 | Y |
| A10 | Eşit Sharpe ≠ eşit frontier: %1 spread'de 10%vol/5%getiri → maks ~%39 (7,72×5%); 50%vol/25%getiri → 3,66×25%≈%92; yüksek vol daha düşük kaldıraçla aynı getiriyi daha ucuz üretir | Sec 1, 4.3, Fig 4 | K+Y || A11 | Ağırlık oynaklığı σπ(1−π): π=0,1'de sıfır; long-only'de ≤σ/4; kaldıraçla hızla büyür → rebalans ihtiyacı mekanizması (4.1) | Sec 4.1 | K |
| A12 | Bantlar Merton etrafında ASİMETRİK (fayda-maks [42] simetrik); maliyet altında beklenen-getiri maks ≠ beklenen-servet maks | Sec 4.2 | K |
| A13 | π−/π+≈0,4172 evrensel (4.3); maks kaldıraç ≈ min'in ~2,5 katı (basılı; 1/0,4172≈2,4); daha sık rebalans maks getiriyi ARTIRAMAZ; dar bantlar risk-kaçınma veya model-dışı (sıçrama) ile açıklanır; örnek μ=8%,σ=16%,ε=1%: bant ~6–14 | Sec 4.2, Fig 3 | K+Y |
| A14 | Çözülebilirlik π<1/ε (4.4) gerçekçi spread'lerde bağlayıcı değil; μ≥0 ile short'suz stratejiler WLOG (Lemma A.3) | Sec 4.2, Ek A | K |
| A15 | Teorem 4.1: μ>σ², (4.5) ve HJB varsayımları altında γ↓0 risk-averse→risk-nötr yakınsama | Sec 4.4, Ek E | K (koşullu) |
| A16 | Risk-averse sonuçlar literatürle uyumlu O(ε^{1/3})/O(ε^{2/3}); risk-nötr O(ε^{−1/2}) YENİ ve tekil pertürbasyon; sürtünmesiz problem ill-posed | Sec 1 | K+İ (atıf anahtarları çözülmemiş) |
| A17 | Embedded leverage [39,40]: prim rebalans maliyetlerinden de doğabilir; illikit varlıklarda daha büyük olmalı — model ÖNERİSİ, burada test edilmedi; [2] risk-parity bağlantısı | Sec 1, 4.3 | Y+İ |
| A18 | LTCM kaldıraç 30–40× [38]; Sharpe alıntısı [101] | Sec 1 | İ |
| A19 | Asimptotik geçerlilik: ε<ε0(γ); kaldıraç arttıkça/γ küçüldükçe hata büyür; frontier çarpanda tepe yapar, sonrası düşer | Sec 4.1, Fig 2 | K (sınır beyanı) |
| A20 | Ek A: self-financing (A.1–2), çözülebilirlik ε′>ε (A.3), integrabilite (A.4); Ek B: HJB doğrulama, yansıtılmış difüzyon (Skorokhod [74]), durağan yoğunluk (B.30–31); Ek C: ergodik ATC (C.4), m̂/ŝ² (C.7–8); Ek D: δ=ε^{1/2} tekil analiz, κ tekliği (D.8); Ek E: yakınsama (Lemma E.1, Teorem 4.1) | Ek A–E | K (teknik) |

**Kaynak artefaktları (spec §5 uyarınca kaydedildi, UYDURMA REFERANS ÜRETİLMEDİ):**

Girişte 9 çözülmemiş atıf anahtarı basılı: `[]MR0469196`, `[]constantinides.86`, `[]MR1080472`, `[]MR942619`, `[]dumas.luciano.91`, `[]MR1284980`, `[]MR2076549`, `[]gerhold.al.11`, `[]kallsen2013general` (p4). Çözülmemiş bırakıldı; kaynakçadaki olası eşleşmeler ASSERT EDİLMEDİ.

Kaynakçada 11 çift kayıt: [12]/[13] Borodin–Salminen; [20]/[27] Constantinides–Zariphopoulou; [21]/[22] Constantinides 1986; [35]/[36] Dumas–Luciano; [51]/[54] Guasoni–Rásonyi–Schachermayer; [56]/[57] Gunning–Rossi; [68]/[69] Kallsen–Muhle-Karbe; [86]/[87] Magill–Constantinides; [97]/[98] Rogers; [106]/[107] Taksar–Klass–Assaf; [111]/[112] Welch–Goyal.

(1.1) sabiti 0,3815 basılı; Tablo 1 ve Teorem 3.2 ile 0,3185 tutarlı (A7). Çözülmemiş iç tutarsızlık.

Gövde tarihi 19 Feb vs damga 18 Feb (1 gün).

**Boşluklar:** şekiller dijitleştirilmedi; sayısal çözümler bağımsız yeniden üretilmedi; dergi durumu v2'de yok.
**Durum:** Kabul.
## Role B — Technical Science

**Kavramlar:** kaldıraç çarpanı; no-trade bandı; ortalama işlem maliyeti (ATC); eşdeğer güvenli oran (ESR); tekil pertürbasyon; içsel risk tavanı; maliyet-koşullu frontier; evrensel bant oranı.

**Ölçülebilir konstrüktlar:** Λ(μ,σ,ε) kaldıraç çarpanı tahmini; [π−,π+] bant genişliği/oranı; ATC (gerçekleşen ücret+spread ödemeleri / zaman); maliyet-sonrası getiri-varyans frontier'i; ε etkin göreli maliyet (spread+ücret bileşimi); γ vekili seçimi.

**Yanlışlanabilir aday sorular (tümü OPEN / NOT TESTED):**
- **GUA-H1 (maliyet-koşullu kaldıraç tavanı):** Orantılı maliyetin baskın olduğu kripto kaldıraçlı pozisyonlarda uzun-dönem net getiri hedef kaldıraçla monoton DEĞİLDİR; sonlu bir maksimum vardır ve konumu ε^{−1/2}·(μ/σ²)^{1/2} ölçeklemesiyle niteliksel uyumludur. Yanlışlama: erişilebilir aralıkta net getiri monoton artar veya tavan maliyet/volatilite ölçeklemesiyle ilişkisizdir.
- **GUA-H2 (bant-oranı null'u):** Model varsayımları altında risk-nötr optimal bant oranı ≈0,4172'dir; gözlenen kaldıraçlı ürün rebalansları (ör. günlük-reset token) bundan sistematik sapar; sapma risk-kaçınma, ayrık rebalans, sıçrama veya funding ile açıklanabilir olmalıdır. Yanlışlama: sapma bu adaylarla açıklanamaz veya model-bantları kontrollü karşılaştırmada naif rebalansı maliyet-sonrası yenemez. Yalnız tasarım; tarihsel backtest YOK (HOLD).
- **GUA-H3 (volatilite-maliyet sıralaması):** Benzer Sharpe'lı enstrümanlar arasında yüksek volatiliteli olan, optimal kaldıraçta maliyet-sonrası daha yüksek getiri üretir (model sıralaması). Yanlışlama: sıralama maliyetler sonrası tersine döner veya kaybolur.

**Kontroller/alternatifler:** spread/ücret/funding ayrıştırması; μ ve σ'nun zaman-değişkenliği (model sabit varsayar; μ tahmin hatası büyük); sıçramalar; sonlu derinlik ve fiyat etkisi; ayrık rebalans; likidasyon/marj motorları (model sıfır sermaye şartı varsayar); rejim ayrımları; çoklu-test düzeltmesi; kronolojik walk-forward. Eşik optimizasyonu YOK.
**Veri ihtiyacı:** enstrüman ücret/funding/tick spesifikasyonları + σ kestirimi için fiyat serisi + gerçekleşen işlem maliyeti kayıtları. Hak-kapılı; tarihsel indirme HOLD (WF-MR-002). Bu görevde veri indirilmedi.
**Test edilemeyen:** model parametrelerinin gerçek piyasada sabitliği; sonsuz derinlik varsayımı; kripto likidasyon motorunun model-dışı etkisi. **Durum:** Kabul; hipotezler OPEN.
## Role C — Mekanik Red-Team Kontrolü (aynı oturum — bağımsız DEĞİL)

| Madde | Sonuç | İncelenen kanıt / sınır |
|---|---|---|
| Kimlik, sürüm, hash | PASS | v2 damgası; blob 56b48bec…, 1282809 bayt, 42 sayfa |
| Kapsam tamlığı | PASS | 1–6 + Ek A–E + refs 1–113 sayıldı |
| Teorik statü doğruluğu | PASS | Ampirik veri yok; Tablo 1 sayısal model çıktısı olarak etiketli; E1 tavanı aşılmadı |
| Artefakt kaydı | PASS | 9 çözülmemiş anahtar + 11 çift kayıt + (1.1) iç tutarsızlığı + tarih farkı kaydedildi; uydurma referans/düzeltme YOK |
| Sabit tutarlılığı | PASS (kayıt) | 0,3815 basılı (PDF + geç-sürüm LaTeX renderi aynı); Tablo 1 aritmetiği 0,3185'i destekler; teorem-sabit (1−κ)√κ≈0,3185 kullanıldı, kaynak-değeri not edildi |
| Asimptotik dürüstlük | PASS | ε<ε0(γ) sınırı ve yüksek-kaldıraç hata büyümesi taşındı |
| Nedensel/ampirik dil | PASS | A9/A17 model çıkarımı olarak etiketli; ampirik doğrulama iddiası yok |
| Seçilim/varsayım | PASS (sınırlı) | Tek riskli varlık, GBM, sabit spread, sonsuz derinlik, long-only WLOG — sınırlar Provenance'ta |
| Kripto transferi | NOT TESTED | Veri yok, hak yok, HOLD; hipotez yükseltilmedi |
| Bağımsızlık | FAIL (tasarım gereği) | Aynı oturum mekanik kontrolü; bağımsız doğrulama İDDİA EDİLMEZ |

**Kapsam:** yalnız bu PDF, repo metadata ve tek sabit çapraz kontrolü. **Reviewer sınırı:** tek model/oturum.

## Orchestrator Uzlaştırması

- **Kabul edilen (model sınırı içinde):** Teorem 3.1/3.2/4.1 sonuçları; O(ε^{1/3})/O(ε^{2/3}) vs O(ε^{−1/2}) pertürbasyon ayrımı; bant asimetrisi; evrensel oran 0,4172; getiri-maks ≠ servet-maks; çarpanın ε ve μ/σ² ölçeklemesi.
- **Yalnız hipotez:** GUA-H1/H2/H3; VaR-gereksizlik çıkarımı; vergi-tavanı çıkarımı; embedded-leverage maliyet kanalı; her kripto transferi.
- **Reddedilen/yükseltilmeyen:** Tablo 1'in piyasa ölçümü sayılması; 0,3815/0,3185 tutarsızlığının sessizce "düzeltilmesi"; çözülmemiş anahtarlara referans uydurulması; çarpan sabitlerinin kripto maliyet yapısına yeniden-türetilmeden taşınması; "ampirik olarak doğrulanmış kaldıraç sınırı" dili.
- **Çözülmemiş:** (1.1) sabit hatası (kaynak tarafında); 9 anahtarın gerçek hedefleri; geç sürümle kurum/farklılık (v2 burada yetkili); sayısal çözümlerin bağımsız tekrarı.
- **Sonraki adım:** AGENT_KNOWLEDGE_PACKET_076; ardından kaynak 4: 1408.1494 v1 (review 069, Garcia Bitcoin bubbles, 16 ana + 12 ESM). 064/065 retrofit kuyrukta.
- **Kabul durumu:** ROLE_PROMPTS yedi zorunlu içerik karşılandı; review kabul.

## Kanıt ve Eylem Sınırı

Açık beyan: OHLCV analizi YAPILMADI; sinyal/eşik optimizasyonu YAPILMADI; işlem YAPILMADI; OKX CryptoScalp Pro'da değişiklik YAPILMADI; MomentumRadarCollector ve QuANN_Forecast'a dokunulmadı. Tarihsel veri indirme HOLD'u (WF-MR-002) ihlal edilmedi — hiçbir piyasa verisi indirilmedi. Hiçbir hipotez yükseltilmedi; hiçbir kohort, eşik, ufuk veya işlem kuralı doğrulanmadı. Kanıt tavanı: E1 (ispatlı model sonucu, ampirik doğrulama yok); kripto uygulaması OPEN / NOT TESTED.