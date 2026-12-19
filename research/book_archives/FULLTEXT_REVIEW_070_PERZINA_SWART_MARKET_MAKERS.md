# FULLTEXT_REVIEW_070 — Peržina & Swart (2016), How Many Market Makers Does a Market Need? (Stigler-Luckock modeline market maker eklenmesi)

**İnceleme tarihi:** 2026-12-20 (UTC erişim: 2026-12-19T19:05Z; yerel Asia/Shanghai 2026-12-20)
**Eser:** Vít Peržina (Univerzita Karlova, Matematicko-fyzikální fakulta, Praha), Jan M. Swart (ÚTIA ASCR, Praha), *How many market makers does a market need?*, arXiv:1612.00981v1 [q-fin.MF], 3 Aralık 2016. PDF içi tarih: 6 Aralık 2016. Destek: GA ČR grant 15-08819S. MSC 2010: 82C27 (birincil); 60K35, 82C26, 60K25 (ikincil).
**Okunan sürüm:** v1. PDF akışında "arXiv:1612.00981v1 [q-fin.MF] 3 Dec 2016" damgası doğrulandı. BAŞLIK PROVENANCE NOTU (spec §5): arşiv v1 başlığı "How many market makers does a market need?"; güncel arXiv metadata bu oturumda arxiv.org/abs/1612.00981 üzerinden birinci elden doğrulandı: v2 (25 Haz 2018) başlığı "How much market making does a market need?", yorum "Changed the title. 15 pages, 2 figures. The 2016 Applied Probability Trust Lecture". Okunan sürümün başlığı kullanılır, fark kaydedilir. STIGLER_LUCKOCK dosya adında YOK: Stigler (1964) ve Luckock (2003) ortak yazar değil, özet ve gövdede atıf yapılan önceki mucitlerdir; yazarlar yalnız Peržina ve Swart.
**Arşiv dosyası:** `research/book_archives/1612.00981.pdf` (193214 bayt)
**Git blob SHA-1:** `4a1cdb605b75d77c590b13a2d0de98e52c3baa1d` (origin/main ile aynı)
**Okunan kaynak:** Arşiv PDF'inin kendisi; 14/14 sayfanın metin katmanı çıkarıldı (pdfjs, Node). Şekiller görsel incelenmedi, dijitleştirilmedi; caption ve gövde tarifleri okundu. Çıkarma artefaktı: aksanlar ayrışık yazıldı (ör. "V´ıt Perˇzina"), matematik düz metne indi — ÇIKARMA artefaktı, kaynak hatası değil.
**Hak durumu:** arXiv açık erişim PDF; abs sayfasında lisans arXiv nonexclusive-distrib 1.0 olarak görüldü; PDF içinde lisans metni yok. Makalede gerçek piyasa verisi YOK: saf teori + modelin kendi simülasyonu. Tarafımızdan hiçbir veri indirilmedi.
**Kapsam:** Bölüm 1–3 (1.1–1.2, 2.1–2.3, 3.1–3.4) + kaynakça 20 kayıt ([Bar05], [BS93], [CG09], [CST10], [CTPA11], [FS15], [KY16], [Luc03], [Mas00], [MS12], [Pla11], [Sla13], [Smi12], [SRR16], [Sti64], [Swa15], [Swa16], [Wal74], [Yud12a], [Yud12b]). Spec envanteriyle uyumlu: "1-3 + refs; TEORİK". SI yok.
**Yöntem:** Tek asistan oturumunda manuel Role A/B/C. Role C MEKANİK KONTROLDÜR; bağımsız değerlendirme iddia edilmez (ROLE_PROMPTS: aynı oturumda bağımsızlık simüle edilmez).

## Üç-Fonksiyon Değerlendirme Tablosu (ROLE_PROMPTS)

