# Agent Knowledge Packet 067 — F. Straker (1904; 3rd ed. 1920): The Money Market

**Source:** F. (Frederick) Straker (1863–1941), *The Money Market*. Methuen & Co. Ltd., London. İlk yayın Haziran 1904; ikinci baskı Ocak 1911; incelenen baskı 1920.
**Archive:** `research/book_archives/pg61605-images.html`
**Git blob SHA-1:** `32f8c80d8f42cc82e417b24b0a7aff822f47c1b3` (review başlığından alındı)
**Review:** `FULLTEXT_REVIEW_003_STRAKER_1904.md` (39965 bayt)

## Provenance
Tarihsel ders kitabı / uygulayıcı anlatımı: Britanya para piyasası ve bankacılık sistemi. Modern ekonometrik çalışma değil.

**Kapsam sınırı:** Künye, içindekiler, 14 bölümün tamamı, "The Gold Reserve" eki ve ilgili son bölümler incelendi. **Dizin ayrı kodlanmadı.** İddia kodlaması ilk tur.

**Baskı-veri uyumsuzması:** İncelenen baskı 1920, ancak veri örneklerinin çoğu 1902–1903'e ait. Sayısal karşılaştırmalar (1892–1902 Britanya bankaları) güncel benchmark değildir.

**Aktarım sınırı:** Altın standardı kuralları, banka rezerv oranları ve 1903 sayısal eşikleri kriptonoya doğrudan taşınamaz.

**İlgili karşılaştırma packet'ı (tekrarlanmaz):** `AGENT_KNOWLEDGE_PACKET_003_v0.1.md`.

## Concepts and Candidate Mappings
Ana katkı **likiditenin sistem görünümü**: para piyasası tek nakit havuzu değil, bilançolar ağıdır. Dört şey ayrılır: (1) sistemde bir yerde var olan fon, (2) katılımcının şimdi erişebildiği fon, (3) muhasebede likit etiketli varlık, (4) stres altında kabul edilemez kayıp olmadan nakde çevrilebilen varlık.

**İddia kaydı (ST01–ST14, review §3; etiketler yükseltilmedi):**
- **ST01 (T/H):** Likidite kurum ve bakiye ağıdır. Düğüm/akış özelliklerinin hacim ve volatilite üzerine artımsal açıklaması test edilir.
- **ST02 (T/H):** Bakiyelerin nerede durduğu toplam arzdan önemli olabilir. Gizli borsa bakiyeleri çıkarımla doldurulmaz.
- **ST03 (T/H):** Kısa vadeli fonlama çekilmesi aracıları acil likiditeye zorlar. Fonlama kısıtları çoğunlukla gizildir.
- **ST04 (T/H):** Sözleşmesel çağrılabilir kredi streste geri ödenemeyebilir.
- **ST05 (T/H):** Varlık kalitesi ve çevrilebilirlik muhasebe etiketinden önemlidir.
- **ST06 (T/H):** Tek teminat sınıfı veya az borçluda yoğunlaşma kırılganlığı artırır. Kamu verisi faydalanıcı sahipliği göstermeyebilir.
- **ST07 (H):** Kamu nakit akışı zamanlaması fonlamayı sıkılaştırabilir. Kripto unlock/funding aynı mekanizma varsayılmaz.
- **ST08 (T/H):** Merkezî rezerv tek arıza noktası olabilir. Bir CEX merkez bankası değildir.
- **ST09 (T/H):** Netleştirme brüt nakit ihtiyacını azaltır. Borsa içi netleştirme kamu OHLCV'sinden yeniden kurulamaz.
- **ST10 (T/H):** Getiri farkı sermaye çeker, basis riski koşuluyla.
- **ST11 (T/H):** Finansal haber bütün olarak okunduğunda yararlıdır.
- **ST12 (T/H):** Yayımlanmış fiyat ince piyasada yürütülebilir olmayabilir.
- **ST13 (H):** Rekabet risk almayı ve rezervde eksik yatırımı teşvik edebilir. Özel teşvikler spread'den çıkarılamaz.
- **ST14 (T/H):** Alacak yaratmak dış uzlaşma varlığı çekmek değildir. İç transferler çift sayılmaz.

