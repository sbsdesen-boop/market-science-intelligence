# Agent Knowledge Packet 065 — Otto H. Kahn (1917): The New York Stock Exchange and Public Opinion

**Source:** Otto H. Kahn (1867–1934), *The New York Stock Exchange and Public Opinion*. 24 Ocak 1917, New York — Association of Stock Exchange Brokers yıllık yemek konuşması; New York Stock Exchange tarafından yayımlanmıştır.
**Archive:** `research/book_archives/pg29379-images.html`
**Git blob SHA-1:** `67f801c9e0a19c33965deae799e7e4ea01fdfa34` (review başlığından alındı)
**Review:** `FULLTEXT_REVIEW_001_KAHN_1917.md` (17436 bayt)

## Provenance
Birincil tarihsel söylem kaydı; bağımsız ampirik çalışma değil. HTML gövdesi Project Gutenberg boilerplate/lisans bölümlerinden ayrıştırılarak tam metin incelendi.

**Kapsam sınırı:** Tam metin okundu; iddia kodlaması ilk tur tamamlandı, satır satır ikinci geçiş değil. Kaynak iddiaları bağımsız tarihsel/ampirik kaynaklarla çapraz kontrol edilmedi. Konuşmada veri, karşılaştırma grubu veya istatistiksel test yoktur.

**Çıkar çatışması:** Konuşmacı, savunduğu kurumla doğrudan ilişkili bir finansçıdır; metin NYSE tarafından yayımlanmıştır. Bu, tüm olumlu iddiaların kanıt ağırlığını sınırlar.

**İlgili karşılaştırma packet'ları (tekrarlanmaz, referans):** `AGENT_KNOWLEDGE_PACKET_002_v0.1.md`, `AGENT_KNOWLEDGE_PACKET_003_v0.1.md`. Bu packet tek kaynağın kendi detayını taşır; karşılaştırma sonuçlarını tekrarlamaz.

## Concepts and Candidate Mappings
Kaynak on ana sav (K01–K10) içerir. Bunlar **kaynak iddiasıdır**, doğrulanmış bulgu değil. Kanıt etiketleri review'dan aynen korunmuştur (U: ölçüm yok / T: teorik makul / H: hipotez / N: normatif).

- **K01 — Kurum vs. aktör ayrımı (U):** Şikâyetlerin çoğu borsa örgütü dışındaki kullanıcılardan doğar. Aktarım: platform kaynaklı mikro-yapı kusuru ile kullanıcı kaynaklı manipülasyon ayrı etiketlenmeli. Sınır: borsanın listeleme/gözetim/yürütme tasarımı üzerinden dolaylı sorumluluğunu dışlamaz.
- **K02 — İşlem görünürlüğü denetim mekanizmasıdır (T/H):** Her işlem ticker ve günlük çizelgede kamuya duyurulur. İki yönlü aktarım: (A) görünürlük bilgi asimetrisini ve fiyat etkisini azaltabilir; (B) aynı görünürlük eşzamanlı tepkiyi, momentumu ve volatiliteyi artırabilir. İki yön birlikte test edilmeden tek yönlü sonuç çıkarılamaz.
- **K03 — Kısa satış dengeleyicidir (T/H):** Aşırı iyimserliği frenler, panikte likidite sağlar. Karşı sav: kaldıraç/teminat kısıtı altında düşüşü hızlandırabilir; short squeeze yukarı hareketi büyütebilir. Aktarım: perpetual short ile spot short aynı mekanizma değil; funding, OI, likidasyon, derinlik ayrı değişken.
- **K04 — Manipülatif satış ve söylenti yapay fiyat üretir (H):** Karşı hipotez: sosyal içerik fiyatı takip ediyor olabilir (ters nedensellik). Aktarım: içerik zaman damgası ile fiyat hareketinin önceliği kesin ayrılmalı.
- **K05 — Büyük oyuncular tek başına yön veremez (U):** Eleştiri: katılımcı sayısı etkinin eşit dağıldığını göstermez; az sayıda yapıcı/whale düşük derinlikte orantısız etki yapabilir. Aktarım: etkiyi katılımcı sayısıyla değil, likiditeye normalize konsantrasyonla ölç.
- **K06 — Spekülatör ile kumarbaz farklıdır (N/U):** Operasyonel tanım ve ölçüm yok. Ahlaki etiket yerine önceden tanımlı davranışsal değişkenler (risk taşıma, ufuk, pozisyon büyüklüğü, risk kontrolü) kullanılmalı.
- **K07 — Aşırı kaldıraç kırılganlık üretir (T/H):** Aktarım: kaldıraç/OI/funding/likidasyon eşiği zincirleme satış riskini artırabilir; erken uyarı iddiası ancak kontrol sonrası ilave katkı varsa kabul edilir.
- **K08 — Tam açıklama risk değerlendirmesini sağlar (T/H):** Aktarım: token arz takvimi, unlock, rezerv/teminat, yönetişim açıklığı. Whitepaper varlığı tek başına açıklık göstergesi sayılmaz.
- **K09 — Piyasa kurumu kamu işlevi görür, hesap verebilir olmalı (T, normatif):** Aktarım: CEX, DEX, saklama, stablecoin ihraççısı farklı risk yüzeyleri taşır; tek "borsa riski" etiketi yetersiz.
- **K10 — Kamuoyu teması yanlış algıyı azaltır (H):** Aktarım: resmî iletişim belirsizlikte bilgi yayılımını etkileyebilir; pazarlama propagandası da olabilir. Duygu göstergesinin yönü tek başına nedensel sayılmaz.

