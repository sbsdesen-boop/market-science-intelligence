# Momentum Radar — Yaşam Döngüsü, Marjinal Akış ve Fiyat Etkisi Operasyonel Kavram Taslağı v0.1

**Tarih:** 2026-12-10  
**Durum:** Kavram ve ölçüm tasarımı; ampirik test değildir.  
**Bağlantılı kaynaklar:** Beş kaynak derin karşılaştırması v0.1; FPP3 Ch.4 incelemeleri; açık soru sicili Q-001–Q-027.  
**Kritik sınır:** Bu belge herhangi bir sinyal eşiği, puan, işlem kuralı veya doğrulanmış yaşam döngüsü iddiası üretmez. Veri toplama/analiz başlatma talimatı değildir.

## 1. Tasarım ilkeleri

1. Her özellik, karar anı (t)'de yalnızca (t) ve öncesinde erişilebilir veriyi kullanmalıdır.
2. Gözlem zamanı, yayın zamanı, veri sağlayıcı zamanı ve sisteme alınma zamanı ayrılmalıdır.
3. Fiyat, hacim, işlem sayısı, agresif akış, derinlik, funding ve OI ayrı değişkenlerdir.
4. Spot, margin, perpetual ve diğer enstrümanlar ayrı veri katmanlarıdır.
5. Varlık, venue, quote currency, interval ve volume semantics sabit kimlikle tutulmalıdır.
6. “Organik talep”, “whale”, “insider”, “manipülasyon”, “absorpsiyon” gibi aktör/mekanizma etiketleri doğrudan ölçülmüyorsa gözlem diye yazılmaz.
7. Her kavramın ölçülebilir proxy'si ile proxy'nin ölçemediği şey birlikte kaydedilir.
8. Etiketleme sonuçtan habersiz yapılmalı; sonradan gelen veriler geçmiş karar anına sızmamalıdır.

## 2. Temel zaman ve pencere sözlüğü

- **Decision cutoff ((t))**: Bir gözlem/özellik üretimi için izin verilen son zaman damgası. Varsayılan UTC.
- **Lookback window (([t-L,t]))**: Yalnızca cutoff öncesindeki veriyi içeren geçmiş pencere. (L), analiz ufkudur; tahmin ufku değildir.
- **Forecast/assessment horizon ((H))**: Cutoff'tan sonraki sonucun ölçüleceği gelecek dönem. Özellik hesabına dahil edilmez.
- **Event time**: Olayın gerçekleştiği zaman; bilinmiyorsa UNKNOWN.
- **Publication time**: İlk güvenilir kamuya açık yayın zamanı.
- **Revision time**: Haber/olay kaydının güncellendiği zaman.
- **Ingestion time**: Kaydın araştırma sistemine ilk ulaştığı zaman.
- **Venue timestamp**: Borsanın kendi olay/işlem zaman damgası.
- **UTC daily close-to-close event**: Ardışık iki UTC günlük kapanış fiyatı arasındaki değişim. Gün içi yüksek/düşük bu sınıfa karıştırılmaz.

Lookback penceresi ile gelecek değerlendirme ufku hiçbir tabloda tek “window” alanında birleştirilmemelidir.

## 3. Yaşam döngüsü kavramları — aday ontoloji

Bu başlıklar doğrulanmış evreler değildir. Bir hareketin bu sırayı izlemesi zorunlu değildir; bazı evreler atlanabilir, örtüşebilir veya hiç oluşmayabilir.

