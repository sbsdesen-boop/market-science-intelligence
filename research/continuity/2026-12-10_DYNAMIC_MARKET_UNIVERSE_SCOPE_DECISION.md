# Momentum Radar — Dinamik Piyasa Evreni Kararı ve İlk Snapshot Denetimi
**Tarih:** 2026-12-10  
**Durum:** Araştırma kapsam kararı; ilk canlı metadata snapshot'ı  
**İlke:** Data before interpretation • No full-market claim without coverage evidence

## 1. Kapsam kararı
Önceki 10 sembollük Binance Spot kohortu ana araştırma evreni olmaktan çıkarılmıştır. Bu kohort yalnızca ilk teknik bağlantı / şema testi olarak kalabilir; örneklem sınırı veya araştırma evreni değildir.

Momentum Radar'ın ana tasarımı **geniş, dinamik ve tarihsel olarak yeniden kurulabilir piyasa evrenidir**. İlk envanter Binance ile başlayacak; sonraki kaynak ve venue'ler veri erişim hakları, tarihsel derinlik ve kalite kapıları geçildikçe eklenecektir.

## 2. 10 Aralık 2026 Binance metadata snapshot'ı
Aynı oturumda üç metadata endpoint'i sorgulandı. Spot ve türev serverTime değerleri aynı değildir; bu nedenle snapshot'lar tek senkron an olarak sunulamaz.

| Evren | Dönen kayıt | Durum / alt sınıf | Not |
|---|---:|---|---|
| Binance Spot | 1,391 | İstek TRADING filtresiyle yapıldı | 540 farklı base asset; quote dağılımı aşağıda |
| Binance Spot Margin | 816 | Spot TRADING sembollerinin margin izni olan alt kümesi | Spot'a eklenerek toplam evren sayılmaz |
| Binance USDⓈ-M | 965 | 826 TRADING, 138 SETTLING, 1 PENDING_TRADING | 568 TRADING COIN-underlying; TradFi/index türleri ayrı |
| Binance COIN-M | 30 | 30 TRADING | COIN-underlying türev evreni |

### Spot quote dağılımı
BTC 26; ETH 12; USDT 539; BNB 5; USDC 256; XRP 1; TRY 307; EUR 29; ZAR 1; BRL 18; ARS 4; FDUSD 29; JPY 27; MXN 5; COP 1; EURI 1; SOL 1; USD1 31; USD 7; IDR 29; U 48; RLUSD 1; USDS 2; KZT 1; AED 1; THB 9.

Bu çıktı, USDT dışındaki quote pazarlarının da araştırma envanterine alınması gerektiğini somutlaştırır. Farklı quote serileri birbirine doğrudan eklenmeyecek; fiyat, hacim ve dönüşüm metodolojileri ayrı tutulacaktır.

### Snapshot zaman uyumsuzluğu
- Spot serverTime: 2026-12-10T10:52:47.974Z
- USDⓈ-M serverTime: 2026-12-10T06:52:44.911Z
- COIN-M serverTime: 2026-12-10T06:52:44.910Z
- Spot ile türev metadata zaman farkı: 14,403,063 ms (yaklaşık 4 saat)

Dolayısıyla bu sayımlar ayrı gözlem zamanlarına aittir. Sonraki kapsam kaydında endpoint zamanı ve sorgu zamanı ayrı saklanmalıdır.

## 3. Önemli yorum sınırları
- Bu, Binance'in **mevcut metadata** görüntüsüdür; 2016–2026 tarihsel listeleme/delist evreni değildir.
- Spot 1,391 sayısı yalnızca TRADING filtresinden dönen kayıttır; tüm quote varlıklarını içerir.
- 816 Margin sembolü Spot evreninin alt kümesidir; çift sayım yapılmaz.
- USDⓈ-M toplam TRADING sayısı ile yalnızca COIN-underlying kripto kontratları karıştırılmaz. Bu snapshot'ta 826 toplam TRADING, 568 TRADING COIN-underlying vardır.
- COIN-M, USDⓈ-M ve Spot fiyat/hacim serileri tek seri gibi birleştirilmez.
- Metadata erişimi OHLCV tarihsel derinliğini veya veri saklama/kullanım hakkını kanıtlamaz.
- Bu sonuçlar Binance'in tamamını tarihsel olarak taradığımızı veya tüm piyasanın kapsandığını göstermez.

## 4. Yeni çalışma sırası
1. Binance Spot, USDⓈ-M ve COIN-M için metadata alanlarını normalize et; sembol, base, quote, status, contract type, underlying type, onboard/delivery tarihleri ve izinleri sakla.
2. Snapshot'ları zaman bakımından eşitle ve tekrar al; spot/margin alt küme ilişkisini açıkça koru.
3. Güncel evrenden geriye doğru tarihsel sembol yaşam döngüsü, alias, migration ve delist eşlemesi kur.
4. OHLCV bulunabilirliğini sembol × market type × quote/contract × interval × tarih aralığı düzeyinde ölç; veri hakları/terms onayı olmadan bulk download yapma.
5. Kapsam ve erişim kanıtı geldikçe 1d/4h/1h/15m/5m panelini geniş evren üzerinde kademeli kur. Eksik aralıkları doldurulmuş gibi göstermeme.
6. Başarılı hareketleri, FAILED_MOVE örneklerini ve sıradan kontrol dönemlerini aynı evren ve önceden belirlenmiş kurallarla karşılaştır.
7. Entropi, MI ve CMI testlerini veri kalitesi, etiket ve baseline kapılarından sonra başlat.

## 5. Araştırma doktrini
- Günlük UTC kapanıştan kapanışa ≥%20, tarihsel olay sınıflandırma ölçütüdür; erken uyarı veya al-sat eşiği değildir.
- Daha küçük yukarı/aşağı hareketler, ivme kaybı, geri çekilme ve yeniden güçlenme ayrı yaşam döngüsü etiketleriyle incelenebilir.
- Tam piyasa taraması, yalnızca evren ve veri kapsamı kanıtlandığında söylenebilir.
- OKX CryptoScalp Pro ayrı kalır; kod, parametre, eşik, log veya testlere dokunulmaz ve otomatik entegrasyon yapılmaz.
- Bu metadata snapshot'ı herhangi bir sinyal, tahmin başarısı veya kârlılık kanıtı değildir.
