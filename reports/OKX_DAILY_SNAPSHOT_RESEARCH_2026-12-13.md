# Momentum Radar — Günlük OKX Araştırma Raporu
**Gözlem penceresi:** 2026-12-13 10:06–10:09 UTC. Fiyat/ticker snapshotları; günlük 13 Aralık mumları henüz tamamlanmamış.
**Kapsam:** Kısmi. OKX Spot ranking + seçilmiş SPOT/SWAP/FUTURES raw ticker, instrument metadata ve 1Dutc/4h/1h/15m/5m OHLCV örnekleri. Tam aktif enstrüman evreni/pagination/coverage manifesti tamamlanmadı. Spot ve türev havuzları birleştirilmedi.

## 1. Arşiv, metodoloji ve devamlılık kontrolü
- En son GitHub ana kayıtları: 2026-12-12 OKX raporu ve continuation okundu; Issue #34 ve yorumları, açık workflow kayıtları ve Issue #35 incelendi. 2026-12-12 raporunda raw OKX REST yoktu; bu turda seçilmiş enstrümanlar için raw REST/candles elde edildi.
- Master Research Roadmap v2.0 (2026-11-23), Library'deki 2026-12-02 rapor/continuation/candidate-case CSV ve 2026-11-30 kayıtları ile 2026-12-06 continuation v0.8 kontrol edildi. En güncel GitHub continuation 2026-12-12 olduğundan eski v0.8 durum satırları güncel workflow durumunun yerine kullanılmadı.
- SIX_SCIENTIFIC_RESEARCH_LAYERS_METHODOLOGY_v1.0, Phase 0.3 closure/Phase 1 entry kaydı, Phase 1 task ledger ve Continuous Movement Detection Protocol okundu. Phase 0.3 kullanıcı kararıyla 9 Aralık'ta CLOSED; Phase 1 aktif. 10 sembollük Binance panelinde 4h/1h/5m ve bağımsız validator işleri hâlâ açık.
- Founder doctrine dosyası main dalda bulunmuyor; PR #30 draft/unmerged. Kurucu niyeti ve çalışma sınırları dikkate alındı, ancak PR taslağı merged policy gibi sunulmadı.
- Issue #35 MR-19 Market Response Efficiency & Asymmetry hâlâ HYPOTHESIS/PROPOSED; bu turda test veya statü yükseltme yok. Yeni video/transkript içeriği erişilebilir proje arşivinde bulunmadı.

## 2. Veri erişimi, UTC ve kalite
- OKX public REST: SPOT ticker/candles, PONS-USDT-SWAP ticker/candles, PONS-USD_UM_XPERP-310919 FUTURES ticker/instrument/candles, BTC-USDT ticker. BARD/TNSR/PONS için seçilmiş 5m/15m/1h/4h ve 1Dutc örnekleri alındı.
- Günlük sınıflandırmada 1Dutc kullanıldı. OKX 1D varsayılanı UTC+8, 1Dutc UTC+0 açılışlı mumdur. confirm=1 kapanmış, confirm=0 tamamlanmamış mumdur. 13 Aralık mumları confirm=0 olduğundan günlük kapanış getirisi yazılmadı.
- OHLCV hacim alanlarında volCcyQuote quote-currency hacmidir. Spot ve türev volCcy/vol alanları aynı birimde varsayılmadı.
- OKX, market-data servislerinin bağımsız cache kullandığını ve ardışık isteklerin ikinci yanıtının daha eski olabileceğini belgeliyor. Bu nedenle ranking sayfası ve REST snapshot yüzdeleri eşzamanlı/özdeş kabul edilmedi.
- Raw JSON bu oturumda doğrudan okundu; ancak ham yanıt dosyaları kalıcı artefakt olarak saklanmadı ve raw-response SHA-256 üretilmedi. Bu, tam denetlenebilir ham arşiv için açık eksiktir.

