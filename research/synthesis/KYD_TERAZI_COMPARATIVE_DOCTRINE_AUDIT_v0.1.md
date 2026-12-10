# Momentum Radar — KYD ve Terazi Ön Çalışmaları Karşılaştırmalı Doktrin Denetimi v0.1

**Tarih:** 2026-12-10  
**Durum:** Kaynak/kavram denetimi; strateji onayı veya ampirik doğrulama değildir.

## 1. Kapsam ve kaynak dürüstlüğü

Bu denetim, kullanıcının paylaştığı Kalabalık Yükü Doktrini (KYD) metnine, ekli Terazi Doktrini ön çalışmasına ve GitHub'daki mevcut kaynak incelemelerine dayanır. Terazi metnindeki 74 benzersiz kitap ve yaklaşık 7,5 milyon sözcük beyanı bu oturumda arşiv SHA manifestiyle yeniden sayılmadı; ön çalışma beyanıdır. GitHub envanterindeki 430 dosya girdisi/384 benzersiz blob ise 2026-12-09 tarihli farklı kapsamlı historical snapshot'tır. Kapsam ve sayım yöntemi eşitlenmeden bu rakamlar uzlaştırılmaz.

Selden (1912) sekiz bölüm ve önsöz/notlarıyla incelenmiş tarihsel uygulayıcı metnidir; modern ampirik kanıt değildir. Gibson (1907) tam HTML ilk-geçiş iddia kodlamasıdır; evrensel döngü kanıtı değildir. Henderson (1922) temsilî pasajlarla yapılandırılmış ilk geçiştir; tam paragraf-paragraf inceleme değildir. Lefèvre, Le Bon, Harper, Butler ve Crump'a ilişkin KYD/Terazi atıfları bu denetimde exact page/paragraph locator düzeyinde yeniden doğrulanmış sayılmaz; BK-002 işi açıktır.

## 2. İki yaklaşımın farkı

| Boyut | KYD | Terazi |
|---|---|---|
| Ana soru | Direnç hangi yönde az; fiyat-türevi aşırılık ne düzeyde? | Piyasa ağırlığını kim/neyin taşıdığı; rejim ve zorunlu kısıtlar neler? |
| Çıktı | R direnç dengesi, T kalabalık ısısı | Altı karar kapısı (0–5), dört hâl, iki mod |
| Yaklaşım | SMA/ATR, MACD, RSI, mum-hacim, seviye ve canlı L2 | Evren, rejim, pozisyon/ağırlık, iskonto, risk, karşı tez |
| Güçlü taraf | Kodlanabilir başlangıç hipotezleri; zarardaki pozisyona eklememe; sabır | Mekanizma katmanlarını ayırma; varlık kalitesi, rejim ve karşı tez |
| Ana risk | Göstergeleri psikolojik mekanizmayla özdeşleştirme; eşiklerin keyfî kalması | Latent pozisyon/ağırlık/zorunlu satış kavramlarını proxy'den fazla yorumlama |
| Statü | Kullanıcı beyanına göre sentetik uçtan uca deneme; gerçek veri testi yok | Ön çalışma; gerçek piyasa testi yok |

Bunlar aynı skor içinde toplanmamalı. KYD R/T skorları Terazi'nin kapı/hâl ontolojisini doğrulamaz; Terazi kapıları da KYD eşiklerini doğrulamaz.

## 3. Ortak ilkeler — şimdilik hipotez

1. Dikkat, pozisyon ve gerçekleşmiş akış farklı değişkenlerdir. Trade count benzersiz kişi; hacim bağımsız talep değildir.
2. Fiyat ilerlemesi ile aktivite ayrı ölçülmelidir. Yüksek aktivite ve düşük ilerleme tek başına absorpsiyon/dağıtım/birikim kanıtı değildir.
3. BTC/piyasa rejimi, quote, venue, varlık evreni ve likidite bağlamı ayrıştırılmalıdır.
4. Haber etkisi için event, first publication, revision ve ingestion zamanları ayrılmalıdır.
5. Önceden sınırlandırılmış risk ve zarardaki pozisyona eklememe ilkeleri korunabilir; yüzde/kademe parametreleri doğrulanmış değildir.
6. Spekülatif evreler sabit ve zorunlu bir sıra değildir; tarihsel anlatılar durum dili sağlayabilir, evrensel döngü kanıtlamaz.

## 4. KYD teknik denetimi

### R — Direnç Dengesi
R; trend/ortalama konumu, momentum, mum kapanışı, hacim-fiyat ilerlemesi, geçmiş seviye ve canlı defter derinliği gibi farklı frekans ve gözlem süreçlerine sahip bileşenleri bir araya getiriyor. Her bileşenin tanımı, yönü, normalizasyonu, gecikmesi, eksikliği ve katkısı ayrı dondurulmadan tek skora dönüştürülmemeli.

