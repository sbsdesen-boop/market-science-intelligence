# Momentum Radar — Devam Paketi

**Kayıt tarihi:** 2026-12-07  
**Durum:** Phase 0.3 bounded closure with limitations; Phase 1 started  
**GitHub PR:** https://github.com/sbsdesen-boop/market-science-intelligence/pull/2

## Son karar
Phase 0.3, ilk sınırlı araştırma evreni ve erişilebilir veri yolları için kapatıldı. Bu karar tam piyasa kapsamı, on sembolün tüm tarihsel OHLCV doğrulaması veya tüm veri kaynaklarının kullanım hakkının onaylandığı anlamına gelmez. Yeni Phase 0.3 kapıları açılmayacak.

## İlk aday evren
BTCUSDT, ETHUSDT, ADAUSDT, SOLUSDT, XRPUSDT, DOGEUSDT, SHIBUSDT, AAVEUSDT, PEPEUSDT, PARTIUSDT. Bu bir aday snapshot'tır; işlem durumu edinim anında yeniden kaydedilecek.

## Kraken BTC/ETH pilotu
Kullanıcının bildirdiği yerel kontroller:
- XBT/USD 1440: 4,731 satır; ETH/USD 1440: 4,067 satır.
- İki dosyada UTC midnight hizalaması doğru; duplicate 0; invalid OHLCV 0; zaman sıralaması doğru.
- XBT: 11 anormal aralık / 12 eksik günlük kayıt. ETH: 5 anormal aralık / 6 eksik günlük kayıt.
- Kullanıcı, birleştirilmiş ZIP SHA256 değerinin resmi manifest ile eşleştiğini ve tüm arşiv üyelerini okuyan tar komutunun exit code 0 verdiğini bildirdi.
- Bunlar iki dosyanın yapısal kontrolleridir; arşiv genelinde OHLCV doğrulaması değildir.

## Kraken–Binance karşılaştırması
2026-09-01–2026-09-30 arasında BTC ve ETH için ayrı ayrı 30 eşleşen günlük gözlem:
- BTC ortalama mutlak günlük getiri farkı 0.022364 yüzde puan; ortalama Kraken/Binance kapanış oranı 0.9997151782.
- ETH ortalama mutlak günlük getiri farkı 0.020770 yüzde puan; ortalama kapanış oranı 0.9997172270.
- Sınırlı örneklemde güçlü uyum gözlendi; evrensel eşdeğerlik kanıtlanmadı. Kraken USD ve Binance USDT farklı quote enstrümanlarıdır.

## Haklar ve erişim
- Kraken arşivi yeniden kullanım hakları: PENDING.
- Binance Vision bulk archive şartları: PENDING.
- İzin verilen Binance API sorguları, sağlayıcı koşulları ve rate limitler içinde sınırlı biçimde kullanılabilir.
- Public erişim, bulk indirme veya yeniden kullanım izni değildir.

## MSI ajan durumu
Phase 1 görevleri GitHub'daki ajan görev defterine kaydedildi. Bunlar supervised/queued görev tanımlarıdır. Kalıcı otonom worker veya üretim multi-agent runtime çalıştığı iddia edilmiyor.

## Sıradaki ana teslimat
İlk 10 sembol için provenance içeren günlük OHLCV kapsam ve kalite matrisi:
- edinim anındaki sembol/market metadata'sı
- kapsanan tarih aralığı ve eksik tarihler
- UTC mum sınırları
- duplicate ve OHLC invariant kontrolleri
- hacim birimi ve quote/contract semantiği
- raw response hash, endpoint ve retrieval timestamp
- kaynak hakları ve sınırlamalar

Ardından UTC günlük kapanıştan kapanışa >=20% olay adayları çıkarılacak. Intraday-only olaylar ayrı tutulacak. İlk olaylardan sonra teknik zaman pencereleri, haber/sosyal kronoloji, olay sonrası sonuçlar ve false-positive vakaları incelenecek.

## Değişmez sınırlar
OKX CryptoScalp Pro kodu, parametreleri, eşikleri, logları, testleri ve execution workflow'ları değiştirilmeyecek. Momentum Radar bulguları otomatik entegre edilmeyecek. Tam piyasa taraması veya kârlı sinyal iddiası yapılmayacak.