**Ölçüm aileleri (L01–L06, review §7):** likidite konumu/transfer haritası; yürütülebilir vs görüntülenen likidite; fonlama-derinlik eşleşmesi; absorpsiyon ve toparlanma; stres koşullu fonlama erişimi; bilgiden likiditeye zaman çizelgesi. Kompozit skor yok.

**İç gerilimler (C01–C05, review §4):**
- **C01:** Merkez bankası mevduatı bolluk da korku da gösterebilir. Değişkenin işareti rejime bağlıdır.
- **C02:** "Call money" her zaman likit değildir. Yasal vade, beklenen geri ödeme ve stres-yürütülebilirlik ayrı alanlardır.
- **C03:** Yüksek rezerv oranı sağlamlık garantisi değildir; oran değil ağ ve stres senaryosu ölçülür.
- **C04:** Yüksek takas aktivitesi likiditeyle aynı şey değildir.
- **C05:** Daha fazla fonlama likiditeyi iyileştirebilir veya kırılganlığı artırabilir. Yüksek OI/hacim kendiliğinden iyi ya da kötü değildir.

## ST-H1 .. ST-H7 — OPEN / NOT TESTED
Review §8. Sıfır karşılaştırması kaynakta tanımlı; hiçbir eşik belirlenmemiştir.

- **ST-H1:** Perpetual'da fonlama/pozisyon bozulması ardından yürütülebilir derinlik düşer veya spread açılır. **Sıfır:** volatilite ve piyasa geneli ötesinde artımsal ilişki yok.
- **ST-H2:** Agresif akış sonrası derinlik yenilenmesi kalıcı absorpsiyonu geçici likiditeden ayırır. **Sıfır:** başlangıç derinliği ve hacim ötesinde bilgi yok.
- **ST-H3:** Spot/perpetual ayrışması + derinlik bozulması daha kırılgan hareketleri tanımlar. **Sıfır:** spot-only baseline'a iyileşme yok.
- **ST-H4:** Yüksek OI + düşen derinlik streste daha büyük ters etkiyle ilişkilidir. **Sıfır:** OI-derinlik etkileşimi yok.
- **ST-H5:** Funding uzlaşma pencereleri spot spread/derinlikte tekrarlanabilir etki yapar. **Sıfır:** gün-içi kontrolünden sonra döngü etkisi yok.
- **ST-H6:** Venue'lar arası likidite ayrışması başarısız devamda daha sıktır. **Sıfır:** eşleştirilmiş kontrollere göre fark yok.
- **ST-H7:** Likidite + haber/sosyal bilgi erken sınıflamayı iyileştirir. **Sıfır:** örneklem dışı artımsal iyileşme yok.

## Evidence and Action Boundary
Piyasa verisi analizi yapılmadı. Hipotez terfi ettirilmedi. Review §11: hiçbir Straker oranı veya tarihsel eşik kripto kuralına yükseltilmedi; işlem sinyali, emir, strateji değişikliği veya OKX CryptoScalp Pro entegrasyonu yetkilendirilmedi.

**Reddedilen (review §6):** tarihsel rezerv oranlarının kripto eşiği sayılması; altın noktaları/Bank Rate kurallarının kripto mekaniği sayılması; büyük borsanın son merci borç verici varsayılması; görüntülenen derinliğin her zaman yürütülebilir veya tüm görünür likiditenin bağımsız sayılması; kitabın kârlı sinyal veya evrensel eşik kurduğu iddiası.

**Veri hakkı sınırı (review §10, aynen taşınır):** Phase 0.3 kayıtlarına göre veri hakkı çıkış kapısı geçilmemiştir. Binance Vision arşivi bu kullanım için hak beklemededir. Binance kamu Spot REST teknik olarak erişilebilirdir, ancak amaçlanan tarihsel araştırma, saklama ve yayın koşulları inceleme altındadır. Massive erişimi bazı eski dönemlerde yetki sınırlıdır; 2016–2026 kapsaması sürekli değildir. İzin verilen yol belgelenene kadar ham tarihsel veri toplu alınmaz veya kalıcılaştırılmaz. Bu review yalnızca arşiv kitabı ve seçilmiş literatürü kullandı; Binance veya Massive uçlarına çağrı yapmadı.