“Düşük hacimle büyük hareket = direnç az” kaba bir price-progress/activity proxy'sidir; düşük katılım, tek işlem, sığ piyasa boşluğu, venue kayması veya veri eksikliği de aynı görüntüyü yaratabilir. “Yüksek hacimle küçük hareket = emilim” signed aggressive flow ve karşı likidite/yenilenme kanıtı olmadan absorpsiyon diye adlandırılamaz. Mevcut observability matrisine göre OHLCV tek başına absorpsiyonu doğrulamaz; trade tape ve L2 ayrı veri katmanı, hak ve kalite kapısı gerektirir.

### T — Kalabalık Isısı
RSI, ATR-normalize SMA uzaklığı ve MACD histogram değişimi fiyat-türevi ölçümlerdir; doğrudan kalabalık psikolojisini ölçmez. “Kalabalık ısısı” latent yorumlayıcı bir yapıdır. Nötr alan adlarıyla tutulmalı, bileşik skorun hangi bağımsız sonucu öngördüğü ayrıca sınanmalıdır. MACD histogram değişiminin “bulaşma hızı” olduğu gösterilmiş değildir. RSI 70/80 ve T=0.70/0.80 eşikleri hipotezdir.

### Diğer önemli sınırlar
- SMA, geçmiş fiyatların aritmetik ortalamasıdır; katılımcıların ortalama maliyeti veya kâr/zarar dağılımı değildir.
- ±%0,5 defter bandı ve tek seviyeli duvarı yarıya indirme kuralı doğrulanmamış başlangıç varsayımıdır. Snapshot, emir iptali/yenilenmesi, sıralama ve feed kalitesi olmadan spoofing niyeti çıkarılamaz.
- %25/%25/%50 kademe şeması ile sermayenin %1'i risk hesabı; ekleme sonrası ortalama maliyet, stop mesafesi, ücret, kayma ve toplam açık risk ile matematiksel olarak birleştirilmelidir.
- “Başka koşulda satmak yok” yaklaşımı veri/venue kesintisi, delist, halt ve gap gibi operasyonel riskleri ele almıyor; bu eksiklik uygulama öncesi giderilmelidir.

## 5. Terazi denetimi

Terazi'de Kapı 0–5 olmak üzere altı kapı vardır: evren, rejim, ağırlık/pozisyon, iskonto/beklenti, güvenlik payı ve benlik/karşı tez. Funding, OI, long/short, likidasyon, exchange flows ve büyük cüzdan hareketleri spot OHLCV değildir. Mevcut hak matrisi trades/L2/derivatives/news/social sınıflarını NOT REVIEWED / NOT APPROVED olarak tutar; bunlar varmış gibi kullanılamaz.

Sessiz birikim, akıntı/katılım, coşku/dağıtım ve zorunlu satış aday hâl etiketleridir; her varlıkta görülmeleri veya sırayla gelmeleri kanıtlanmamıştır. Zorunlu satış için funding/OI/liquidation verisi gerekir; tek mum ve yüksek hacim yeterli değildir. Spot OHLCV satıcı kimliğini veya tasfiye zincirini göstermez.

Sabırlı moddaki contrarian deneme ile akıntı modundaki trend takibi farklı hedef ve benchmark'lara sahip iki ayrı hipotez olmalıdır. “Dip yakınında küçük alım” hindsight ile kolayca etiketlenebilir; gerçek zamanlı karar sözleşmesi değildir. Varlık evreni kapısında token arzı/unlock, quote/venue kalitesi ve yürütülebilir likidite doğrulanmadan coin uygunluğu kabul edilmemelidir.

## 6. Nötr araştırma sözlüğü

| Ön çalışma terimi | Nötr alan | Mevcut gözlenebilirlik |
|---|---|---|
| Kalabalık ısısı | Fiyat-türevi aşırılık bileşenleri; latent crowding ayrı | OHLCV ile yalnız fiyat proxy'leri |
| Direnç dengesi | Yönlü fiyat/aktivite/likidite bileşenleri | Bazıları OHLCV; L2 ayrı |
| Büyük para/ağırlık | Gözlenen pozisyon, akış veya venue konsantrasyonu | Kaynağa bağlı; aktör kimliği çoğunlukla latent |
| Absorpsiyon | Absorption candidate | Trade + L2 + replenishment olmadan doğrulanamaz |
| Zorunlu satış | Forced-flow/liquidation candidate | Spot OHLCV'de gözlenmez |
| Ortalama maliyet | SMA uzaklığı | SMA ölçülür; maliyet dağılımı ölçülmez |
| Sessiz birikim | Düşük aktivite/yataylık durumu adayı | OHLCV proxy'si mümkün; niyet bilinmez |
| Dağıtım | Yüksek aktivite/düşük ilerleme adayı | Mekanizma olarak doğrulanamaz |
| Kalabalık bulaşması | Attention/participation propagation hypothesis | Sosyal + işlem verisi ve zaman uyumu gerekir |

