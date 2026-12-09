# Momentum Radar — Terazi Doktrini ve Kalabalık Yükü Doktrini karşılaştırmalı incelemesi

**Tarih:** 2026-12-09  
**Durum:** Kaynak metinleri incelendi; sentez tasarımı / test edilmemiş  
**Kaynak biçimi:** Kullanıcının bu oturumda sohbete yapıştırdığı iki Claude doktrin metni. Orijinal DOCX/PDF dosyaları ve `kalabalik_doktrini.py` kaynak kodu bu incelemede ayrıca açılmadı.  
**İlgili kayıtlar:** `MOMENTUM_RADAR_SCIENTIFIC_DOCTRINE_v0.3.md` (dosya başlığı v0.1 diyor; sürüm uyuşmazlığı ayrıca korunuyor); `POSITION_LIFECYCLE_EXIT_REENTRY_AND_RISK_v0.1.md`; MR-19 Market Response Efficiency & Asymmetry.

## 1. Yönetici sonucu

İki metin aynı bilgi havuzundan besleniyor gibi görünse de farklı seviyelerde çalışıyor:

- **Terazi Doktrini:** Kalabalığın sermaye ağırlığı, beklenti, zorunlu satış, haberin önceden fiyatlanması ve öz-denetim üzerine kavramsal/karar kapısı çerçevesi.
- **Kalabalık Yükü Doktrini (KYD):** Bu kavramları R (Direnç Dengesi) ve T (Kalabalık Isısı) değişkenlerine, teknik tanıklara ve sayısal giriş/ekleme/çıkış kurallarına dönüştürmeye çalışan operasyonel taslak.

İkisi de doğrudan Momentum Radar'a alınacak, doğrulanmış stratejiler değildir. Birlikte ele alındıklarında değerli araştırma soruları üretirler; ancak hazır eşikler, göstergeler, pozisyonlama veya işlem talimatları olarak benimsenmeleri uygun değildir.

**Araştırma kararı:** Bu iki doktrin birleştirilip yeniden adlandırılmayacak. Kaynak kavramları ayrıştırılacak; işe yarayan mekanizma fikirleri yeni, proje-özgün bir model tasarımına dönüştürülecek. Kaynak fikri, yeni sentez, hipotez ve test edilmiş bulgu ayrı etiketlenecek.

## 2. Kaynakların iddiaları ve doğrulama sınırı

### Terazi metninin arşiv iddiası
Metin, dört yüklemeden ve 81 ZIP içinden 74 benzersiz kitap çıkardığını, yaklaşık 7,5 milyon sözcüğü düz yazıya çevirdiğini; Selden, Le Bon, Lefèvre, Crump, Gibson, Harper, Butler ve Keynes'in ilgili bölümlerini doğrudan okuduğunu bildiriyor. Bu oturumda yalnızca doktrin metni görüldü; arşiv dosyaları, envanter, checksum, çıkarılan metinler ve bölüm/sayfa kayıtları bağımsız olarak incelenmedi. Bu nedenle sayılar ve okuma kapsamı **Claude tarafından raporlanmış, bu incelemede bağımsız doğrulanmamış** olarak tutulur.

### KYD metninin arşiv iddiası
Metin, dört RAR'da toplam 115 Project Gutenberg kitabı bulunduğunu, başlıkların listelendiğini ve ilgili alanlardan anahtar kelimeyle bölümler çekildiğini bildiriyor. 115 sayısı, Terazi'deki 74 benzersiz kitap sayısıyla aynı evreni tanımlıyor mu bilinmiyor. Arşiv dosyaları ve manifestolar karşılaştırılmadığı için bu fark giderilmeyecek; iki iddia birleştirilerek tek bir kitap sayısı üretilmeyecek.

### Okuma kapsamı
Her iki metin de bütün kitapların baştan sona okunmadığını kabul ediyor. KYD ayrıca Venn ve Crump'tan yalnızca genel çerçeve alındığını belirtiyor. Kitap bazında erişim seviyesi, bölüm/sayfa, baskı ve checksum olmadan kaynakların tam olarak neyi desteklediği kesinleştirilemez.

## 3. Ortak çekirdek ve ayrışma