## 3. Piyasa rejimi
- BTC-USDT OKX ticker: 48,033.7; rolling24 yaklaşık +0.74%; UTC gün açılışına göre yaklaşık +0.86%; 24h high/low 48,747.6 / 47,407.1. Snapshot hafif pozitif.
- BTC dominansı, toplam piyasa hacmi, altcoin breadth ve varlık-beta/korelasyon bu turda tutarlı birincil kaynaklarla hesaplanmadı. Rejim: BTC hafif pozitif; geniş piyasa risk iştahı kesinleştirilmedi.

## 4. OKX Spot — doğrudan gözlenen adaylar
| Varlık | Raw ticker (10:06–10:09 UTC) | Rolling24 (last/open24h) | 24h quote hacmi | 13 Ara intraday gözlemi | Veri notu |
|---|---:|---:|---:|---|---|
| PONS-USDT | 0.14872 | +12.70% | ~$10.38M | 24h high 0.15951; current UTC day open 0.14869, last yaklaşık aynı | Mevcut PONS timeline'ına 12 Ara kapanmış vaka eklendi |
| TNSR-USDT | 0.01643 | +13.55% | ~$0.435M | 13 Ara high 0.02154; 12 Ara kapanışına göre +35.56%; snapshot'ta kapanışa göre +3.40% | Intraday spike ve güçlü giveback; 13 Ara mum tamamlanmadı |
| BARD-USDT | 0.07910 | -4.57% | ~$0.735M | 13 Ara high 0.09610; 12 Ara kapanışına göre +21.52%; snapshot'ta kapanışa göre +0.03% | Intraday high eşiği gördü; 5m/1h kapanışları eşiğin altında |

## 5. OKX türev — ayrı havuzlar
**SWAP**
| Enstrüman | Last | Rolling24 | 12 Ara UTC DCC getirisi | 12 Ara quote hacmi | Spread yaklaşık |
|---|---:|---:|---:|---:|---:|
| PONS-USDT-SWAP | 0.14845 | +12.64% | +25.08% | $78.49M USDT | 0.027% |

**FUTURES**
| Enstrüman | Last | Rolling24 | 12 Ara UTC DCC getirisi | 12 Ara quote hacmi | Spread yaklaşık |
|---|---:|---:|---:|---:|---:|
| PONS-USD_UM_XPERP-310919 | 0.14921 | +13.58% | +25.49% | $1.673M USD | 0.404% |
- FUTURES metadata: instType=FUTURES, ruleType=xperp, settleCcy=USD, state=live. Bu enstrüman SWAP olarak yeniden etiketlenmedi. TNSR-USDT-SWAP tam instId sorgusu 51001 döndürdü; bu yalnızca bu exact ID'nin bulunmadığını gösterir.

## 6. Günlük close-to-close ve intraday olayları
**UTC günlük close-to-close >=20% — doğrulanmış (12 Aralık, kapanmış mumlar)**
- PONS Spot: 11 Ara close 0.11888 → 12 Ara close 0.14869 = +25.08%; high 0.15951 = önceki kapanışa göre +34.18%; high-to-close giveback -6.78%. 12 Ara quote hacmi ~$12.70M, önceki gün ~$7.57M (1.68x).
- PONS SWAP: 0.11880 → 0.14859 = +25.08%; high 0.15940; high-to-close -6.78%; 12 Ara quote hacmi ~$78.49M USDT.
- PONS FUTURES: 0.11869 → 0.14894 = +25.49%; high 0.15948; high-to-close -6.61%; 12 Ara quote hacmi ~$1.673M USD.
Bu üç kayıt aynı varlığın farklı market türleridir; hacim ve fiyat serileri birleştirilmedi. PONS daha önce mevcut adaydı; yeni bir varlık kaydı açmak yerine mevcut PONS timeline'ına ayrı market_type event satırları eklendi.