| Fonksiyon | Desteklenen | Desteklenmeyen | Kanıt tavanı | Test durumu | Referans |
|---|---|---|---|---|---|
| 1. Doğrudan alan kanıtı | Model-İÇİ mekanizma sonuçları: market maker (MM) eklemek rekabet penceresini (competitive window) daraltır; sürekli modellerde kritik oran ρc=VW (Walrasian işlem hacmi) pencereyi tamamen kapatır ve bid/ask Walrasian fiyata yakınsar (Thm 3 mekanizması + simülasyon ρc=0.5); ρ>VW'de fiyat rastgele bir düzeyde DONAR (fixation, Thm 4) ve bu düzey genel olarak Walrasian fiyattan FARKLIDIR; uniform modelde MM'siz pencere x−≈0.218, x+≈0.782, VL≈0.782 > VW=0.5 | Gerçek piyasa kanıtı: hiçbir borsa/enstrüman verisi yok; ρc=VW'nin ampirik kalibrasyonu; VW'nin doğrudan gözlenebilirliği; ayrık fiyatlı (tick'li) piyasalara Thm 4 transferi (A6 ayrık modelleri DIŞLAR — yazarların açık sınırı); iptalli/emir- clustering'li gerçek defterlere nicel transfer | Matematiksel model teoremleri (bir kısmı koşullu: J(VL) üzerinde invariant law varlığı AÇIK PROBLEM) + model simülasyonu; ampirik gözlem SIFIR | Modern kriptoya transfer NOT TESTED; hipotezler OPEN | Sec 2–3; Thm 2–4; Fig 1–2; Sec 3.3 p10 (A6 sınırı); Sec 3.4 |
| 2. Bilimsel yöntem ve kavramsal çerçeve | Rank-based Markov zinciri ailesinin açık üyesi (Bak-Sneppen, kanyon, e-posta kuyruğu modelleriyle yapısal akrabalık); durağanlık → diferansiyel denklem türetmesi (Luckock denklemi (2.7), MM ile (3.1): λ± → λ±−ρ); pozitif yineleme kriteri (Φ(V)<1/VW², Prop 1); gambler's ruin alt sınırı (Lemma 5: 1−λ+(y)/ρ), coupling + kuvvetli büyük sayılar yasası ile ispat (Lemma 6–8, Thm 4); açık problem dürüstlüğü (invariant law varlığı ispatlanmadı, açıkça yazıldı); modelleme sınırlarının açık beyanı (iptal yok, fiyat-bağımsız geliş oranları, orta zaman ölçeği ~dakika geçerliliği) | Ampirik doğrulama yöntemi (veri yok); [Swa16], [KY16], [Luc03] sonuçlarının bu makalede yeniden ispatı (atıf olarak alınır — dış çapraz kontrol); simülasyon kodunun/parametrelerinin verilmemesi (yeniden üretilebilirlik sınırlı) | Yöntem şablonu güçlü ve taşınabilir; ispatlar model-içi rigoröz; koşullu sonuçlar etiketli | Tasarım düzeyinde kabul; uygulamalı test NOT TESTED | Sec 1.2 p4; Sec 2.2–2.3; Sec 3.2–3.3; Lemma 5–8 |
| 3. Keşifçi fikirler ve analojiler | Öz-düzenleme (self-regulation) beklentisi: MM kârı pencere genişliğiyle orantılı olduğundan gerçek piyasada MM giriş oranının uzun vadede ≈VW'ye öz-düzenleneceği (yazarların AÇIK hipotezi, test edilmedi); limit durumda tüm işlemin MM üzerinden geçmesi; "donma" (freezing) olgusunun likidite duvarı/fiyat sabitlenmesi (pinning) için aday analoji; tick boyutunun pencereye alt sınır koyması; rank-based SOC ailesinden kritiklik ödünçleme soruları [BS93, MS12, FS15] | Bu mekanizmaların gerçek piyasada doğrudan ölçümü; donma→pinning analojisinin mekanizma sayılması; öz-düzenlemenin kanıtlanmış davranış sayılması; ρ>VW rejiminin "iyi likidite" diye okunması (fiyat Walrasian olmayan rastgele düzeyde donar, bazı MM emirleri hiç eşleşmez) | Hipotez üretici; analoji sınırı açık; kaynak teorik | OPEN / NOT TESTED | Sec 1.2 p4; Sec 3.1; Sec 3.4 p12–13; refs [BS93, MS12, FS15, Swa15] |

## Role A — Knowledge & Provenance

**Kimlik/provenance:** PASS. İki yazar, Praha kurumları, v1 damgası doğrulandı; blob origin/main'de (193214 bayt, 14 sayfa). Başlık farkı (v1/v2) birinci elden metadata kontrolüyle kaydedildi. Kaynakça 20 kayıt sayıldı; alfabetik anahtarlı, uydurma referans yok. Hak: arXiv nonexclusive-distrib 1.0 (abs sayfası); PDF içi lisans metni yok.

**İddia → referans haritası** (K=kaynak bulgusu/teoremi, İ=ikincil iddia/atıf, Y=yazar yorumu/hipotezi):

| # | İddia | Konum | Tür |
|---|---|---|---|
| A1 | Model: birim boyutlu limit emirler, sayma ölçüleri (X−,X+); bid/ask M± (1.1); iptal YOK; ask üstüne gelen alış / bid altına gelen satış limit emri market emrine dönüşür; varsayımlar (A1)–(A4): λ− azalmayan olmayan, λ+ artan, sürekli, λ+−λ− kesin artan, λ±>0 | Sec 1.1 p2–3 | K (model tanımı) |
| A2 | MM genişletmesi: Poisson oran ρ ile gelen MM, güncel bid ve ask'a birer alış+satış limit emri koyar (iç bölgedeyse); tüm Poisson süreçleri bağımsız | Sec 1.1 p3 | K (model tanımı) |
| A3 | Tarih: model en az dört kez bağımsız (yeniden) icat edildi [Sti64, Luc03, Pla11, Yud12b]; market emirli modeller [Swa16] (pozitif yineleme kriteri); [KY16] liminf/limsup'un deterministik değerleri (teknik koşullar altında); Luckock genel λ± ile denge dağılımını hesapladı | Sec 1.2 p3–4 | İ (atıf; bu oturumda okunmadı) |
| A4 | Realizm sınırları: geliş oranları güncel fiyattan bağımsız; gerçek spekülatörler fiyata göreli emir koyar; "sessiz bekleyen" traderlar defterde görünmez; iptalsizlik uzun vadede gerçek dışı, orta zaman ölçeğinde (~dakika) yaklaşık geçerli — sonsuz-zaman limiti orta ölçekli defterin yaklaşık tarifidir | Sec 1.2 p4 | Y (yazar değerlendirmesi) |
| A5 | Walrasian fiyat xW ve hacim VW: λ−(xW)=λ+(xW)=VW (2.1); MM'siz modelde bid/ask xW'de oturmaz, rekabet penceresi (x−,x+) içinde dalgalanır, λ−(x−)=λ+(x+)=VL; VL>VW | Sec 2.1 p5 | K (model-içi) |
| A6 | Uniform model simülasyonu (I=[0,1], λ−=1−x, λ+=x; boş defterden 10.000 trader): x−≈0.218, x+≈0.782, VL≈0.782 vs VW=0.5; pencere dışında kalan emirler sonsuza dek kalır; Luckock formülü VL=1/z, z: e^(−z)−z+1=0 | Sec 2.1, Fig 1 | K (simülasyon; şekil dijitleştirilmedi) |
| A7 | Prop 1: J(V) kısıtlı modeli pozitif yinelemeli ⟺ Φ(V)<1/VW² (Φ (2.3)'te); VL=sup{V: Φ(V)<1/VW²} (2.4); [KY16 Thm 2.1–2.2] ek teknik varsayımlar altında liminf/limsup = pencere sınırları (a.s.); λ−=(1−x)^α, λ+=x^α, 0<α≤1/2 için VL=Vmax (pencere=tüm I) | Sec 2.2 p6 | K (Prop 1 [Swa16]'dan türetilir; KY16 dış) |
| A8 | Thm 2 (Luckock diferansiyel denklemi (2.7)): invariant law varsa f± süreklidir ve denklemi çözer; J(VL) üzerinde invariant law VARLIĞI açık problem; f−(J−), f+(J+) boş-defter olasılıkları (2.8); >0 ⟺ pozitif yineleme; pencere sınırında f±=0 | Sec 2.3 p7 | K + açık problem (dürüst kayıt) |
| A9 | Fig 2: ρ=0, 0.2, 0.5, 0.6 (üç ayrı ρ=0.6 paneli, farklı dikey ölçek); ρ arttıkça pencere daralır; ρ=ρc=0.5=VW'de kapanır, bid/ask xW'de oturur; ρ>ρc'de her koşuda FARKLI rastgele limite yakınsama (donma) | Sec 3.1, Fig 2 p8 | K (simülasyon) |
| A10 | Thm 3: Luckock denklemi ρ≥0 için (3.1) ile genelleşir (λ± yerine λ±−ρ); ispat: durağanlık + f± sürekliliği (atom yokluğu); ρ<VW için Ṽmax (3.3), VL↓VW ve pencere uzunluğu ρ↑VW ile sıfıra gider | Sec 3.2 p8–9 | K (ispatlı) |
| A11 | Thm 4 (fiyatın sabitlenmesi): (A2),(A4),(A6) ve ρ≥VW (genelleştirilmiş VW=sup_x(λ−∧λ+), (3.4)) altında M±_t → M∞ a.s.; M∞'un desteği {x: λ−(x)∨λ+(x)≤ρ}; ρ=VW ise M∞=xW a.s.; ρ>VW ise destek pozitif uzunluklu C=[C−,C+] aralığı; Lemma 5 gambler's ruin (1−λ+(y)/ρ), Lemma 6 pencere sınırı, Lemma 7 donma, Lemma 8 destek sınırı; ispat coupling + SLLN | Sec 3.3 p10–12 | K (ispatlı) |
| A12 | (A6) KISITLAYICI: ayrık fiyatlı modeller (1.2)–(1.3) inşasıyla kapsanır ama (A6)'yı sağlamaz → Thm 4 ayrık modellere UYGULANMAZ (yazarların açık beyanı) | Sec 3.3 p10 | K (açık sınır) |
| A13 | Sonuç: MM kârı eşleşmeyle ve pencere genişliğiyle orantılı; pencere sıfıra inince MM güdüsü kalmaz → gerçek piyasada öz-düzenleyici mekanizma beklenir, MM oranı uzun vadede ≈VW; limit durumda tüm işlem MM üzerinden; gelecek modeller: kâr-maliyet-risk tartan öz-düzenleme + ayrık fiyat (tick pencereye alt sınır koyar) | Sec 3.4 p12–13 | Y (açık hipotez/beklenti; test edilmedi) |
| A14 | Rank-based aile: Bak-Sneppen [BS93], Meester-Sarkar [MS12], kanyon oluşumu [Swa15], e-posta kuyrukları [Bar05, CG09]; hepsinde "en düşük/yüksek parçacığı öldür" kuralı; [FS15] kritik nokta şekli sonuçlarının Stigler-Luckock'a da taşınacağı KONJEKTÜRÜ | Sec 1.2 p4 | İ + Y (konjektür) |

**Artefaktlar/boşluklar (basılı, düzeltilmedi):** "Luckcock's" (çok yerde), "Stigler-Luckcock" (p4, p10), "Stiger-Luckock" (p13), "behvior" (p4), "prespective" (p4), "ony" (p3), "intial" (p11), "bid and as prices" (p7), "the by the" (p6) yazım hataları; p5 gövdesinde uniform model "λ+(x) = 1" yazıyor, Fig 1 caption ve Sec 3.1 "λ+(x) = x" ile çelişiyor (gövde yazım hatası olarak değerlendirildi, bağlam caption'ı destekliyor); (1.2)'de dλ+ için "−1{⌈x⌉ is odd}" işareti, hemen sonraki "+1 on (0,1],(2,3]" tarifıyla çelişkili; Φ "[VL,Vmax]→R, Φ(0)=0" tanım aralığı tutarsız (bağlam [VW,Vmax] düşündürüyor); Sec 3.1'de "the rate ρ of market orders" ifadesi market makers olmalı. Çıkarma artefaktı: aksan ayrışması. Şekiller dijitleştirilmedi; simülasyon kodu/parametreleri makalede yok; ham veri yok (zaten ampirik veri kullanılmıyor). [Swa16], [KY16], [Luc03], [FS15] bu oturumda okunmadı — dış çapraz kontrol olarak işaretli.
**Durum:** Kabul.

## Role B — Technical Science

**Kavramlar:** Stigler-Luckock defteri; rekabet penceresi ve Luckock hacmi VL; Walrasian fiyat/hacim (xW, VW); MM geliş oranı ρ ve kritik eşik ρc=VW; fixation/donma ve rastgele limit M∞; pozitif yineleme; invariant law; rank-based Markov ailesi; tick-alt-sınırı.

**Ölçülebilir konstrüktlar (aday; tümünün operasyonel tanımı önceden bildirilmelidir):** etkin spread ve derinlik-ağırlıklı kotasyon aralığı (pencere vekili); en iyi bid/ask'ta iki-taraflı kotasyon yenileme yoğunluğu (MM vekili); arka plan karşılayan akış oranı (VW vekili — doğrudan gözlenemez, vekil hatası açık); fiyat dwell-time / mid-varyans (donma vekili); spread×doluluk olasılığı (kâr vekili); iptal oranı ve akış clustering'i (model-dışı kontrol değişkenleri).

**Yanlışlanabilir aday sorular (tümü OPEN / NOT TESTED):**
- **PSW-H1 (MM yoğunluğu–spread):** Modern kripto defterlerinde en iyi kotasyonlarda iki-taraflı yenileme yoğunluğunun arka plan akışına oranı arttıkça etkin spread/pencere vekili daralır. Yanlışlama: kontrollerden sonra ilişki yok veya ters; monotonluk yok. ρc=VW'nin nicel transferi İDDİA EDİLMEZ (VW gözlenemez; ayrık tick A6'yı bozar).
- **PSW-H2 (yenileme–donma/pinning):** Kalın iki-taraflı duvarlarda fiyat dwell-time'ı uzar, mid-varyans düşer. Alternatifler: tick kısıtı, düşük-volatilite rejimi, spoof-benzeri duvarlar, bayat feed, borsa parçalılığı. Yanlışlama: akış-eşleştirilmiş null'dan ayrışmayan dwell dağılımı. Nedensellik iddia edilmez.
- **PSW-H3 (öz-düzenleme):** MM kotasyon yoğunluğu spread×doluluk (kâr vekili) ile artar, pencere daralınca azalır. Yanlışlama: kontrollerden sonra kâr vekiline duyarsızlık. Yazarların beklentisi hipotez olarak alınır, kanıt sayılmaz.

**Kontroller/alternatifler:** modelde iptal YOK — gerçek defterlerde iptal baskın; Poisson bağımsızlık yerine clustering/Hawkes-tipi akış; birim boyut yerine heterojen boyut; fiyat-bağımsız geliş yerine fiyata-göreli yerleşim; rejim kayması; survivorship; çoklu-test düzeltmesi; örneklem-içi/DIŞI ayrımı; leakage-güvenli kronolojik doğrulama; önceden bildirilmiş cutoff/lookback/hedef ufuk. Eşik optimizasyonu YOK. ρ>VW rejiminde "daha çok MM daha iyi" okuması REDDEDİLİR (fiyat Walrasian olmayan düzeyde donar).
**Veri ihtiyacı:** olay-düzeyi L2/L3 defter verisi (order ID, ekle/iptal/eşleşme, aggressor tarafı) — hak-kapılı; tarihsel indirme HOLD (WF-MR-002). Bu görevde hiçbir veri indirilmedi.
**Test edilemeyen:** VW'nin doğrudan ölçümü; ρc=VW'nin ampirik kalibrasyonu; ayrık tick'li piyasada Thm 4 fixation; invariant law varlığı (matematiksel açık problem). **Durum:** Kabul; hipotezler OPEN.

## Role C — Mekanik Red-Team Kontrolü (aynı oturum — bağımsız DEĞİL)

| Madde | Sonuç | İncelenen kanıt / sınır |
|---|---|---|
| Kimlik, sürüm, hash | PASS | v1 damgası; blob 4a1cdb60…, 193214 bayt, 14 sayfa; yazar/kurum doğrulandı |
| Başlık provenance farkı | PASS | v1 başlık arşivde; v2 başlık+yorum abs sayfasından birinci elden; okunan sürüm kullanıldı |
| Stigler/Luckock yazar değil | PASS | Özet ve Sec 1.2: önceki mucitler; dosya adında yok; haritada İ olarak işaretli |
| Kapsam tamlığı | PASS | 1–3 + 20 kaynakça kaydı sayıldı; SI yok; 14/14 sayfa metni |
| Sayı izlenebilirliği | PASS (sınırlı) | 0.218/0.782/0.5/0.782 basılı metinden; şekiller dijitleştirilmedi; simülasyon kodu yok |
| Teori ≠ ampirik kanıt | PASS | Gerçek veri yok; üç-fonksiyon tablosunda kanıt tavanı model-içi olarak sınırlandı |
| Koşullu sonuçlar | PASS (kayıt) | J(VL) invariant law varlığı açık problem; Prop 1 [Swa16]'ya, liminf/limsup [KY16]'ya dayanır — dış çapraz kontrol etiketi |
| Ayrık fiyat dışlaması | PASS (kayıt) | A6 ayrık modelleri dışlar (p10); tick alt sınırı Sec 3.4'te; mekanik transfer yasaklandı |
| ρ>VW aşırı-iddia riski | PASS | Donma rastgele ve Walrasian-dışı; "MM her zaman iyidir" okuması reddedildi |
| Artefakt kaydı | PASS | Yazım hataları, p5 λ+ çelişkisi, (1.2) işareti, Φ aralığı, "market orders" sürçmesi — düzeltilmedi, not edildi |
| Modern kriptoya transfer | NOT TESTED | Veri yok, hak yok, HOLD; hipotezler OPEN |
| Bağımsızlık | FAIL (tasarım gereği) | Aynı oturum mekanik kontrolü; bağımsız doğrulama İDDİA EDİLMEZ |

**Kapsam:** yalnız bu PDF, arxiv.org abs metadata ve repo kayıtları. **Reviewer sınırı:** tek model/oturum.

## Orchestrator Uzlaştırması

- **Kabul edilen (model sınırı içinde):** MM eklemenin pencereyi daraltması; ρc=VW'de kapanma (sürekli model); ρ≥VW'de a.s. fixation ve destek karakterizasyonu (Thm 4, A6 altında); ρ=VW'de Walrasian limit; uniform model simülasyon değerleri; Luckock denkleminin λ±−ρ genellemesi (Thm 3); açık problem ve ayrık-fiyat sınırlarının dürüst kaydı.
- **Yalnız hipotez:** PSW-H1/H2/H3; öz-düzenleme beklentisi (rate≈VW); limit durumda tüm işlemin MM'den geçmesi; donma→pinning analojisi; rank-based SOC ailesinden kritiklik transferi ([FS15] konjektürü).
- **Reddedilen/yükseltilmeyen:** ρc=VW'nin gerçek piyasaya mekanik kalibrasyonu; model sonuçlarının ampirik kanıt sayılması; "MM oranı arttıkça piyasa her zaman iyileşir" (ρ>VW'de Walrasian-dışı rastgele donma); ayrık tick'li kripto defterine Thm 4'ün doğrudan uygulanması; VW'nin gözlenebilir sayılması; [Swa16]/[KY16] sonuçlarının bu oturumda doğrulanmış sayılması.
- **Çözülmemiş:** J(VL) üzerinde invariant law varlığı (kaynakta açık problem); [FS15] konjektürünün Stigler-Luckock'a taşınması; öz-düzenlemenin ampirik geçerliliği; p5 λ+(x)=1 vs caption λ+(x)=x çelişkisinin yazar tarafında doğrulanması (bizde caption+bağlam esas alındı, artefakt notu).
- **Sonraki adım:** AGENT_KNOWLEDGE_PACKET_078; ardından §5 kaynak 6: 1508.06586 v1 (review 071, Gonçalves quantum neural networks; finans odaklı okuma). 064/065 retrofit kuyrukta (spec §2, sessiz bırakılmadı).
- **Kabul durumu:** ROLE_PROMPTS yedi zorunlu içerik karşılandı; review kabul.

## Kanıt ve Eylem Sınırı

Açık beyan: OHLCV analizi YAPILMADI; sinyal/eşik optimizasyonu YAPILMADI; işlem YAPILMADI; OKX CryptoScalp Pro'da değişiklik YAPILMADI; MomentumRadarCollector ve QuANN_Forecast'a dokunulmadı. Tarihsel veri indirme HOLD'u (WF-MR-002) ihlal edilmedi — hiçbir piyasa verisi indirilmedi. Hiçbir hipotez yükseltilmedi; hiçbir kohort, eşik, ufuk veya işlem kuralı doğrulanmadı. Kanıt tavanı: model-içi teoremler (bir kısmı koşullu) + model simülasyonu; gerçek piyasa gözlemi sıfır; modern kripto uygulaması OPEN / NOT TESTED.