| Boyut | Terazi | KYD | Araştırma değerlendirmesi |
|---|---|---|---|
| Kalabalık | Kişi sayısı değil sermaye ağırlığı | Kalabalık ısısı ve aşırılık | Sermaye ağırlığı doğrudan gözlenemez; türev/akış proxy'leri ayrı ölçülmeli |
| Yön | En az direnç / akıntı | R ∈ [-1,+1] | Direnç tek bir sayı olmayabilir; çoklu ufuk ve likiditeye bağlı |
| Aşırılık | Coşku, dağıtım, zorunlu satış | T ∈ [0,1] | Aşırılık yönsüz tek skora indirgenmemeli |
| Hacim | Zorunlu satış / büyük para | Çaba-başına-sonuç, emilim | Hacim ve fiyat tepkisi birlikte incelenebilir; birikim/dağıtım yönü tek başına çıkarılamaz |
| Haber | Fiyatın haberi önceden iskonto etmesi | Daha sınırlı | Olay zamanı, bilinirlik zamanı ve önceden fiyatlanma ayrılmalı |
| Sabır | Tez geçerliyken pozisyonda kalma | Kademeli ekleme ve izleyen stop | Kullanıcının tek açık pozisyon ve zayıflamada çıkış/yeniden giriş ilkeleriyle uyum ayrıca tasarlanmalı |
| Risk | %0.5–1 işlem riski, %3–4 toplam açık risk, en çok 2x | %1 risk, 2 ATR stop | Bu sayılar kullanıcı tarafından onaylanmış parametreler değildir; kullanıcı tarafından tarif edilen %1.5 portföy risk bütçesiyle de aynı şey değildir |
| Uygulama | Beş Kapı başlığı altında Kapı 0–5 (fiilen altı kapı) | R/T ve kesin eşikler | Her iki dokümandaki eşikler başlangıç taslağıdır, kanıt değildir |

## 4. Güçlü araştırma fikirleri

1. **Sermaye ağırlığı ile sosyal görünürlük ayrımı:** Çok konuşulmak, çok sayıda kişinin pozisyon alması veya büyük sermayenin aynı yönde durması demek değildir. Sosyal dikkat, türev pozisyonlanması ve spot akışı ayrı gözlem kanalları olmalıdır.
2. **Çaba–sonuç verimliliği:** Hacim/işlem aktivitesi artarken fiyatın ilerleme miktarı düşüyorsa piyasa tepkisi değişiyor olabilir. Bu, yönü tek başına söylemez; bir sonraki tepki ve likidite koşullarıyla sınanmalıdır.
3. **Zorunlu satış hipotezi:** Tasfiye/pozisyon küçülmesi ve yüksek aktivite eşzamanlıysa, fiyat etkisinin geçici mi kalıcı mı olduğu incelenebilir. Bu durum otomatik dip veya alım sinyali değildir.
4. **Önceden fiyatlanma:** Haber veya anlatı ortaya çıkmadan önce fiyat, hacim, volatilite ve pozisyonlanma değişmiş olabilir. Olay saati ile ilk kamuya açık bilinirlik saati ayrı tutulmalıdır.
5. **Tez dayanıklılığı ve öz-denetim:** Karşı tez, karar anındaki mevcut bilgiyle kaydedilebilir; sonradan başarıya göre yeniden yazılmamalıdır.
6. **Devam, yorulma ve yeniden güçlenme:** Hareket yalnızca başlangıç/tepe ikiliği değildir. Güçlenme, ilerleme verimliliğinin bozulması, geri çekilme, başarısız devam ve yeniden güçlenme ayrı olaylar olarak etiketlenmelidir.

## 5. Kritik metodolojik sorunlar ve çatışmalar

### 5.1 “Ağırlık” proxy'leri aynı şeyi ölçmez
Funding, open interest, long/short oranı, borsa giriş-çıkışı ve büyük cüzdan hareketleri farklı evrenleri ve davranışları ölçer. OI pozisyonların yönünü tek başına söylemez; funding tek başına tüm piyasa pozisyon dağılımı değildir; borsa akışı gerçekleşmiş alım/satım niyetini doğrudan kanıtlamaz; büyük cüzdan etiketi de sahibin kimliğini veya amacını kesinleştirmez. Her veri kaynağı ayrı semantik ve kalite etiketiyle tutulmalı.

### 5.2 SMA = kalabalığın ortalama maliyeti değildir
SMA yalnızca seçilen pencerenin fiyat ortalamasıdır. Piyasa katılımcılarının gerçek maliyet tabanını, pozisyon boyutunu veya kimin kârda olduğunu vermez. Bu benzetme açıklayıcı metafor olarak kalabilir; gerçek maliyet tabanı gibi kullanılmamalıdır.

### 5.3 Hacim emilimi yön tayin etmez
Yüksek hacim + düşük fiyat ilerlemesi, karşı tarafta likidite/arz-talep etkileşimi olabileceğini düşündürür; bunun birikim mi dağıtım mı olduğu yalnız OHLCV ile belirlenemez. KYD'nin “emilim” kavramı yönsel etiket olmadan tanımlanmalı.