| Kavram | Çalışma tanımı | Olası gözlenebilir proxy | Proxy'nin gösteremediği |
|---|---|---|---|
| PRECONDITION / kırılganlık | Hareketten önce var olan piyasa/varlık koşulları | spread, depth, volatility, funding, OI, venue concentration, supply schedule | Tek başına neden veya yaklaşan yön |
| ACTIVATION / aktivasyon | Önceden tanımlı cutoff'ta yeni bir fiyat/akış/dikkat değişiminin ilk gözlenmesi | return, signed flow (varsa), trade count, volume anomaly, breadth | Gerçek ilk katılımcı, niyet veya katalizör |
| INITIAL REACTION / ilk tepki | Aktivasyonla aynı veya takip eden kısa aralıkta fiyatın/likiditenin ölçülebilir cevabı | return, range, spread/depth change, price progress | Tepkinin bağımsız yeni talep olup olmadığı |
| PROPAGATION / yayılım | Hareketin venue, varlık grubu veya zaman ufukları arasında genişlemesi | cross-venue confirmation, cohort breadth, sector dispersion, multi-horizon returns | Bağımsız nedensel yayılma |
| CONTINUATION / devam | Önceden belirlenmiş gelecek ufukta yönlü hareketin sürmesi | forward return, max favorable excursion, path efficiency | İşlem kârlılığı veya maliyet sonrası edge |
| DECAY / zayıflama | Önceki hareketle kıyaslandığında ilerleme/katılım/akış/likidite dinamiklerinin zayıflaması | price progress per unit flow, breadth decay, depth resilience, volatility change | Fiyatın mutlaka düşeceği |
| ABSORPTION CANDIDATE / absorpsiyon adayı | Yönlü agresif akış sürerken fiyat ilerlemesinin azalması ve karşı likiditenin gözlenmesi | signed aggressive flow + limited price progress + replenishment evidence | Tek başına gerçek pasif alıcı niyeti veya gizli likidite |
| TERMINAL / çözülme durumu | Hareketin devam, yataylaşma, tersine dönüş veya başarısızlıkla sonuçlandığı gözlem dönemi | forward path, drawdown, realized volatility, liquidity recovery | Evrensel nihai evre veya gelecekteki kesin yön |
| RE-ACTIVATION CANDIDATE / yeniden aktivasyon adayı | Önceki hareketten sonra yeni, ayrı tanımlanmış aktivasyon koşullarının ortaya çıkması | yeni flow/return/breadth anomalisi, önceki hareketten ayrıştırılmış cutoff | “Tekrar alım” talimatı veya strateji |

**Önemli ayrım:** DECAY fiyat düşüşüyle eşanlamlı değildir. Yükseliş sürerken marjinal fiyat ilerlemesi, breadth veya derinlik dayanıklılığı zayıflayabilir. Bu ayrım araştırma sorusudur; erken uyarı gücü henüz bilinmiyor.

## 4. Marjinal akış ve fiyat etkisi: kavramları ayırma

- **Trade volume:** Belirli aralıkta gerçekleşen işlem miktarı/notional'ı. Kaynağın base/quote tanımı saklanır.
- **Trade count:** İşlem kayıtlarının sayısı. Benzersiz katılımcı sayısı değildir.
- **Aggressor-side flow:** İşlemi başlatan tarafın alıcı/satıcı yönü; yalnızca veri kaynağı bunu güvenilir biçimde sağlıyorsa.
- **Signed notional:** Alıcı agresör notional'ı eksi satıcı agresör notional'ı. Sınıflandırma yöntemi ve kaynak belirtilmelidir.
- **Order-flow imbalance (OFI):** Emir defteri olaylarından türetilen, belirli tanıma bağlı net talep/arz baskısı metriği. Trade-sign proxy'si ile aynı değildir.
- **Displayed depth:** Belirli anda ekranda görünen limit emir miktarı.
- **Executable depth:** Belirli büyüklükte emir için gözlenen fiyat aralığında yürütülebilir likidite; varsayılan snapshot derinliğiyle eşit değildir.
- **Depth replenishment:** İşlem/iptal sonrası derinliğin yeniden oluşma davranışı; gözlem sıklığı ve fiyat seviyesi tanımı gerekir.
- **Price progress:** Sabit aralıkta fiyatın belirli yönde ilerleme miktarı; basit return veya tick/volatility-normalized hareket olarak tanımlanabilir.
- **Price impact proxy:** Akış büyüklüğü ile aynı penceredeki fiyat değişimini ilişkilendiren ölçü. Gerçek nedensel impact veya yapısal katsayı olduğu varsayılmaz.
- **Absorption candidate:** Agresif akış + düşük fiyat ilerlemesi + karşı taraf derinliğinin/yenilenmesinin birlikte gözlenmesi. Yalnızca OHLCV ile doğrulanamaz.

Bir oran oluşturulacaksa sıfır/çok küçük payda, spread, volatility, venue ve işlem maliyeti etkileri ayrıca ele alınmalıdır. Farklı borsaların hacim alanları veya farklı quote currency'ler normalize edilmeden birleştirilmez.

## 5. Rejim ve piyasa genişliği kavramları

