# Agent Knowledge Packet 078 — Peržina & Swart: How Many Market Makers Does a Market Need?

**Source:** Vít Peržina, Jan M. Swart, *How many market makers does a market need?*, arXiv:1612.00981v1 [q-fin.MF], 3 Dec 2016 (PDF içi tarih 6 Aralık 2016).
**Archive:** `research/book_archives/1612.00981.pdf`
**Git blob SHA-1:** `4a1cdb605b75d77c590b13a2d0de98e52c3baa1d`
**Review:** `FULLTEXT_REVIEW_070_PERZINA_SWART_MARKET_MAKERS.md`

## Provenance
Teorik matematiksel finans (q-fin.MF), arXiv v1, tam metin okundu (14/14 sayfa; Bölüm 1–3 + 20 kaynakça kaydı; SI yok). Gerçek piyasa verisi YOK: teoremler + modelin kendi simülasyonu — TEORİK kaynak. Başlık provenance notu: okunan v1 başlığı "How many market makers does a market need?"; güncel metadata v2 (25 Haz 2018, "Changed the title") başlığı "How much market making does a market need?" — okunan sürümün başlığı kullanılır. Stigler (1964) ve Luckock (2003) ortak yazar DEĞİL, atıf yapılan önceki mucitlerdir. Kapsam sınırları review'den: şekiller caption/gövde üzerinden okundu, dijitleştirilmedi; simülasyon kodu/parametreleri makalede yok; [Swa16], [KY16], [Luc03], [FS15] bu oturumda okunmadı — dış çapraz kontrol. Hak: arXiv nonexclusive-distrib 1.0 (abs sayfası); PDF içi lisans metni yok.

## Concepts and Candidate Mappings
- **Stigler-Luckock modeli:** birim boyutlu Poisson limit emirleri, sabit talep/arz λ±, iptal YOK; defteri kesen emirler market emrine dönüşür; model en az dört kez bağımsız yeniden icat edildi.
- **Rekabet penceresi:** MM'siz modelde bid/ask Walrasian fiyat xW'de oturmaz; (x−,x+) penceresinde dalgalanır, Luckock hacmi VL > VW. Uniform model: x−≈0.218, x+≈0.782, VL≈0.782 vs VW=0.5 (10.000 trader simülasyonu).
- **MM genişletmesi:** oran ρ ile gelen MM güncel bid+ask'a birer emir koyar. ρ↑VW ile pencere daralır; ρc=VW'de kapanır (simülasyonda ρc=0.5); Thm 3 Luckock denklemini λ±−ρ ile geneller.
- **Fixation (Thm 4):** ρ≥VW'de bid/ask ortak rastgele limite a.s. yakınsar; destek {λ−∨λ+≤ρ}; ρ=VW ⇒ Walrasian; ρ>VW ⇒ genel olarak Walrasian-DIŞI rastgele donma, bazı MM emirleri hiç eşleşmez. "Daha çok MM her zaman daha iyi" DEĞİL.
- **Ayrık fiyat sınırı:** (A6) kesin monotonluk ayrık tick'li modelleri dışlar → Thm 4 onlara uygulanmaz; tick boyutu pencereye alt sınır koyar (yazar sonucu).
- **Aday market eşlemeleri:** MM kotasyon-yenileme yoğunluğu ↔ spread/pencere vekili; kalın iki-taraflı duvar ↔ dwell-time/pinning; spread×doluluk ↔ öz-düzenleyen MM girişi.
- **Tehlike:** ρc=VW'yi ampirik kalibre edilmiş sabit sanmak; VW doğrudan gözlenemez; gerçek defterlerde iptal baskın, akış clustering'li, boyutlar heterojen; ρ>VW donmasını "iyi likidite" diye okumak.

## PSW-H1 & PSW-H2 & PSW-H3 — OPEN / NOT TESTED
(See Review 070.) H1: MM-yenileme/arka-plan-akış oranı arttıkça etkin spread daralır (nicel ρc transferi iddia edilmez). H2: kalın iki-taraflı duvarlarda dwell-time uzar, mid-varyans düşer (alternatifler: tick kısıtı, düşük-vol rejimi, spoof-benzeri duvar, bayat feed). H3: MM yoğunluğu kâr vekiline (spread×doluluk) duyarlıdır — öz-düzenleme. Tümünü test etmek olay-düzeyi L2/L3 defter verisi gerektirir; hak-kapılı; tarihsel indirme HOLD (WF-MR-002).

