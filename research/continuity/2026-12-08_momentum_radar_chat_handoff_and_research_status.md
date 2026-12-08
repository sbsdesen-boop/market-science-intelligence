# Momentum Radar — Oturum Devam ve Karar Kaydı
**Kayıt tarihi:** 2026-12-08  
**Proje:** Momentum Radar – Kripto Piyasa Araştırması  
**Repo:** `sbsdesen-boop/market-science-intelligence`  
**Dal:** `research/momentum-doctrine-v0-1-2026-12-08`  
**Kayıt türü:** Sohbet devam özeti ve araştırma handoff'u  
**Durum:** Araştırma kaydı; çalışan ajan/runtime veya yeni veri analizi çalıştırıldığı iddiası değildir.

## 1. Kullanıcının bu oturumdaki açık talimatı
Kullanıcı, önceki “Kraken Pilot Doğrulaması (32)” ve devamındaki sohbetlerde oluşan kararların özetlenerek GitHub'da projenin özel araştırma alanına kaydedilmesini ve araştırmanın beklemeden sürdürülmesini istedi. Kullanıcı rutin görev takibini asistana bırakıyor; araştırma önceliklerinin asistan tarafından yönetilmesini bekliyor.

“Özel bölge” ifadesi, bu kayıtta mevcut özel GitHub deposundaki araştırma/dokümantasyon alanı olarak yorumlandı. Henüz kurulmamış Context Keeper belleğine veya çalışan bir ajana kayıt yapıldığı iddia edilmez.

## 2. Değişmeyen proje ilkeleri
- Ana yönetişim belgesi **Momentum Radar Master Research Roadmap v2.1**'dir. v2.0'ın katmanları, MR-01–MR-18 modülleri, Reaction Chain v2, Gate 0–9 ve doğrulama disiplini korunur.
- Araştırma tek yönlü büyük yükselişlerden çok yönlü momentum yaşam döngüsüne genişletilmiştir: UP_EARLY, UP_CONTINUATION, UP_DECAY, PROFIT_PROTECTION_RISK, DOWN_BREAKDOWN, PULLBACK, RE-ACCUMULATION_CANDIDATE, RE-ENTRY_CANDIDATE, FAILED_MOVE, INTRADAY_ONLY.
- UTC günlük kapanıştan kapanışa >=%20 yükseliş tarihsel uyumluluk etiketi olarak korunur; tek keşif eşiği veya işlem sinyali değildir. Küçük erken hareketler de gözlem/aday olabilir. Kullanıcının önceki örneğinde +9.72% sonrasında zayıflama ve +2.11%'e gerileme, sonra yeniden hareket algısı konuşulmuştur; bu sayılar evrensel eşik değildir.
- Intraday olaylar günlük kapanış vakalarından ayrı sınıflandırılır.
- Kazananlar, başarısızlar ve kontrol örnekleri aynı ölçüm ilkeleriyle incelenir.
- CONFIRMED kanıt etiketi tahmin gücü veya kârlılık anlamına gelmez.
- Kaynak, borsa, market type, quote currency, kontrat kimliği, hacim semantiği ve UTC zaman damgaları birbirine karıştırılmaz.
- Veri boşlukları doldurulmaz; eksikler ve kapsam kısıtları açıkça kaydedilir.
- Nedensellik tasarımı olmadan haber/fiyat zaman çakışması neden kanıtı sayılmaz.
- Başlangıçta birleşik Momentum Radar skoru ve otomatik BUY/SELL/SHORT, kâr al veya yeniden giriş emri üretilmez.
- **OKX CryptoScalp Pro tamamen ayrı kalır.** Kod, parametre, eşik, log ve testleri değiştirilmez; otomatik entegrasyon yapılmaz.
- Ücretli API, ücretli bulut, ücretli otomasyon veya yeni harcama kullanıcı açıkça onaylamadan başlatılmaz.

## 3. Son araştırma durumu — WF-MR-002 / Kraken
Kullanıcının Windows ortamında çalıştırdığı Kraken arşiv taraması için daha önce paylaşılmış sonuçlar:
- 1,758 günlük dosya işlenmiş.
- 1,686,086 geçerli günlük satır.
- 17,263 bir günden uzun veri boşluğu.
- 37,395 tahmini eksik günlük slot.
- 1,473,037 aday gün satırı.
- Episode sayıları: bridge_0d 100,082; bridge_1d 46,580; bridge_2d 29,165.
- Sentetik testler gap segment ayrımı, boşluk üzerinden takvim getirisi hesaplamama, sıfırda strict episode kapanışı ve segment içi bridge davranışı için PASS bildirilmiştir.
- Bu çalışma bağımsız formül doğrulaması değildir ve tam piyasa kapsamını kanıtlamaz.
- Aday gün oranı yaklaşık %87.36'dır (1,473,037 / 1,686,086). Bu oran sinyal başarısı değildir. Bayraklar çakışabilir; ATR yüksekliği yönü, RVOL yüksekliği alıcı baskınlığını kanıtlamaz.