**Kaynağın kendi iç gerilimleri (review §3):** kendi kendini denetim iddiası vs. kurumsal çıkar; şeffaflık güven yaratır vs. kalabalığı eşzamanlılaştırır; meşru short ile manipülatif satış ayrımının gerçek zamanda gözlenememesi; katılımcı sayısı vs. marjinal fiyat etkisi; bireysel sorumluluk vs. aracı koruma görevi.

## KAH-M01 … KAH-M05 — OPEN / NOT TESTED
Review §4'teki beş ölçüm fikri. Hiçbiri test edilmedi; hiçbiri sinyal, eşik veya işlem kuralı doğrulamaz.

- **KAH-M01 — Görünürlük ile fiyat etkisi ayrıştırması (H):** trade reporting gecikmesi ve kapsamı; spread, depth, signed/absolute flow, impact coefficient. İki yön (asimetri azaltma vs. eşzamanlılık artırma) ayrı test edilir.
- **KAH-M02 — Söylenti doğrulama açığı (H):** içerik hacmi, kaynak doğrulanabilirliği, ilk paylaşım zamanı, yayılma hızı. Yalnızca fiyat öncesi içerik öncü sayılır; bot/tekrar filtrelenir.
- **KAH-M03 — Etkin konsantrasyon (H):** emir büyüklüğü dağılımı, venue yoğunlaşması, derinlik, yön konsantrasyonu. Hacim ve volatilite kontrolü sonrası ilave katkı aranır.
- **KAH-M04 — Kısa pozisyonun rejime bağlı çift yönlü etkisi (H):** OI, funding, basis, likidasyon yoğunluğu, spot/perp ayrımı. Rejim ayrı modelleri; squeeze ile cascade ayrılır.
- **KAH-M05 — Açıklama kalitesi ile kırılganlık (H):** arz takvimi, unlock, dağıtım, rezerv, yönetişim. Kaynak kalitesi ve güncelliği ayrıca doğrulanır.

## Evidence and Action Boundary
Piyasa verisi analizi yapılmadı. Hipotez terfi ettirilmedi. Bu packet hiçbir kripto sinyalini, eşik değerini veya işlem kuralını doğrulamaz (review §6, "Kabul edilmeyen sonuç"). Motor 1 kohort tanımlarında ve Motor 2 olasılık hesabında bu kaynağa dayanan hiçbir değişiklik yetkilendirilmemiştir.

## Scientific Audit Addendum — 2026-12-18

### Agent-safe interpretation
- Doğrulanmış olan tek şey: konuşmanın 24 Ocak 1917'de yapıldığı, NYSE tarafından yayımlandığı ve Kahn'ın bu iddiaları ileri sürdüğü. İddiaların doğruluğu doğrulanmış değildir.
- Konuşma bir mekanizma hipotez kataloğudur, ölçüm raporu değil. Kanıt etiketleri (U/T/H/N) review'dan aynen alınmıştır, yükseltilmemiştir.
- K02 ve K03 çift yönlüdür. Tek yönü alıp "kaynak şunu gösteriyor" demek kaynağın kendi gerilimini silmek olur.
- K05'te katılımcı sayısı ile marjinal fiyat etkisi farklı niceliklerdir; birbirinin yerine kullanılamaz.

### Evidence labels
- **Verified:** konuşmanın tarihi, yayımcısı, konuşmacının kimliği ve metinde geçen on savın varlığı.
- **Source claim, not independently verified:** NYSE raporlamasının üstünlüğü; kısa satışın panikte destek sağladığı; büyük oyuncuların akımı kontrol edemediği; şikâyetlerin çoğunlukla dış aktörlerden geldiği.
- **Hypothesis:** KAH-M01…M05. Görünürlük, bilgi kalitesi, akış, konsantrasyon, kısa pozisyon ve kaldıraç etkileşimleri kısa ufuklu fiyat etkisi/jump riskini açıklayabilir.
- **Not established:** yön tahmini, öncü sinyal, eşik, nedensellik, kripto genellemesi, rejimler arası taşınabilirlik.

### Test contract (prospective only)
Her KAH-M hipotezi için: venue, enstrüman, saat, ölçüm penceresi, ufuk ve metrik önceden yazılır; eşikler yalnızca eğitim verisinde belirlenir; her özellik yalnızca o ana kadar gözlenmiş olaylardan hesaplanır; kronolojik walk-forward ve dokunulmamış holdout kullanılır; basit baseline'larla karşılaştırılır; latency, fee, slippage, rejim/venue ayrımları ve belirsizlik raporlanır. Referans sınıfı (base rate) her kohort için kayda geçer. K02/K03 için iki yön de ayrı hipotez olarak önceden kaydedilir; sonradan yön seçmek yasaktır. 1917 NYSE kurumsal koşulları kripto mikro-yapısına mekanik aktarılmaz. Bu packet geçmiş kripto verisi, backtest veya bot entegrasyonu yetkilendirmez.