- **Market regime:** Önceden tanımlı bir zaman aralığında piyasanın getiri, volatilite, breadth, likidite ve/veya fonlama koşullarının ortak durumu. Tek bir BTC yön etiketi rejimin tamamı değildir.
- **Breadth:** Tanımlı evrende belirli koşulu sağlayan varlıkların oranı/sayısı. Evrendeki üyelik, listeleme tarihi ve survivorship kuralı belirtilmelidir.
- **Cross-sectional dispersion:** Aynı cutoff ve quote/return standardında varlık getirilerinin dağılımı.
- **Relative strength:** Bir varlığın getirisi ile karşılaştırma evreninin/BTC'nin hizalanmış getirisi arasındaki fark. Quote ve zaman damgası uyumu zorunludur.
- **Venue concentration:** İşlem hacmi veya gözlenen derinliğin venue'ler arasındaki yoğunlaşması. Tek başına yapay işlem kanıtı değildir.
- **Funding/OI context:** Perpetual piyasa finansman ve açık pozisyon göstergeleri. Spot aktivitesinin yerine geçmez ve enstrüman bazında tutulur.

## 6. Yaşam döngüsü etiketleme sözleşmesi için asgari alanlar

- asset_id, venue_id, market_type, symbol, base, quote
- interval, source_id, raw_artifact_id, data_version
- decision_cutoff_utc, lookback_start_utc, lookback_end_utc
- candidate_state, state_definition_version
- feature_values, feature_availability_cutoff_utc
- labeler_id, label_time_utc, label_blinded_to_outcome
- evidence_grade, missingness, quality_flags
- alternative_explanations, falsification_condition
- forward_horizon, forward_outcome (yalnızca sonradan ve ayrı tabloda)
- reviewer, reviewer_independence, review_status

Özellik tablosu ile gelecekteki sonuç tablosu fiziksel veya mantıksal olarak ayrılmalıdır. Feature generation aşamasında forward outcome alanlarına erişim olmamalıdır.

## 7. Yanlışlama ve hata kaynakları

1. **Look-ahead leakage:** simetrik centered windows, sonradan revize edilmiş haber, gelecekteki high/low veya kapanış.
2. **Selection bias:** yalnızca büyük yükselen coinleri seçmek; aktif-only evren nedeniyle survivorship bias.
3. **Venue bias:** tek borsadaki hareketi bütün piyasa olarak yorumlamak.
4. **Quote/volume mismatch:** base volume, quote volume, contract volume ve USD notional'ı karıştırmak.
5. **Common-driver confounding:** BTC/sector hareketinin tekil varlık özelliği gibi görünmesi.
6. **Microstructure artefact:** düşük likidite, tek işlem, stale quote, price gap, bad tick.
7. **Label hindsight:** evreleri gelecekteki sonucu görerek geçmişe atamak.
8. **Proxy substitution:** trade count'ı katılımcı sayısı; volume'u talep; depth'i yürütülebilir likidite saymak.
9. **Multiple testing:** çok sayıda feature/window/threshold arasından tesadüfi sonuç seçmek.
10. **Regime drift:** aynı ölçünün farklı piyasa koşullarında farklı anlam taşıması.

## 8. Açık kararlar — henüz sabitlenmedi

- Yaşam döngüsü etiketlerinin olay tabanlı mı, sabit zaman aralıklı mı, yoksa ikisinin hiyerarşisi mi olacağı.
- Aktivasyonun return, flow, volatility, breadth veya çoklu koşul ailesiyle mi tanımlanacağı.
- DECAY için fiyat ilerlemesi, flow, breadth ve liquidity proxy'lerinin ayrı mı yoksa bileşik mi raporlanacağı.
- Hurst, spectral entropy, trend strength ve change-point ailelerinin ontolojide hangi katmana bağlanacağı.
- Forward horizon setinin araştırma sorusuna göre nasıl dondurulacağı.
- Veri kaynağı ve hak durumu her alan için nasıl belgeleneceği.

Bu kararlar kaynak/arşiv incelemesi ve kavram denetimi tamamlanmadan sabitlenmez.

## 9. Kanıt statüsü

- **Kaynak temelli:** Selden, Straker, Withers, Gibson ve Henderson inceleme kayıtlarında belirtilen tarihsel kavramlar.
- **Araştırma tasarımı:** Bu belgede önerilen terim ayrımları ve veri sözleşmesi.
- **Hipotez:** Bu kavram/proxy ailelerinin hareket öncesi devam, zayıflama veya başarısızlık hakkında koşullu bilgi taşıyabileceği.
- **NOT TESTED:** Q-020–Q-027 ve tüm proxy aileleri.
- **Yapılmadı:** Ham veri hesaplaması, OHLCV/L2/türev analizi, test, backtest, threshold veya strategy tuning.

**Kapanış:** Bu sözlük bir ölçüm disiplinidir; sinyal sistemi değildir. Kavramları ayırmadan veri üzerinde hesaplama yapmak, hassas görünen ama yanlış şeyi ölçen sonuçlar üretebilir.