**Beklenen ama henüz paylaşılmamış artefakt:** `worker_manifest.json`. Özellikle `flag_row_counts_nonexclusive`, `thresholds`, `errors`, `duplicate_timestamps_dropped` alanları incelenecek. Kullanıcıdan taramayı yeniden çalıştırması istenmeyecek; yalnızca mevcut manifest veya ilgili alanların çıktısı yeterlidir.

## 4. Kod denetimlerinde kaydedilmiş bulgular
### Scanner v0.2 formül/sınır denetimi
Kaynak kodun statik incelemesinden:
- Teknik indikatör ve rolling pencereler veri boşluğu sonrasında reset/warm-up yapmadan devam edebiliyor.
- CLI eşikleri değiştirilebilirken bayrak isimleri sabit eşik metni taşıyabiliyor.
- CSV parser fazla alanları sessizce kabul edebiliyor.
- Sıralama dışı satırlar ayrıntılı row-level quarantine kaydına alınmıyor.
- ATR true range önceki mevcut kapanışla boşluk sonrası barı birleştirerek çok günlük sıçramayı tek gözleme yükleyebiliyor.
- Olumlu kontroller: takvim getirisi için tam UTC hedef timestamp aranması; boşluk doldurmama; RVOL ve prior-high lookback'te mevcut barı dışarıda tutma; SHA-256 manifesti.
Bu inceleme statik kaynak kod denetimidir; ham veride bağımsız doğrulama değildir.

### WF-MR-002 local worker implementation review
Ek statik inceleme alanları:
- Duplicate mumlar atılırken çakışan ham kayıtların korunması/raporlanması.
- Pozitif fiyat kontrolleri.
- 24 saatten kısa düzensiz aralıkların ayrıca raporlanması.
- Göstergelerin gap sonrası ısınma süresi.
- Episode birleştirmesinde aday olmayan ara günlerin süre yorumuna etkisi.
- Episode baştan sona getirisi ile yol içi MFE/MAE ve drawdown'ın ayrılması.
Bunlar kod incelemesinden çıkan denetim başlıklarıdır; bağımsız test sonucu değildir.

## 5. Bilimsel araştırma yönü
Araştırmanın ana soruları:
1. Piyasada hangi koşullar değişmeye başlıyor?
2. Hangi davranışlar normal akıştan ayrışıyor?
3. Hareket oluşmadan önce hangi ilişkiler değişiyor?
4. Bu değişimler hangi koşullarda devam ediyor, hangi koşullarda başarısız oluyor?
5. Aktivite/çaba ile fiyat ilerlemesi arasındaki ilişki ne zaman bozuluyor?
6. Volatilite genişlemesinden önce fiyat ve aktivite ilişkilerinde ölçülebilir bir değişim oluyor mu?
7. Hareketin devam edemeyeceğini düşündüren ölçümler, fiyat düşüşünden önce gözlenebiliyor mu?

Öncelikli araştırma hipotezleri (kanıtlanmış sonuç değildir):
- **Fiyat ilerleme verimliliği:** Aktivite/hacim/işlem sayısı başına net fiyat ilerlemesi.
- **Çaba–sonuç uyumsuzluğu:** Aktivite artarken fiyat ilerlemesinin azalması veya ters yönde değişmesi.
- **Volatilite rejim geçişi:** Sıkışma, genişleme ve yönlü hareket arasındaki geçişin çoklu ölçümleri.
- **Yapısal zayıflama:** Tepe/dip yapısı, geri çekilme derinliği, toparlanma süresi ve tekrar ivmelenme davranışı.
- **Yeniden güçlenme adayı:** Geri çekilme sonrası düşüklerde tutunma, yerel yapı aşımı ve katılımın geri gelişi; sabit yüzde eşiği olmadan tanımlanmalı.
Her hipotez için ölçülebilir proxy, zaman damgası/availability cutoff, alternatif açıklama, başarısız örnek ve önceden belirlenmiş test planı yazılmalıdır.

