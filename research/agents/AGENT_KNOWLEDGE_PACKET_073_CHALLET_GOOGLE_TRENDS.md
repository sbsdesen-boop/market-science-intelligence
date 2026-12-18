# Agent Knowledge Packet 073 — Challet & Bel Hadj Ayed (2014): Google Trends vs Price Returns

**Source:** Damien Challet, Ahmed Bel Hadj Ayed, *Do Google Trend data contain more predictability than price returns?*, arXiv:1403.1715v1 (7 Mart 2014).
**Archive:** `research/book_archives/1403.1715.pdf`
**Git blob SHA-1:** belirtilmedi (arsiv PDF'i acilmadi)
**Review:** `PARTIAL_REVIEW_065_CHALLET_GOOGLE_TRENDS.md`

## Provenance
**KISMİ OKUMA.** arXiv HTML'den abstract, §2 giriş, 8 adımlı prosedür, §2.3, §2.4, §2.5 (kısmen), §2.8 + Table 2, §3 (kısmen) okundu.

**OKUNMADI:** §1, §2.1, §2.2, §2.6, §2.7, tüm şekiller, kaynakça. Bu yüzden **model mimarisi, kalibrasyon, parametre ve dönem seçimi hakkında bu packet'tan hiçbir iddia çıkarılamaz.**

**Provenance sınırı:** arşivdeki PDF açılmadı; arXiv HTML okundu, sürüm eşdeğerliği doğrulanmadı.

## Concepts and Candidate Mappings
- **Doğru soru artımsal değerdir.** "GT öngörüyor mu" değil, "GT fiyatın zaten taşıdığı bilgiye bir şey ekliyor mu". Aynı non-lineer sistem, üç girdi seti.
- **Table 2 (2bps işlem maliyeti, haftalık):** GT+returns 17.1 bps / IR 0.92 / t 2.73; returns 16.9 / 0.92 / 2.72; GT 18.3 / 0.99 / 2.93. **Wilcoxon p=0.72.**
- **Nuans:** GT-only en yüksek skoru aldı. Tablo "GT kötü" demiyor, **ayırt edilebilir fark yok** diyor. t≈2.7-2.9 nominal anlamlı — sıfır edge değil.
- **Evren:** S&P 100 bileşenleri. Çok varlık gerekçesi CLT: varlık başına küçük edge daha hızlı görünür olur.
- **Yanlılık kataloğu — asıl değer:** kelime seçimi en büyük suç; **Google Sets geçmişe gelecek bilgisi sızdırır** (2014'te sorulup 2004'te backtest yapılamaz, wayback yok); GT 6 Ağustos 2008 öncesi güvenilmez ve sürekli revize; 2012'de veri tipi değişti; araç yanlılığı (backtest döneminde mevcut olmayan hesaplama gücü).
- **Sekiz adımlı prosedür:** strateji, dönem, varlık, kelime, veri, ölçek, parametre, karşılaştırma — her adım ayrı serbestlik derecesi.

## CHA-01 .. CHA-07 — OPEN / NOT TESTED
Review §4. Okunan bölümlerle sınırlı; hiçbiri bizim verimizde test edilmedi.

- **CHA-01:** GT geçmiş getiriye artımsal öngörü katmıyor (S&P100, haftalık, tek indirme).
- **CHA-02:** üç tahminci ~17-18 bps/hafta, t≈2.7-2.9 — model detayları OKUNMADI.
- **CHA-03:** kelime seçimi en büyük aşırı-uydurma kaynağı; nicel ölçüm yok.
- **CHA-04:** Google Sets geçmişe gelecek bilgisi sızdırır — yapısal argüman.
- **CHA-05:** GT 2008-08-06 öncesi güvenilmez, sürekli revize — bağımsız doğrulanmadı.
- **CHA-06:** çok varlık CLT ile edge'i daha hızlı görünür kılar.
- **CHA-07:** araç yanlılığı backtest'i şişirir; nicel ölçüm yok.

## Evidence and Action Boundary
Piyasa verisi analizi yapılmadı. Hipotez terfi ettirilmedi. Motor 1 kohortlarında ve Motor 2 olasılık hesabında bu kaynağa dayanan değişiklik yetkilendirilmedi.

**Kabul edilmeyen:** bu makalenin "dikkat verisi işe yaramaz" dediği — dediği şey **fiyata artımsal katkısı yok**. İkisi aynı değil. Okunmayan bölümlerden herhangi bir yöntem iddiası çıkarmak. Arşiv PDF'inin okunduğu.

## Scientific Audit Addendum — 2026-12-19

### Agent-safe interpretation
- CHA-03/04/07 bizim Packet 050 post-hoc yasağımızın **dış kanıtı**. Özellik veya eşik seçimini sonuç görüldükten sonra yapmak aynı sızıntı sınıfına giriyor. Google Sets örneği bunun somut hali: araç geleceği geçmişe taşıyor.
- CHA-01 Motor 2 için doğrudan uyarı: OBI'nin yanına **ham dikkat hacmi** eklemek beklenen faydayı vermeyebilir. Ama bu, sosyal verinin tüm biçimleri için geçerli değil.
- **Garcia (PACKET_072) ile birlikte:** Garcia'da arama hacmi eşik altındaydı, işe yarayan **polarizasyon**du. Sentez hipotezi: ham dikkat hacmi ≈ fiyat bilgisi; **görüş yapısı** farklı boyut olabilir. Bu ayrım iki çalışmanın hiçbirinde doğrudan test edilmedi.
- CHA-06 bizim 1300 çiftlik evrenimizin gerekçesiyle uyumlu — ama bu, kohort lift'lerimizin geçerli olduğunu göstermez.
- Kısmi okuma bir eksikliktir, gizlenmez. Model detayları bilinmiyor; bu packet bir yöntem referansı olarak KULLANILAMAZ.

### Evidence labels
- **Verified:** Table 2 değerleri ve 2bps maliyet okunan metinde yazılı; Wilcoxon p=0.72; S&P100 evreni; indirme tarihi 2013-04-21; ~6 ay kalibrasyon penceresi.
- **Source claim, not independently verified:** GT'nin 2008 öncesi güvenilirliği (Wikipedia atfı); araç yanlılığının büyüklüğü; kelime seçiminin nicel etkisi.
- **Not read, cannot claim:** model mimarisi, kalibrasyon yöntemi, parametre/dönem seçimi, şekil içerikleri.
- **Hypothesis:** CHA-01..07'nin kripto ve farklı ufuklara taşınabilirliği; ham hacim ile görüş yapısı ayrımı.
- **Not established:** bizim verimizde herhangi bir lift veya eşik.

### Test contract (prospective only)
CHA-01 bizim verimizde test edilemez — sosyal veri hakkı yok; "veri yok" olarak kayda geçer. CHA-03/04/07 bir **disiplin kontrolü** olarak uygulanır: her özellik ve eşik seçim sonuç görülmeden dondurulur; seçim araçlarının (kelime listesi, filtre, kohort tanımı) hangi tarihte belirlendiği kayda geçer; sonuç sonrası değişiklik yasak. CHA-06 için evren genişliği ve kohort n'i birlikte raporlanır. Tam metin okunmadan bu packet'tan yöntem iddiası çıkarılmaz; okunursa review güncellenir ve kapsam alanı düzeltilir. Kronolojik walk-forward, dokunulmamış holdout, referans sınıfı (base rate) zorunlu. Bu packet geçmiş kripto verisi, backtest veya bot entegrasyonu yetkilendirmez.