**Intraday >=20% — günlük close-to-close ile karıştırılmadı**
- PONS Spot 12 Ara: ilk 15m eşik geçişi 16:30 UTC mumunda; önceki UTC close 0.11888, eşik 0.142656; 15m close 0.14488. İlk geçiş anında 24h getiri yaklaşık +21.87%; önceki 6h +8.63%, 1h +3.63%, 15m +2.50%. 15m RVOL20 2.09x; önceki 20 bar range 7.37%; 5m RVOL20 1.74x ve önceki 20 bar range 5.66%. Fiyat zaten yükseliş trendindeydi; sessiz birikim kanıtı değil.
- TNSR Spot 12 Ara: daily high 0.018, önceki UTC close 0.01478'e göre +21.79%; daily close 0.01589 ile close-to-close yalnızca +7.51%. High-to-close -11.72%.
- TNSR Spot 13 Ara: ilk 5m high threshold touch 00:35 UTC (high 0.01917; eşik 0.019068); bu 5m mum close 0.01889 ile eşiğin altında kaldı. İlk 1h close eşik üzerinde 01:00 UTC'de gerçekleşti. Gün içi high 0.02154, önceki UTC close 0.01589'a göre +35.56%; 10:06 UTC last 0.01643 ile high'dan -23.72%. 5m RVOL20 17.01x; önceki 20 bar range 11.22%. Bu hacim genişlemesi ilk +20 high-touch mumunda, yani hareket başladıktan sonra görüldü.
- BARD Spot 12 Ara: daily high 0.10959, önceki UTC close 0.07628'e göre +43.67%; daily close 0.07908 ile close-to-close +3.67%. High-to-close -27.84%.
- BARD Spot 13 Ara: ilk 5m high threshold touch 06:15 UTC (high 0.09600; eşik 0.094896); 5m close 0.08731 ve 1h close 0.08649 ile eşik altında. Gün içi high 0.09610, önceki UTC close 0.07908'e göre +21.52%; 10:09 UTC last 0.07910 ile high'dan -17.69%. 5m RVOL20 11.50x; önceki 20 bar range 26.05%. Sıkışma yok; high-touch kalıcılık göstermedi.

## 7. Rolling24 ve ranking uyuşmazlığı
- OKX ranking sayfası Spot'ta TNSR yaklaşık +38.15%, PONS +25.11%; Futures USD UM sayfasında PONS yaklaşık +24.17% gösterdi. Raw ticker snapshotları aynı gözlem penceresinde TNSR +13.55%, PONS Spot +12.70%, PONS SWAP +12.64%, PONS FUTURES +13.58% verdi.
- BARD için 12 Ara ranking snapshot'ı +55–61% aralığındayken 13 Ara raw ticker last/open24h -4.57% gösteriyor. Ranking sayfası snapshot zamanı açıklamadığından ve OKX cache servisleri bağımsız olduğundan, ranking yüzdeleri raw rolling24 doğrulaması yerine kullanılmadı.
- Raw ticker'a göre bu gözlem anında rolling24 last/open24h >=20% olan aday doğrulanmadı. High/open24h excursions ayrıca ayrı ölçüldü; current return yerine geçirilmedi.

## 8. Hipotez uyumu / inceleme önceliği (skor değildir)
- PONS: olay öncesi 24h'de zaten +21.87%, 6h'de +8.63%; dar sessiz birikim iddiası desteklenmiyor. Event-bar RVOL yükselişi, +20 hareketin eşiğe ulaştığı sırada geldi.
- TNSR: event 5m barında 17.01x RVOL20; fakat önceki 20 bar range 11.22%, ilk 5m high touch kapanışla korunmadı ve fiyat daha sonra high'dan %23.72 geri verdi. Hacim sinyali erken öncü değil, hareket anında/sonrasında gözlendi.
- BARD: event 5m barında 11.50x RVOL20; önceki 20 bar range 26.05%; eşik yalnızca high ile görüldü, kapanışlar altında kaldı. Sıkışma→hacim→kalıcı kırılım dizisi desteklenmedi.
- Order-book snapshotları yalnızca anlık spread/depth gözlemidir; olay öncesi zaman serisi yok. CVD/delta, historical orderflow, OI/funding/liquidations, Volume Profile ve POC/HVN/LVN ölçülmedi.