### 5.4 R ve T'nin kavramsal örtüşmesi
KYD'de MACD histogram değişimi hem R hem T'ye giriyor; bu aynı bilgiyi iki ölçüde tekrar sayma riski taşır. T'nin RSI'nın 50'den mutlak uzaklığını kullanması yüksek ve düşük uçları aynı “ısı” altında birleştirebilir. Aşırı alım ve aşırı satım, bağlamı farklı durumlar olarak ayrı tutulmalıdır. Ağırlıklar ve eşikler kalibre edilmiş görünmüyor.

### 5.5 Emir defteri verisi tarihsel ve canlı testte eşdeğer değil
KYD, emir defteri derinliğini yalnızca canlıda kullanacağını, backtest'te kullanmayacağını belirtiyor. Bu durumda tarihsel model ile canlı model farklı bilgi kümeleri kullanır. Karşılaştırılabilirlik için ayrı model sürümleri ve ayrı değerlendirme protokolleri gerekir. Spoofing'i tek duvar indirimiyle yarıya düşürmek de doğrulanmış spoof tespiti değildir.

### 5.6 Zorunlu satıştan dip çıkarımı
Likidasyon artışı dip oluşumunu garanti etmez. Likidasyon zinciri devam edebilir, spot satış baskısı sürebilir veya piyasa daha derin bir rejime geçebilir. “Yarım boyutlu deneme alımı” önerisi veriyle desteklenmeden kullanılmamalıdır.

### 5.7 Sayısal eşikler ve risk parametreleri
Terazi'deki 50 günlük SMA, 7 günde +20%, 10 günlük zaman stopu, 0.5–1% işlem riski ve 3–4% toplam risk; KYD'deki R≥0.35, T≤0.70, T≥0.80, RSI>60, 2 ATR stop, 3 ATR izleyen stop, %25/%25/%50 ekleme gibi değerler dokümanlarda başlangıç hipotezi olarak sunulmuştur. Hiçbiri bu oturumda gerçek piyasa verisiyle doğrulanmadı. Ayrıca kullanıcı ilkesi olan tek açık pozisyon, %99.5 tahsis/%0.5 rezerv ve toplam portföyün %1.5'i risk bütçesiyle otomatik olarak aynılaştırılamaz.

### 5.8 Spot ve türev piyasası ayrımı
Terazi spot coin çerçevesi kurarken funding/OI/likidasyon gibi türev göstergelerini “ağırlık” proxy'si olarak öneriyor. Bu veriler spot fiyat/volume serisine eklenirken venue, instrument, timestamp ve kapsam eşleşmesi gerekir. Spot ve türev verileri aynı ölçüm gibi birleştirilmeyecek.

### 5.9 Kod denetimi sınırı
KYD metninde `kalabalik_doktrini.py` adlı koddan söz ediliyor; dosya bu oturumda sunulmadı. Dolayısıyla bu rapor kodun yeniden denetimi değildir. Önceki kod denetim notları ayrı geçmiş bulgular olarak kalır; kod dosyası yeniden açılmadan bu turda doğrulanmış kod incelemesi iddiası kurulmaz.

## 6. Momentum Radar için proje-özgün sentez adayı

Aşağıdaki yapı iki doktrini kopyalamaz; onların araştırmaya değer fikirlerini Momentum Radar'ın hareket yaşam döngüsü ve MR-19 araştırma ekseniyle yeniden kuran bir tasarım önerisidir. **Henüz IDEA seviyesindedir.**

### Çalışma adı: Piyasa Tepki Mekaniği ve Yük Taşıma Modeli (PTM-YT)

Bir fiyat hareketinin yalnızca yönünü değil, piyasanın aktiviteyi ne kadar verimli fiyat ilerlemesine çevirdiğini, bu tepkinin hangi koşullarda kırılganlaştığını ve hareketin devam/bozulma/yeniden güçlenme olasılığını inceler.

Önerilen ayrı ölçüm katmanları:

- **A — Aktivite/çaba:** quote-volume, base-volume, işlem sayısı, emir akışı; her biri kendi kaynağı ve birimiyle.
- **P — Fiyat tepkisi:** aynı zaman penceresinde volatiliteye ve mümkünse spread/likiditeye göre normalize edilmiş fiyat ilerlemesi.
- **E — Tepki verimliliği:** aktivite başına fiyat ilerlemesi; işaretli yön ve mutlak büyüklük ayrı raporlanır.
- **L — Yüklenme/kalabalıklaşma:** funding, OI değişimi, long/short, spot akışı ve sosyal dikkat gibi kanallar ayrı alt ölçümler olarak tutulur; tek bir “kalabalık” sayısına hemen indirgenmez.
- **F — Kırılganlık:** aktivite artarken tepki verimliliğinin düşmesi, volatilite/likidite bozulması, pozisyon yoğunlaşması ve olumsuz şoklara duyarlılık gibi gözlemler.
- **D — Sönüm/yeniden canlanma:** tepki verimliliği, aktivite ve fiyat yapısının zaman içindeki değişimi; geri çekilme ve yeniden güçlenme ayrı olaylar.