## 6. GitHub'daki ilgili mevcut kayıtlar
- Founder doctrine: `research/doctrine/FOUNDER_INTENT_AND_ORIGINAL_RESEARCH_DOCTRINE_v0.1.md` — commit `40d855042edcdcc3d4193aac791b6e118bc19e38`.
- Context Keeper blueprint: `agents/context_keeper/CONTEXT_KEEPER_IMPLEMENTATION_BLUEPRINT_v0.1.md` — commit `379b25d3cb1cef38de55a5a0aa5d8c523d3ba1b0`. Tasarım belgesidir; çalışan ajan değildir.
- Önceki devam kaydı: `research/continuity/2026-12-08_founder_intent_and_context_keeper_session.md` — commit `ca2a5b15a36d1dc7a8f0467a2cdd4f4d554e221c`.
- Scanner formül/boundary audit: `research/audits/scanner_v0.2_formula_and_boundary_audit_2026-12-08.md` — commit `34efd4185689edfd5ec05d3cd7c1b73aee6c5e4d`.
- WF-MR-002 worker implementation review: `research/audits/WF_MR_002_local_worker_v0.1_implementation_review_2026-12-08.md` — önceki oturumda bildirilen commit `58d31e9a709ea2ff81dd00378d7aad188ed643bd`.
- Context Keeper issue #34: açık; tasarım/uygulama takibi.
- PR #29 ve #30 açık taslak; kullanıcı onayı olmadan merge edilmez.
- Branch: `research/momentum-doctrine-v0-1-2026-12-08`.

## 7. Context Keeper durumu
Context Keeper henüz çalışan kalıcı ajan veya scheduler değildir.
- Aşama A: yerel standard-library continuation generator; ağ/API yok, otomatik push yok.
- Aşama B: dar kapsamlı GitHub bridge; path allowlist, preview, audit log ve idempotency.
- Aşama C: Windows Task Scheduler ve heartbeat; en az iki doğrulanmış zamanlanmış koşu görülmeden aktif denmez.
- Bellek/özet kaynakları Git-tracked doctrine, kararlar, issue/PR, veri manifestleri ve session continuation kayıtları olmalıdır.
- Tasarım/blueprint mevcut; yerel ZIP paketi ve çalışan servis teslim edilmiş değildir.

## 8. Bu kayıttan sonraki iş sırası
**P0 — Mevcut manifestin analizi:** Kullanıcı mevcut `worker_manifest.json` dosyasını paylaştığında non-exclusive bayrak sayıları ve eşiklerle aday dağılımını ayrıştır. Kesişim tablosu yoksa varmış gibi davranma; gerekirse worker çıktısına yeni bir raporlama aşaması tasarla.

**P1 — Bağımsız özellik referans doğrulaması:** Worker formüllerini ayrı, küçük ve şeffaf bir referans implementasyonuyla sentetik OHLCV test vektörlerinde yeniden hesapla. EMA seed politikası, RSI tanımı (Wilder değilse açıkça), ATR gap politikası, RVOL lookback, prior-high penceresi ve warm-up/gap reset davranışlarını spesifikasyonlaştır. Aynı kodu ikinci kez çalıştırmak bağımsız doğrulama sayılmaz.

**P2 — Raw OHLCV stratified sample audit:** Likidite/varlık/boşluk sınıflarından küçük örneklem; UTC, duplicate, monotonicity, OHLC ilişkileri, pozitif fiyat, volume, düzensiz aralık ve kaynak lineage kontrolleri. Kullanıcının yerel arşivine erişim yoksa bunu açıkça belirt; çalıştırılmış gibi raporlama.

**P3 — Event/lifecycle label contract:** Roadmap v2.1 etiketlerini veri sözleşmesine dönüştür; olay başlangıç/bitiş, overlap, availability timestamp, MFE/MAE, drawdown, recovery duration ve outcome windows için tanımlar oluştur.

**P4 — Context Keeper Aşama A:** Python dosya üretimi aracı kullanılabilir değilse, aynı tasarımı GitHub'da kaynak dosya olarak geliştir; yerel çalıştırma paketi ayrı teslimat olarak hazırlanır. Üretilemeyen dosya/çalışan ajan iddia edilmez.

## 9. Sonraki oturum açılış protokolü
1. Bu devam kaydını, Master Research Roadmap v2.1'i ve Merkezi Bilgi ve Arşiv Kaydı v1.2'yi oku.
2. Son branch/commit ve açık issue/PR durumunu kontrol et.
3. Kullanıcının yeniden çalıştırmasını gerektirmeyen, kanıtla ilerletilebilir en yüksek öncelikli görevi seç.
4. Her çıktıyı CONFIRMED / HYPOTHESIS / NOT TESTED / DATA GAP olarak ayır.
5. Yeni anlamlı bulgu veya milestone olmadıkça gereksiz dosya üretme.
6. OKX CryptoScalp Pro ayrılığını koru.

**Kapanış ilkesi:** DATA BEFORE INTERPRETATION • HYPOTHESIS BEFORE TESTING • WINNERS AND FAILURES TOGETHER