## 7. Araştırma mimarisi — işlem kuralı değil

1. Evren/veri uygunluğu: varlık kimliği, listeleme yaşı, arz, quote/venue, kalite ve haklar.
2. Piyasa bağlamı: BTC, breadth, rejim ve volatilite.
3. Fiyat/aktivite: getiri, range, hacim semantiği, trade count ve past-only göstergeler.
4. Pozisyon/akış: yalnızca hakları ve şeması doğrulanmış ayrı kaynak varsa funding/OI/trades/L2.
5. Beklenti/olay: yayın/revizyon/ingestion zamanları ve önceden fiyatlama.
6. Durum/olasılık hedefi: devam, decay, başarısızlık ve zorunlu satış adayı için ayrı etiketler.
7. Risk yönetişimi: boyut, açık risk, maliyet ve operasyonel istisnalar.
8. Değerlendirme: baselines, failed/non-event controls, chronological rolling-origin, kalibrasyon ve maliyet sonrası sonuç.

## 8. Test edilebilir hipotezler

| ID | Hipotez | Gerekli kanıt / yanlışlama |
|---|---|---|
| KTD-H1 | Fiyat ilerlemesi/aktivite oranı devam veya decay hakkında bilgi taşır | Sabit hacim semantiği, venue/quote/rejim eşleştirmesi; sığ piyasa boşluklarını kontrol |
| KTD-H2 | Signed flow ile fiyat ilerlemesi ayrışması absorption candidate tanımlar | Trade sign doğruluğu, L2 replenishment, feed quality; OHLCV-only karşılaştırma |
| KTD-H3 | Fiyat-türevi aşırılık bileşenleri sonraki geri çekilmeyle ilişkilidir | Bağımsız crowding ölçütü, trend rejimi ve base-rate kontrolü |
| KTD-H4 | Trend/direnç bileşenleri devam için artı bilgi sağlar | Baseline üstü OOS değer, maliyet ve başarısız olaylar |
| TER-H1 | Rejim/breadth devam ve başarısızlık olasılığını koşullandırır | Point-in-time evren, survivorship kontrolü, chronological test |
| TER-H2 | Türev pozisyon yoğunluğu forced-flow/rebound adaylarını ayırır | Ayrı izinli derivatives kaynağı; spot/perp ayrımı |
| TER-H3 | Önceden fiyatlama ve beklenti sürprizi haber tepkisini koşullandırır | Güvenilir event/publication/revision/ingestion zamanları ve matched controls |
| TER-H4 | Karşı tez/kapı protokolü hindsight ve karar tutarsızlığını azaltır | Önceden kaydedilmiş blinded kararlar ve bağımsız review |

Tüm hipotezler OPEN / NOT TESTED.

## 9. Açık işler ve karar

- KYD metninde adı geçen kalabalik_doktrini.py bu oturumdaki GitHub aramalarında bulunamadı. Kodun kendisi açılıp incelenmeden algoritma denetimi tamamlanmış değildir.
- Terazi'nin 74 kitaplık beyanı arşiv SHA/manifest ile doğrulanmadı; mevcut 430 girdilik inventory ile aynı evren olduğu varsayılmadı.
- Lefèvre, Le Bon, Harper, Butler ve Crump atıfları için exact source locator BK-002 kapsamında tamamlanmalı.
- Eşik ve ağırlıklar kitaplardan türememiş, başlangıç hipotezidir.
- Gerçek coin verisi indirilmedi/test edilmedi. Sentetik KYD denemesi yalnız sentetik girdiyle çalışma beyanıdır; performans kanıtı değildir.
- Hak matrisi değişmedi. Binance Vision izni Spot API'ye genişletilmez; Kraken/Massive ve trades/L2/derivatives/news/social kararları aynen korunur.
- OKX CryptoScalp Pro kodu, parametreleri, eşikleri, logları veya entegrasyonu değiştirilmedi.

## 10. Doktrin-readiness kararı

**NOT READY FOR IMPLEMENTATION.**

Ön çalışmalar değerli hipotezler ve risk ilkeleri üretmiştir; ancak latent kavramlar gözlenebilir proxy'lerle karışıyor, bazı etiketler OHLCV kapsamını aşıyor, eşikler gerekçelendirilmemiş, iki mod ayrı benchmark gerektiriyor ve kaynak locator/veri hakları/bağımsız değerlendirme kapıları açık.

**Sonraki sıra:** (1) KYD kodunu repo içinde veya kullanıcı tarafından sağlanan kaynakta bulup statik denetlemek; (2) Terazi arşivini manifest/SHA ile eşleştirmek; (3) BK-002 locator'larını tamamlamak; (4) nötr feature/target sözlüğünü kilitlemek; (5) yalnızca mevcut haklar dahilinde izinli OHLCV örneklemiyle önceden tanımlı hipotez test planı hazırlamak. Yeni veri katmanı izni varsayılmaz.