İlk tasarım ilkesi: bu katmanlar tek bir bileşik skor veya otomatik AL/SAT üretmeyecek. Önce her katmanın tanımı, veri bulunabilirliği, gecikmesi, ölçüm hatası ve bağımsız katkısı test edilecek.

### İlk test edilebilir hipotez taslakları

- **PTM-H1:** Aynı volatilite ve likidite rejiminde aktivite artarken fiyat tepki verimliliğinin düşmesi, takip eden pencerede hareketin başarısız olma olasılığıyla ilişkilidir.
- **PTM-H2:** Aktivite artışıyla birlikte türev pozisyonlanma yoğunlaşması, olumsuz fiyat şoklarına tepki asimetrisini artırabilir.
- **PTM-H3:** Sosyal dikkat artışı, spot/türev akışıyla eşleşmediğinde fiyat hareketinin devamına ilişkin zayıf veya yanıltıcı bir sinyal olabilir.
- **PTM-H4:** Zorunlu tasfiye göstergeleri sonrası fiyatın toparlanması, tasfiye verisinin kendisinden çok sonraki spot tepki verimliliği ve likidite yenilenmesiyle ayrışabilir.
- **PTM-H5:** Haber sonrası fiyat tepkisinin büyüklüğü, haberin mutlak olumlu/olumsuz tonundan ziyade haber öncesi fiyatlama ve olay sonrası tepki verimliliğiyle daha iyi açıklanabilir.

Bunlar henüz hipotez kayıtlarına alınmış, önceden kaydedilmiş testler değildir; bu notta tasarım adayı olarak tutulur. Test öncesinde evren, zaman penceresi, baseline, kontrol değişkenleri, falsifikasyon ve örneklem dışı dönem tanımlanmalıdır.

## 7. Kullanıcı ilkeleriyle uyum kontrolü

- +20% günlük UTC kapanış kriteri yalnızca tarihsel vaka etiketi; erken hareket eşiği değildir.
- +1% veya daha küçük hareketler araştırma açısından gözlemlenebilir; sabit alım/satım eşiği değildir.
- Tek açık pozisyon ilkesi korunur. Ajanların paralel aday araştırması, paralel pozisyon anlamına gelmez.
- Açık pozisyonda zayıflama/çıkış, çıkış sonrası izleme ve yeniden güçlenmede yeniden giriş ayrı yaşam döngüsü olaylarıdır.
- Nakit pozisyonu geçerli bir sonuçtur; sürekli piyasada kalma zorunluluğu yoktur.
- %99.5 tahsis, %0.5 rezerv ve %1.5 toplam portföy risk bütçesi araştırma parametreleridir; iki Claude doktrinindeki risk/pozisyon kurallarıyla değiştirilmez.
- OKX CryptoScalp Pro'ya kod, eşik, log, test veya otomatik entegrasyon yapılmaz.

## 8. Sonraki bilimsel iş sırası

1. İki Claude doktrininin kaynak kitap iddialarını gerçek arşiv manifestolarıyla eşleştir; 74 ve 115 kitap sayısını ayrı ayrı doğrula.
2. Her kaynak önermesini kitap/bölüm/sayfa düzeyinde kaynak kanıtına bağla; erişim seviyesini işaretle.
3. Terazi/KYD kavram haritası ve çelişki kaydını tamamla; özellikle “sermaye ağırlığı”, “kalabalık ısısı”, “emilim”, “en az direnç” kavramlarını operasyonel olarak ayır.
4. PTM-YT aday ölçümlerini mevcut Kraken/Binance veri sözleşmesine göre veri bulunabilirliği ve zaman çözünürlüğü açısından denetle.
5. Önce MR-19 ile kesişen tek bir dar hipotez seç; formül, baseline, kontrol, falsifikasyon ve örneklem dışı tasarımını yaz.
6. Başarılı ve başarısız vakalarla birlikte, bağımsız referans hesaplama ve veri kalite kontrollerinden sonra test et.
7. Yalnızca test sonuçları geldikten sonra doktrinin yeni sürümüne geçir; bu nottaki öneriler IDEA/HYPOTHESIS öncesi tasarım statüsündedir.

**Kapanış ilkesi:** Kaynakları kopyalama; mekanizmaları ayrıştır, yeni ölçümler tasarla, yanlışlanabilir kıl ve başarısızlıkları da arşivle.