## 9. Katalizör ve sosyal kanıt
- PONS: Robinhood US erişimi 10 Aralık'ta genişlediğine dair haberler mevcut; TokenPost 12 Aralık'ta Pons ücret/gelir düşüşünü ve 24h düşüşünü bildirdi. Buna karşın OKX 1Dutc kapanış verisi 12 Aralık için +25.08% gösteriyor. Venue/time-window farkı açık; haber nedensellik kanıtı değildir. Pons analytics sayfası $18.10B all-time hacim bildiriyor, ancak bu 12 Aralık'a özgü katalizör değildir.
- BARD/Lombard: resmi Lombard tokenomics/FAQ BARD kimliğini doğruluyor. Lombard'ın LBTC/BTC.b ağ geçişi 10 Aralık son tarihi ve Aralık 2026 token unlock takvimi potansiyel bağlamdır; unlock kesin gerçekleşme zamanı ve satış etkisi doğrulanmadı. Upbit 4 Aralık işlem/faaliyet uyarısı geriye dönük bağlamdır.
- TNSR: ikincil TokenRadar kaynağı 13 Aralık için 286,530 TNSR serbest bırakımını (92,466 tahmini) listeliyor; yaklaşık değer $4.6K. Birincil zaman damgalı onay ve fiyat etkisi yok. Coinbase işlem durdurma haberi Kasım tarihli, bugünkü hareketin doğrudan katalizörü olarak kullanılamaz.
- X/Reddit/Telegram/Discord canlı akışları erişilmedi; sosyal ivme puanı üretilmedi.

## 10. Giveback, başarısız spike ve kâr koruma
- BARD 12 Ara peak-to-close -27.84%; BARD 13 Ara high-to-current -17.69%; TNSR 13 Ara -23.72%; TNSR 12 Ara -11.72%; PONS 12 Ara -6.78%. Bunlar OHLCV fiyat-yolu gözlemleridir; Radar entry timestamp/price olmadığından MFE/MAE veya strateji getirisi değildir.
- BARD/TNSR olayları failed-spike/giveback WATCH olarak tutulmalı; 24h/48h/72h/7d takip tamamlanmadan nihai failed label verilmemeli. PONS için 13 Aralık sonrası 24h horizon henüz tamamlanmadı.
- EMA eğimi, RSI/MACD decay, hacimle fiyat ilerlemesi ve volatilite duyarlı trailing exit karşılaştırması yapılmadı. Komisyon/kayma modeli yok; kâr koruma kuralı önerilmiyor.

## 11. Bugün Radar büyük yükselişten ÖNCE aday belirledi mi?
**Hayır / doğrulanamıyor.** PONS, TNSR ve BARD için OHLCV event timestamp ve fiyatlar yeniden oluşturuldu; ancak Radar'ın olaydan önce ürettiği first-detection timestamp + price kaydı yok. Event candle timestamp'i Radar alarmı değildir. Bugün için pre-breakout yakalama iddiası yok.

## 12. Early Capture Infrastructure Progress
| Katman | Bugünkü durum | Önceki doğrulanmış kayda göre |
|---|---|---|
| Pre-breakout özellikleri | Event-bar RVOL20 ve kısa range ölçümleri eklendi; erkenlik kanıtlanmadı | Sınırlı ölçüm ilerlemesi; predictive validation yok |
| OKX raw data/timestamps | PONS/BARD/TNSR seçilmiş raw tickers + 1Dutc/4h/1h/15m/5m örnekleri | 12 Ara raw API yoktu; seçilmiş örneklerde ilerleme |
| Full active universe | Tam değil; instrument pagination/coverage manifest yok | Değişmedi |
| Historical backtest / OOS | Başlamadı | Değişmedi |
| False-positive / precision | Ölçülmedi | Değişmedi |
| MFE/MAE/continuation | Radar entry yok; 24h post-event horizon tamamlanmadı | Değişmedi |

