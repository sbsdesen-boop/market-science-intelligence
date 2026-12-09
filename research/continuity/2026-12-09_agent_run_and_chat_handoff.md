# Momentum Radar — 2026-12-09 çalışma ve ajan devam kaydı

## Bu kaydın amacı
Kullanıcının 9 Aralık isteği üzerine önceki sohbetin araştırma kararlarını, bu oturumda çalıştırılan veri kaynaklarını/ajan görevlerini, sonuçları ve açık işleri bir arada tutar. Bu kayıt, sürekli çalışan bağımsız ajanların var olduğu iddiası değildir.

## Önceki sohbetten korunan kararlar
- Proje: Momentum Radar – Kripto Piyasa Araştırması; canonical repo: sbsdesen-boop/market-science-intelligence.
- Günlük tarihsel vaka etiketi UTC günlük kapanıştan kapanışa >= +20%'dir. Bu erken algılama alt sınırı değildir; +1%, +9.72% gibi küçük hareketler gözlem/aday olabilir. Kullanıcının önceki +9.72% zayıflama → +2.11% gerileme → yeniden hareket örneğindeki yüzdeler evrensel eşik değildir.
- Intraday olaylar günlük kapanış vakalarından ayrı tutulur.
- OHLCV ham kaynak, UTC, borsa, piyasa türü, sembol, quote currency ve hacim semantiği korunur; boşluklar doldurulmaz; eksik veri açıkça işaretlenir.
- Başarılı vakalar kadar başarısız/false-positive ve kontrol örnekleri de incelenir.
- Bulgular CONFIRMED / HYPOTHESIS / UNVERIFIED veya DATA GAP olarak ayrılır. Korelasyon nedensellik değildir. Örneklem yetmeden ortak sinyal eşiği/score kurulmaz.
- OKX CryptoScalp Pro ayrı projedir; kod, parametre, log, test veya emir akışına dokunulmaz; Momentum Radar otomatik entegre edilmez.
- Ücretli erişim/abonelik/servis ve veri dağıtımı yok; kullanıcı izni olmadan başlatılmaz.
- Kraken aktif özel araştırma kaynağıdır. Kraken Support ticket #23755644'in UTC hizalama desteği yalnızca BTC/USD 1440m bağlamında ele alınır; diğer paritelere genellenmez.
- Binance Vision hakları için önceki karar HOLD; toplu veri indirme/dağıtma yapılmaz.
- Context Keeper blueprint tasarım belgesidir, çalışan servis değildir. Local worker paketi kullanıcı Windows ortamında çalıştırılmıştır; sohbet içinde yerel dosya erişimi varsayılmaz.

## Önceki araştırma durumu
- Kraken full archive: kullanıcı yerel Windows ortamında birleştirilmiş ZIP SHA256 bc273e9027470b07d790a7fa4df9bb43f0dfc52720c6ecae48402e123e7b1c7 bildirdi.
- R2 günlük yapısal denetim: 1,758 günlük dosya, 1,686,086 satır, duplicate 0, monotonicity sorunu 0, >1 gün boşluk 17,263, tahmini eksik slot 37,395. Bu yapısal denetim tam piyasa kapsamı veya kaynaklar arası bağımsız fiyat doğrulaması değildir.
- WF-MR-002 yerel worker kullanıcı tarafından çalıştırıldı: 1,758 dosya, 1,686,086 satır, 17,263 gaps, 37,395 tahmini eksik slot; candidate_day_rows 1,473,037; bridge_0d 100,082, bridge_1d 46,580, bridge_2d 29,165; sentetik gap/episode testleri PASS. Candidate-day share ~87.35% sinyal başarısı değildir. worker_manifest.json flag_row_counts_nonexclusive hâlâ incelenmeli.
- Scanner v0.2 kaynak kod statik denetimi: gap sonrası indicator reset/warm-up eksikliği, CLI threshold label uyumsuzluğu, parser extra fields, row-level quarantine eksikliği, gap sonrası ATR TR davranışı ve manifestte bayrak kombinasyon sayılarının eksikliği kaydedildi. Bu, WF-MR-002'ye otomatik uygulanmaz.
- MR-19 Market Response Efficiency & Asymmetry hipotezdir; henüz test edilmemiştir.
- Context Keeper issue #34 açıktır; blueprint var, runtime yok.
- PR #29 ve #30 taslak olarak kalır; kullanıcı onayı olmadan merge edilmez.