## Evidence and Action Boundary
No market data analysis. No hypothesis promoted. OHLCV analizi, eşik optimizasyonu, işlem, OKX değişikliği YOK. Kanıt tavanı: model-içi teoremler (J(VL) invariant law varlığı kaynakta AÇIK PROBLEM; Prop 1 [Swa16]'ya, liminf/limsup [KY16]'ya dayanır) + model simülasyonu; gerçek piyasa gözlemi sıfır.

## Scientific Audit Addendum — 2026-12-20

### Agent-safe interpretation
- Tüm nicel değerler (0.218 / 0.782 / 0.5 / 0.782) uniform MODEL simülasyonunun özellikleridir; hiçbir gerçek piyasadan ölçüm değildir.
- ρc=VW kritik oranı sürekli fiyatlı modelde kesin sonuçtur; yazarlar ayrık fiyatları Thm 4 dışında tutar ve tick alt sınırını kendileri belirtir. Kripto defterleri tick'lidir — mekanik transfer yasak.
- ρ>VW rejiminde fiyat Walrasian olmayan rastgele bir düzeyde donar; bu, likidite bolluğunun fiyatı "doğru" değere taşıdığı anlamına GELMEZ.
- Öz-düzenleme (MM giriş oranı ≈ VW, çünkü kâr pencere genişliğiyle orantılı) yazarların açık BEKLENTİSİDİR; test edilmiş sonuç değildir. Limit durumda tüm işlemin MM'den geçmesi de aynı statüdedir.
- Kaynak artefaktları review'de kayıtlı: "Luckcock"/"Stiger-Luckock" yazımları; p5 gövde λ+(x)=1 vs Fig 1 caption λ+(x)=x; (1.2) dλ+ işaret çelişkisi; Φ tanım aralığı; Sec 3.1 "market orders" sürçmesi. Düzeltilmedi, olgu olarak taşınmadı.
- Model iptalsizdir ve geliş oranları fiyattan bağımsızdır; yazarlar geçerliliği orta zaman ölçeğiyle (~dakika) sınırlar. Uzun-vade kripto rejimlerine doğrudan genelleme yapılmaz.

### Evidence labels
- **Verified (kaynak-içi):** model tanımları; Thm 3 (ispatlı); Thm 4 + Lemma 5–8 (A2/A4/A6 altında ispatlı); rapor edilen simülasyon davranışı (şekiller dijitleştirilmedi).
- **Source claim (dış, yeniden doğrulanmadı):** [Swa16] yineleme kriteri, [KY16] liminf/limsup teoremleri, Luckock'un özgün formülleri, [FS15] konjektürü.
- **Hypothesis:** PSW-H1/H2/H3; öz-düzenleyen MM girişi; donma→pinning analojisi; her kripto transferi.
- **Not established:** gerçek piyasada spread–MM-oranı yasası; pinning nedenselliği; ρc=VW kalibrasyonu; ayrık tick'li fixation; VW'nin gözlenebilirliği.

### Test contract (prospective only)
Olay-düzeyi L2/L3 defter verisi gerektirir (order ID; ekle/iptal/eşleşme; aggressor tarafı). Borsa, enstrüman, saat, spread/derinlik tanımları, MM-yenileme vekili, lookback, hedef ufuk ve metrikler ÖNCEDEN bildirilir; uyum yalnız eğitim verisinde; her özellik yalnız zaten gözlenmiş olaylardan hesaplanır; kronolojik walk-forward + dokunulmamış holdout; basit baz çizgiler (tick-kısıtlı null, akış-eşleştirilmiş surrogate, düşük-vol rejimi); iptal, clustering, boyut heterojenliği, borsa parçalılığı ve rejim ayrımları kontrol edilir; gecikme/ücret/slippage işlemle ilgiliyse eklenir; belirsizlik ve çoklu-test düzeltmesi raporlanır. ρc=VW veya uniform-model sabitleri mekanik TAŞINMAZ. Bu packet hiçbir tarihsel kripto indirmesi, backtest veya bot entegrasyonuna izin vermez.