## 13. Sonraki tek öncelik
OKX SPOT, SWAP ve FUTURES için aktif instrument manifestini ayrı ayrı ve pagination/coverage sayılarıyla oluştur; aynı UTC snapshot penceresinde tüm tickerları raw JSON olarak sakla, retrieval timestamp + SHA-256 üret ve ranking sayfası uyuşmazlıklarını bu senkronize veri setiyle yeniden denetle.

Research only. No trading signal or automated order. No paid service. OKX CryptoScalp Pro remains untouched.

## 14. Ranking-only gözlemler ve kaynak bağlantıları
- Spot ranking sayfasında STRN +15.24%, CITY +14.05%, MON +13.41%, JOE +13.25%, WIN +11.49% göründü. Bunlar yalnızca ranking snapshot'ıdır; raw ticker/candle ile doğrulanmadı ve erken momentum kanıtı değildir.
- Futures ranking sayfasında PONSUSD UM +24.17%, CASHCATUSD UM +14.83%, STRNUSD UM +14.01% göründü. PONS için exact FUTURES instId doğrulandı; diğer UM satırlarının subtype/instId eşlemesi bu turda yapılmadı.

**Birincil piyasa/veri kaynakları**
- OKX Spot ranking: https://www.okx.com/markets/rankings/spot
- OKX Europe Futures ranking: https://www.okx.com/en-eu/markets/rankings/futures/gainers-losers
- OKX API guide (1Dutc, confirm, volume semantics, independent market-data caches): https://www.okx.com/docs-v5/en/
- PONS Spot ticker: https://www.okx.com/api/v5/market/ticker?instId=PONS-USDT
- PONS Spot 1Dutc: https://www.okx.com/api/v5/market/candles?instId=PONS-USDT&bar=1Dutc&limit=3
- PONS SWAP 1Dutc: https://www.okx.com/api/v5/market/candles?instId=PONS-USDT-SWAP&bar=1Dutc&limit=3
- PONS FUTURES 1Dutc: https://www.okx.com/api/v5/market/candles?instId=PONS-USD_UM_XPERP-310919&bar=1Dutc&limit=3
- TNSR Spot ticker/1Dutc: https://www.okx.com/api/v5/market/ticker?instId=TNSR-USDT | https://www.okx.com/api/v5/market/candles?instId=TNSR-USDT&bar=1Dutc&limit=3
- BARD Spot ticker/1Dutc: https://www.okx.com/api/v5/market/ticker?instId=BARD-USDT | https://www.okx.com/api/v5/market/candles?instId=BARD-USDT&bar=1Dutc&limit=3
- BTC context ticker: https://www.okx.com/api/v5/market/ticker?instId=BTC-USDT

**Katalizör/bağlam kaynakları — nedensellik kanıtı değildir**
- Robinhood PONS varlık sayfası: https://robinhood.com/us/en/crypto/PONS/
- TokenPost, 12 Dec 2026 PONS revenue/listing report: https://www.tokenpost.com/news/investing/73754
- Pons project analytics: https://ponsfamily.com/analytics
- Lombard official BARD tokenomics: https://docs.lombard.finance/learn/tokenomics
- Lombard official network support migration notice: https://docs.lombard.finance/use/chain-support-update
- TokenRadar TNSR unlock schedule (secondary source): https://tokenradar.ai/tokens/tensor/tokenomics
- TokenRadar/Lombard BARD unlock context (secondary source): https://www.tradingview.com/news/coinmarketcal%3A8ec22def1094b%3A0-lombard-bard-unlock-releases-up-to-22-81-million-tokens-dec-2026/