## 2026-12-09 bu oturumda çalıştırılan işler
### Veri erişimleri
- Binance Spot BTCUSDT 1d, timeZone=0, son 40 mum okundu.
- Binance USDⓈ-M BTCUSDT 1d, son 40 mum okundu.
- Binance COIN-M BTCUSD_PERP 1d, son 40 mum okundu.
- Massive Crypto custom aggregate X:BTCUSD 1d, 2026-10-31 → 2026-12-10 aralığı sorgulandı.
- Kraken public OHLC XBT/USD interval=1440, son 720 mum sınırı içinde; ayrıca since=1796083200 cursor isteği ile 2026-12-01 sonrası satırlar okundu.
- Kraken resmi part SHA256 listesi okundu; beş parça hashinin tamamı kullanıcı tarafından daha önce bildirilen değerlerle birebir eşleşti.
- 2026-12-09 günlük mumları henüz tamamlanmadığı için günlük kapanış kıyasına alınmadı.

### Beş sağlayıcı BTC karşılaştırması
2026-12-07 → 2026-12-08 UTC kapanış geçişi:
- Binance Spot BTCUSDT: 47,428.06 → 47,328.08; -0.210803%.
- Binance USDⓈ-M BTCUSDT: 47,394.50 → 47,306.50; -0.185676%.
- Binance COIN-M BTCUSD_PERP: 47,368.50 → 47,260.50; -0.2279996%.
- Kraken Spot XBT/USD: 47,400.00 → 47,285.00; -0.242616%.
- Massive X:BTCUSD: 47,399.07 → 47,422.00; +0.048376%.
Massive, diğer dört feed'in aksine pozitif işaret verdi. Farkın nedeni bilinmiyor; olası açıklamalar test edilmedi. Hacim serileri havuzlanmadı.

### Resmi checksum doğrulaması
Kraken resmi dosyası:
https://assets.kraken.com/marketing/institutions/OHLCVT_Full_PARTS_SHA256SUMS.txt
Beş part00–part04 SHA256, kullanıcının önceki sohbette bildirdiği değerlerle birebir eşleşti. Bu, yayınlanan checksum listesiyle metin karşılaştırmasıdır; bu çalışma ortamında yerel dosyalar yeniden hash edilmedi, merged ZIP doğrulanmadı.

## Ajan / otomasyon çalıştırma durumu
- Automations panosunda Momentum Radar/Kraken doğrulama ve MSI günlük araştırma görevleri etkin bulundu. Haftalık faz denetimi ve eski sembol kimliği görevleri duraklatılmıştı; bu görevler yeniden etkinleştirilmedi.
- Kullanıcının “şimdi çalıştır” talebi üzerine iki etkin görev için run_now çağrıldı:
  1. Kraken BTC Veri Doğrulama — run_now başarıyla inline_run.prompt döndürdü; Kraken API, checksum ve Binance/Massive karşılaştırma işleri bu oturumda fiilen yürütüldü.
  2. MSI günlük araştırma — run_now başarıyla inline_run.prompt döndürdü; bu oturumda Binance/Massive BTC verileri ve sınırlı cross-provider araştırma yapıldı. MSI'nin geniş tüm-piyasa/çok-varlıklı araştırma kapsamı tamamlanmış değildir.
- Bu run_now yanıtları görevlerin konuşmada çalıştırılmaya hazır olduğunu gösterir; uzun vadeli bağımsız arka plan ajanı veya tüm görev alt adımlarının tamamlandığı anlamına gelmez.
- Ayrı bir kalıcı yerel ajan/worker runtime başlatılmadı. GitHub Actions workflow'ları için başarı/koşu kanıtı alınmadı.
- OKX botu, ücretli API/erişim, emir veya hesap ayarlarına dokunulmadı.

## Öncelikli açık işler
1. Beş sağlayıcı karşılaştırmasını daha uzun ortak UTC günlük pencereye genişlet; Kraken 720 bar sınırını ve cursor davranışını dikkate al.
2. Massive pozitif / dört feed negatif ayrışmasının kaynağını test et: aggregation eligibility, venue coverage, symbol mapping, USD/USDT basis, close construction.
3. Kraken archive MANIFEST ve 30m interval dokümantasyon/üye sayısı uyuşmazlığını incele.
4. Kullanıcıdan mevcut worker_manifest.json varsa yalnızca gerekli alanları al; yeniden tarama isteme.
5. Worker formülleri için bağımsız referans implementasyon ve sentetik golden vectors hazırla.
6. Kaynak ham yanıtlarının reproducibility paketini (request URL/params, retrieval UTC, response hash, normalized rows) belirle.
7. Sonuçları tüm piyasa taraması veya öngörü sinyali olarak sunma.

**Kapanış:** DATA BEFORE INTERPRETATION • HYPOTHESIS BEFORE TESTING • WINNERS AND FAILURES TOGETHER