## Scientific Audit Addendum — 2026-12-18

### Agent-safe interpretation
- Ders: likidite bir nicelik değil, belirli zamanda ve stres düzeyinde kabul edilemez fiyat etkisi olmadan ağ üzerinden değer transfer edebilme koşullu yeteneğidir.
- C01 en kritik uyarıdır: aynı bilanço kalemi sakin ve stresli rejimde zıt anlam taşır. Tek bir proxy'nin (stablecoin arzı, borsa bakiyesi, OI) yükselişi kendiliğinden boğa veya ayı okuması değildir.
- ST03/ST13 gizil değişkenlere dayanır: piyasa yapıcının fonlama kısıtı ve teşvikleri kamu defterinde görünmez. Çıkarılan niyet unknown kalır.
- Review §5'teki çalışmalar **Straker'in içeriği değil**, dış çapraz kontroldür: Brunnermeier-Pedersen (2009) fonlama ve piyasa likiditesinin birbirini besleyip spiral ürettiğini modeller, kripto kurumlarının aynı olduğunu göstermez; Gorton-Metrick (2012) repo krizinde teminat-fonlama geri beslemesini gösterir, perpetual modeli değildir; Brauneis ve diğerleri (2022) BTCUSD likiditesinin aynı borsa geçmişi, kripto geneli likidite, volatilite ve transfer ücretleriyle ilişkili, geniş finansal piyasa likiditesiyle örneklemde ilişkili olmadığını bildirir; Ruan-Streltsev (2024 sürümü) perpetual'ın spot hacmi artırırken spread açtığını bildirir, working paper'dır; Angerer ve diğerleri (2025) venue'ya özgü ölçümü destekler, evrensel eşik kurmaz; Lim (2026) ve Ahmed (2026) SSRN ön baskılarıdır, yeniden üretilmesi gereken aday vakalardır.

### Evidence labels
- **Verified:** Methuen yayımı; ilk yayın Haziran 1904, ikinci baskı Ocak 1911, incelenen baskı 1920; yazar kimliği; 14 bölüm ve Gold Reserve ekinin arşivde bulunduğu; ST01–ST14 iddialarının metinde geçtiği.
- **Source claim, not independently verified:** politika duyurularının krizleri hızla yatıştırdığı; Londra'nın benzersiz merkezîliği; window dressing'in yaygınlığı (yazar evrensel varsayılmaması gerektiğini kendisi söyler); altın rezervi tartışmasındaki nedensel atıflar.
- **Hypothesis:** ST-H1..ST-H7 ve L01..L06.
- **Not established:** yön tahmini, öncü sinyal, eşik, nedensellik, kripto genellemesi, venue ve rejimler arası taşınabilirlik; borsa içi netleştirmenin kamu verisinden yeniden kurulması.

### Test contract (prospective only)
Her ST-H için tam formüller, olay pencereleri, örneklem evreni, veri hakları, baseline'lar, kontroller ve yanlışlama kriterleri testten önce yazılır. Kaynakta belirtilen kontroller zorunludur: venue, varlık, gün-içi saat, volatilite, BTC rejimi, olay örtüşmesi, emir büyüklüğü, spread, snapshot gecikmesi, funding büyüklüğü, quote para birimi, çoklu test düzeltmesi. Eşikler yalnızca eğitim verisinde belirlenir; her özellik yalnızca o ana kadar gözlenmiş olaylardan hesaplanır; kronolojik walk-forward ve dokunulmamış holdout kullanılır. Referans sınıfı (base rate) her kohort için kayda geçer. Spot ve perpetual ayrı tutulur, zaman damgaları hizalanır; görüntülenen derinlik ile gerçekleşen slippage ayrı ölçülür. Paneller bağımsız katkısı gösterilene kadar tek kompozit skorda birleştirilmez. Yeni MR modül numarası atanmaz; master roadmap ve modül sicili kontrol edilmeden numara eklenmez. Veri hakkı çıkış kapısı geçilmeden ham tarihsel veri toplu alınmaz. Bu packet geçmiş kripto verisi, backtest veya bot entegrasyonu yetkilendirmez.