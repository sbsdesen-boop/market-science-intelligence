# PARTIAL_REVIEW_073 — Thomson (1922), The Outline of Science, Vol. 1 (of 4)

> **KISMI OKUMA** — Tam metin çıkarıldı ve yapısal olarak tarandı; önsöz, giriş, içindekiler ve hedefli bölümler/pasajlar derin okundu. Satır satır tam okuma DEĞİLDİR. Kapsam aşağıda açıkça sınırlandırılmıştır.

**İnceleme tarihi:** 2026-12-20 (UTC erişim: 2026-12-19T19:44Z; yerel Asia/Shanghai 2026-12-20)
**Eser:** J. Arthur Thomson (editör; "Regius Professor of Natural History" unvanı başlık sayfasında), *The Outline of Science: A Plain Story Simply Told*, Vol. 1 (of 4). New York & London: G. P. Putnam's Sons, Knickerbocker Press. Basılı künye: Copyright 1922; First Printing April 1922, on ikinci baskı May 1924. Dört ciltlik setin YALNIZ 1. cildi arşivde; cilt 2-4 yok (kapsam sınırı).
**Arşiv dosyası:** `research/book_archives/pg20417-images.html` (840438 bayt)
**Git blob SHA-1:** `2f35e5238c1847bae153fc04b0fd4bd5f9edc1c0` (git ls-tree HEAD == git hash-object; doğrulandı)
**PG kimliği:** eBook #20417; Release date: January 22, 2007; Language: English; PG lisans başlığı dosyada.
**Okunan kaynak / extraction_method:** Gutenberg HTML metin katmanı. Python stdlib `html.parser` ile tag temizleme; utf-8 (latin-1 fallback gerekmedi). Çıktı: 662591 karakter, 110968 kelime, 13020 satır. Sayfa-proxy (3000 karakter blok): 221 blok, medyan 505 kelime, min 386; <200 kelimelik blok 0. Başlık/yazar görünür, cümleler okunabilir — çıkarma kalite kapısı PASS. Fotoğraflar/şekiller (40'ı renkli deniyor) görsel incelenmedi; yalnız caption/metin.
**Hak durumu:** PG başlığı: ABD'de kamu malı; ABD dışı yerel hukuk kontrolü kullanıcıda. 1922 Putnam telifi basılı artefakt; 1929 öncesi ABD yayını kamu malı. Dış veri indirilmedi.
**Kapsam (KISMI — çıkarılmış metin satır aralıkları):** Introductory Note (50-135); Contents (146-240: 8 bölüm listesi); Introduction (1406-1545, Thomson imzalı); Ch I "The Romance of the Heavens" açılışı (1546-1575) + yıldız ölümü/nova/Algol pasajı (2860-2930); Ch I bibliyografya örneği (3320-3345); Ch VII "The Dawn of Mind" açılışı (9157-9230: iki uç, Whitman güvercin deneyi, instinct caution) + "A Useful Law" Lloyd Morgan kanonu (9285-9330); Ch VIII "Foundations of the Universe" açılışı (10550-10600) + "Matter, Ether, and Einstein" (12378-12445: Michelson-Morley, Jeans, Einstein). Ch II-VI gövdeleri, Ch I/VII/VIII'in kalanı satır satır okunmadı. Finans taraması (market/price/money/insurance/probability/speculat grep): piyasa/finans içeriği YOK; eşleşmeler astronomik "speculation", metaforik "price paid for a body", bibliyografya yazar adı "Price" ve olasılık sözcüğünün gündelik kullanımı.
**Yöntem:** Tek asistan oturumunda manuel Role A/B/C. Role C MEKANİK KONTROLDÜR; bağımsız değerlendirme iddia edilmez (ROLE_PROMPTS).

## Üç-Fonksiyon Değerlendirme Tablosu (ROLE_PROMPTS)

| Fonksiyon | Desteklenen | Desteklenmeyen | Kanıt tavanı | Test durumu | İncelenen referans |
|---|---|---|---|---|---|
| 1. Doğrudan alan kanıtı (piyasa/finans) | NOT SUPPORTED. Piyasa, fiyat, hacim, likidite, finansal kurum veya katılımcı mekanizması içeriği yok (grep + okunan pasajlar). | Kitap bir popüler bilim panoraması (astronomi, evrim, davranış, atom fiziği). Finansal veri, gözlem veya iddia içermiyor. | Yok (alan kanıtı için) | NOT TESTED; aktarım YOK | Contents; finans grep; okunan tüm pasajlar |
| 2. Bilimsel yöntem ve kavramsal çerçeve | 1922 ikincel/popüler anlatım olarak GÜÇLÜ yöntem örnekleri: spekülasyon sınırı ("declines to speculate where there are no facts to guide him", Ch I); null sonuç + yardımcı hipotez + teori terkî (Michelson-Morley 1887, ether, Einstein, Ch VIII); davranıştan zihin çıkarımında tutumluluk kanonu (Lloyd Morgan, Ch VII); antropomorfizm vs otomat iki-uç uyarısı (Ch VII); rutin-bozulunca instinct başarısızlığı (Whitman güvercin, Ch VII); ölçüm aletinin yorumu değiştirmesi (Algol selenium-cell, Ch I); olay-zamanı vs gözlem-zamanı (nova ışık-yol gecikmesi, Ch I); evrensel tarihsellik çerçevesi ("present is the child of the past", Introduction). | Birincil araştırma değil; 1922 panoraması. Maddi bilim iddialarının bir kısmı aşıldı/gelişti (ether'ın kendisi kitapta terk ediliyor; yıldız yaşları, nebular teori, Mars kanalları tartışması dönemin verisi). "Psychical research open-minded ile tanınmalı" ve "New Psychology"/psikoanaliz övgüsü dönemin iddiaları; bugünkü geçerliliği doğrulanmadı, BENİMSENMEDİ. Ch V "Races of mankind" okunmadı; dönemin ırk-bilimi artefaktı riski notlu. | E1 (yöntem-tarihi kavramları, ikincil anlatım); maddi iddialar için güncel kanıt NOT TESTED | NOT TESTED (dış çapraz kontrol yok) | Ch I 2860-2930; Ch VII 9157-9330; Ch VIII 12378-12445; Introduction |
| 3. Keşifçi fikirler ve analojiler | Evrim/variasyon/seçilim → strateji-konvansiyon dinamikleri sorusu; "enregistered instinct" rutinleri üst düzey keşfe serbestlik bırakır → otomasyon/dikkat analojisi; nova gecikmesi → bilgi-varış gecikmesi analojisi; gelgitlerin "dev hayvanın nefesi" sanılması → yanlış-analoji ders örneği. Hepsi E0 soru üreticisi. | Analoji mekanizma/ampirik bulgu/sinyal DEĞİL. Kitaptan kohort/eşik/ufuk/işlem kuralı türetilemez. "Knowledge means Foresight and Foresight means Power" yazarın çerçeve slogani; doğrulanmış öngörü iddiası değil. | E0 (analoji) | OPEN / NOT TESTED | Introduction; Ch VII 9157-9230; Ch I 2860-2930; Ch VIII 12445+ |

## Role A — Knowledge & Provenance

**Kimlik/provenance:** PASS. Editör J. Arthur Thomson; Putnam's Sons 1922 (12 baskı May 1924'e kadar); PG #20417 (2007-01-22). Blob `2f35e523...` HEAD == hash-object. Dosya değiştirilmedi. Dört ciltlik setin yalnız cilt 1'i arşivde; cilt 2-4 bu incelemenin dışında. Hak: PG kamu malı başlığı; 1922 telif satırı tarihsel artefakt.

**İddia → referans haritası** (K=kaynak iddiası/aktarımı, İ=ikincil alıntı, Y=yazar çerçevesi/yorumu, B=bizim çıkarımımız):
- K1: Michelson & Morley 1887 ether rüzgârı deneyi null; "scores of other experiments have failed"; bu, ether yokluğunu KANITLAMAZ (aletlerin aynı oranda büzüşmesi yardımcı hipotezi); Jeans: "nature acts as if no such thing existed"; Einstein: hiçbir araçla hareket tespit edilemez → ether terk (Ch VIII).
- K2: Lloyd Morgan kanonu: davranışı olduğu gibi betimle, içine bir şey okuma; daha düşük bir yetiyle doyurucu açıklama varsa daha yüksek yetiye atfetme; "in nine cases out of ten our conclusions are likely to be sound" (Ch VII §2).
- K3: Whitman'ın Passenger Pigeon deneyi: yumurtalar birkaç inç öteye konunca kuş geri getirmiyor, boş yuvada oturmaya devam ediyor; instinct doğal rutinde iyi, rutin bozulunca kötü çalışır; bunu "aptallık" diye yargılamamak gerekir (homing pigeon başarımı karşı-kanıt) (Ch VII §1).
- K4: Zihin görülemez/ölçülemez, yalnız dış davranıştan çıkarılır; "reading ourselves into" hayvanlardan kaçınmak neredeyse imkânsız; iki uç: uncritical generosity (antropomorfizm) vs otomat (Ch VII açılış).
- K5: Balıklar zil/ıslıkla beslemeye gelir ama gürültüye kayıtsızlık sağırlık kanıtı değildir — "the sound has no vital interest for the animal" (Ch VII, Senses of Fishes). Tepkisizlik ≠ algı yokluğu.
- K6: Algol'da "ölü yıldız" yorumu selenium-cell aletiyle değişti (fotoğraf plakasından duyarlı alet); yıldız kütleleri/mesafeleri ölçülebilir (Ch I).
- K7: Nova 1901'de "göründü" ama patlama ~Luther'in ölümü sırasında oldu; ışık 186000 mil/sn ile ~3 yüzyıl yol aldı; olay-zamanı ≠ gözlem-zamanı. Nova için yarışan açıklamalar: çarpışma / karanlık nebula aydınlanması / nebula içine sürtünmeyle buharlaşma; "speculation is most tempting but positive knowledge is still very incomplete" (Ch I).
- K8: "The scientific man ... declines to speculate where there are no facts to guide him"; evrenin sonlu/sonsuz, ölümlü/ölümsüz olduğu bilinmiyor; "running down" iddiası bilgi sınırını aşıyor (Ch I).
- İ1: Simon Newcomb alıntısı (evrenin yapısı/süresi en kapsamlı problem, Ch I açılış); Leibniz alıntısı (bilgi ilerledikçe küçük kitaplara sığar, Introductory Note); Jeans alıntısı (Ch VIII); Larmor 1900 elektron=vortex önerisi (Ch VIII).
- Y1: "Knowledge means Foresight and Foresight means Power"; evrim fikri tüm bilimlere yayıldı, "present is the child of the past and the parent of the future"; statikten dinamiğe geçiş; Mendel bilmeyen eğitimli sayılamaz (retorik); "psychical research ... recognised by the open-minded" (Introduction). Dönemin çerçevesi; psychical research iddiası BENİMSENMEDİ.
- K9: Köpek-basket anecdote'u: köpek yumurta sepetini stile'den önce yere koyup itiyor, sonra atlıyor — "We dare not talk of this dog as an automatic machine" (Ch VII). Anekdot; kontrollü deney değil.
- K10: Passenger Pigeon "became extinct not long ago with startling rapidity" (Ch VII) — dönemin gözlemi; tükenme hızı nicelenmemiş.

**Boşluklar/sınırlar:** Cilt 2-4 arşivde yok. Ch II-VI ve okunmayan gövdeler KISMI kapsamında; Ch V "Races of mankind" dönemin ırk-sınıflandırma artefaktları içerebilir, okunmadı, benimsenmez. Fotoğraf/şekiller görsel incelenmedi. Bölüm bibliyografyaları mevcut (örnek doğrulandı: Newcomb, Lowell, Young vb.) ama birincil çapraz kontrol YAPILMADI. 1922 maddi bilim iddialarının güncel durumu bu oturumda doğrulanmadı. **Durum:** Kabul (kısmi kapsam etiketiyle).

## Role B — Technical Science

**Kavramlar:** tutumluluk kanonu (Morgan's canon), davranıştan örtük-durum çıkarımı, antropomorfizm/otomat iki ucu, rutin-bozulma altında instinct başarısızlığı, tepkisizlik≠algı yokluğu, null sonuç + yardımcı hipotez + teori terkî, olay-zamanı/gözlem-zamanı ayrımı, alet-duyarlılığının yorumu değiştirmesi, evrensel tarihsellik (path dependence çerçevesi).

**Ölçülebilir konstrüktlar (aday; operasyonel tanım önceden bildirilmelidir):**
- Düşük-mekanizma baz çizgisi: piyasa morfolojisinden "niyet" çıkarımında önce mekanik/likidite/kural-tabanlı açıklamalar denenir (Morgan kanonu aktarımı). Konstrükt: yüksek-mekanizma modelinin düşük baz çizgiye göre örneklem-dışı ek açıklayıcı gücü.
- Tepki-koşullu vs maruziyet-koşullu istatistik: haber/dikkat olayına fiyat tepkisi yokluğunun, bilgi işleme yokluğu anlamına gelip gelmediği (balık-zil analojisi). Konstrükt: maruziyet tanımlı örneklemde tepki oranı ve gecikme dağılımı.
- Rejim-koşullu davranış değerlendirmesi: rutin-dışı başarısızlıktan kapasite/yetenek çıkarımı yapılmaması (güvercin dersi) → rejim-split raporlama kontrolü.

**Yanlışlanabilir aday sorular (tümü OPEN / NOT TESTED; B=bizim çıkarımımız):**
- THO-H1: Piyasa morfolojisinden katılımcı "niyeti" çıkarımında, önceden bildirilmiş düşük-mekanizma baz çizgileri (mekanik akış, likidite, kural-tabanlı davranış) yüksek-mekanizma (stratejik niyet) modellerini örneklem-dışı açıklama gücünde eler mi? Reddetme: yüksek model önceden bildirilmiş metriekte anlamlı ve kalıcı ek güç gösterirse tutumluluk kuralı o bağlamda terk edilir. Bu bir TASARIM İLKESİ sorusudur; kitap piyasa verisi içermez.
- THO-H2: Bilgi/dikkat olaylarına fiyat tepkisizliği, olayın işlenmediği anlamına gelir mi? Maruziyet-koşullu tasarım ile tepki-koşullu tasarımın ayrıştırılması. Kitap yalnız hayvan davranışı analojisi sağlar (E0); modern kanıt sıfır.

**Kontroller/alternatifler:** çoklu-test; rejim kayması; survivorship; leakage-güvenli kronolojik doğrulama; maruziyet ölçüm hatası ve seçilim (platform attention ≠ yatırımcı niyeti, ROLE_PROMPTS C); tarihsel veri HOLD (WF-MR-002). Eşik optimizasyonu YOK.
**Veri ihtiyacı:** THO-H1 için olay-düzeyi akış/defter verisi (hak-kapılı); THO-H2 için haber/dikkat akışı + fiyat serisi (platform şartları; tarihsel HOLD). Bu oturumda hiçbir veri indirilmedi.
**Test edilemeyen:** 1922 deneylerinin (Whitman, Michelson-Morley) bu oturumda tekrarı; ether/Einstein tartışmasının güncel fiziğiyle çaprazı. **Kanıt notu:** E0-E1. **Durum:** Kabul; hipotezler OPEN.

## Role C — Mekanik Red-Team Kontrolü (aynı oturum — bağımsız DEĞİL)

| Madde | Sonuç | İncelenen kanıt / sınır |
|---|---|---|
| Kimlik, blob, sürüm, erişim zamanı | PASS | ls-tree HEAD == hash-object `2f35e523...`; PG başlığı; Putnam 1922 künyesi |
| Hak durumu ve izin | PASS | PG kamu malı başlığı; 1922 telif artefakt notlu; dış indirme yok |
| Çıkarma kalitesi | PASS | 221 blok, medyan 505, min 386; <200 kelimelik blok 0; başlık/yazar görünür |
| Üç-fonksiyon sınıflaması, force-fit yok | PASS | Fonksiyon 1 NOT SUPPORTED açıkça yazıldı; finans grep negatif |
| Anakronizm / aşırı iddia | PASS | 1922 panoraması modern kanıt sayılmadı; ether/psychical research/Mars dönemin iddiaları etiketli; "Foresight=Power" slogan olarak işaretli |
| Anekdot vs kontrollü deney ayrımı | PASS | Köpek-basket anekdot; Whitman deneyi kaynak aktarımı (birincil çapraz yok); MM 1887 ikincil anlatım |
| Uydurma referans | PASS | Alıntılar basılı (Newcomb, Jeans, Leibniz); `[[n]]` üretilmedi |
| Dış çapraz kontrol | NOT TESTED | Michelson-Morley birincil makalesi, Morgan birincil metni, Whitman deneyi bu oturumda açılmadı |
| Kapsam etiketi (KISMI OKUMA) + cilt sınırı | PASS | Banner + satır aralıkları; cilt 2-4 yok notu |
| Kohort/eşik/ufuk doğrulaması | NOT TESTED | Hiçbiri doğrulanmadı; OPEN / NOT TESTED korundu |
| Reviewer bağımsızlığı | FAIL (bağımsızlık iddiası için) | Tek model/oturum; Role C mekanik kontrol olarak etiketli |

**Kapsam:** yalnız bu HTML, çıkarılmış metin ve repo kayıtları. **Reviewer sınırı:** tek model/oturum.

## Orchestrator Uzlaştırması

- **Kabul edilen (E1, yöntem-tarihi):** spekülasyon-sınırı ilkesi; null-sonuç/yardımcı-hipotez/teori-terkî zinciri (ether örneği); Morgan tutumluluk kanonu; davranıştan çıkarımın iki-uç uyarısı; rutin-bozulma dersi; tepkisizlik≠algı yokluğu; olay-zamanı/gözlem-zamanı ayrımı; alet-duyarlılığı dersi. Bunlar MSI doktriniyle (kanıt katmanları, null kayıt, morfoloji-dil uyarıları) UYUMLU kavramsal destek; yeni ampirik bulgu değil.
- **Yalnız hipotez (E0):** THO-H1 (tutumluluk baz çizgisi protokolü), THO-H2 (tepkisizlik≠işleme yokluğu) — OPEN / NOT TESTED.
- **Reddedilen/benimsenmeyen:** psychical research açık-fikirlilik övgüsü; "Foresight=Power"ın öngörü garantisi gibi okunması; 1922 maddi iddialarının güncel kanıt sayılması; kitaptan piyasa mekanizması/eşiği türetme.
- **Çözülmemiş anlaşmazlık:** yok (aynı oturum; farklar etiketlendi).
- **Sonraki adım:** packet 081; birincil çapraz kontroller ileriki oturuma; sonraki Gutenberg kaynağı.
- **Kabul durumu:** KISMI OKUMA etiketiyle kabul.

## Kanıt ve Eylem Sınırı

OHLCV analizi YAPILMADI; sinyal/eşik optimizasyonu YAPILMADI; işlem YAPILMADI; OKX değişikliği YAPILMADI. Kohort/eşik/ufuk/motor kodu değiştirilmedi. Tarihsel veri indirilmedi (WF-MR-002 HOLD). Bu kitap modern kripto piyasaları hakkında kanıt DEĞİLDİR; tüm aday uygulamalar OPEN / NOT TESTED. Kanıt tavanı E0-E1; hiçbir hipotez yükseltilmedi.
