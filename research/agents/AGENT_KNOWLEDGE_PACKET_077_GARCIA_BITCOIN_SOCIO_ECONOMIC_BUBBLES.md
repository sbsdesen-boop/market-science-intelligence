# Agent Knowledge Packet 077 — Garcia et al.: Bitcoin Socio-Economic Feedback Cycles (2010–2013)

**Source:** David Garcia, Claudio J. Tessone, Pavlin Mavrodiev, Nicolas Perony, *The digital traces of bubbles: feedback cycles between socio-economic signals in the Bitcoin economy*, arXiv:1408.1494v1 [physics.soc-ph] (7 Ağustos 2014).
**Archive:** `research/book_archives/1408.1494.pdf`
**Git blob SHA-1:** `d3e721eef4239856b5a3cb54b2e3bb8c33641a86`
**Review:** `FULLTEXT_REVIEW_069_GARCIA_BITCOIN_SOCIO_ECONOMIC_BUBBLES.md`

## Provenance
Ekonofizik / sosyal sistemler; v1 preprint, dergi referansı v1'de yok. **Bu packet review'dan üretildi (packet_from_review); PDF yeniden okunmadı.** Dayanak okuma: arşiv PDF'i 28/28 sayfa (16 ana + 12 ESM), Bölüm 1–4 + kaynakça 1–40 + ESM S1–S7. Şekiller görsel incelenmedi; değerler basılı metinden. Dayanak veriler yazarlarca 2013'te halka açık kaynaklardan indirilmiş (blockchain, Google Trends, Topsy, Facebook, bitcoincharts, SourceForge, stats.grok.se); tarafımızdan hiçbir veri indirilmedi. Role C aynı oturumda mekanik kontroldür, bağımsız değildir. Bu, 072'deki Garcia–Schweitzer (1506.01513) çalışmasından FARKLI bir makaledir.

## Concepts and Candidate Mappings
- **İki pozitif geri besleme döngüsü:** sosyal döngü P→S 0,386; S→W 0,243; W→P 0,100. Benimseme döngüsü P→S; S→U 0,158; U→P 0,137. Durağan farklar üzerinde VAR(1). Dış uyaran olmadan balon üretebilen mekanizma — ama Granger-öngörü, nedensellik DEĞİL.
- **Negatif arama→fiyat ilişkisi:** S→P −0,233 (p 2,3e−11). En büyük 4 günlük düşüşün 3'ünü önceki günün 1./4./8. en büyük arama sıçraması önceler. Örneklem çok küçük (4 olay); genelleştirilemez, desen olarak kaydedilir.
- **Vekil ve market sağlamlığı:** döngüler Wikipedia/Facebook/blokzincir-kullanıcı vekilleriyle ve EUR/CNY marketleriyle korunur. HAM ADRESLER U→P 0,040 (p 0,18) anlamsız → kullanıcı kimlikleme (çok-girdi birleştirme + tek-kullanımlık change adresi, muhafazakâr etiketleme) ölçümün kendisini değiştirir.
- **Dönem koşulluluğu:** döngüler P3'te (2012 sonu–2013) var, P1+P2'de YOK. İki açık rakip hipotez: yeni ortaya çıkma mı, yoksa P3 veri bolluğunun SNR artışı mı. Yazarlar seçmez; biz de seçmeyiz.
- **Maliyet tabanı:** günlük hash / üretilen BTC × 0,5 W per MHash/s × 0,15 USD/kWh. Fiyat neredeyse hep üstünde; iki temas (≈18 Eki 2011; 28 Kas 2012 halving) dönemleri ayırır. Sabit GPU verimliliği + sabit elektrik fiyatı varsayımı — ASIC çağına taşınamaz.
- **Ölçüm disiplini şablonu:** ADF+KPSS ile I(1) tespiti, fark alma, HAC düzeltmesi, 10000 bootstrap, Bonferroni (%97,5→%95); Google Trends haftalık+günlük dikişinin sentetik serilerde doğrulanması (Brownian <%0,2; beyaz/pembe gürültü <%0,05 varyans kaybı).

## GAB-H1 & GAB-H2 & GAB-H3 — OPEN / NOT TESTED
(Bkz. Review 069, Role B.) H1: modern kriptoda fiyat↔arama↔söylenti↔benimseme pozitif döngüleri durağan farklar üzerinde VAR ile saptanır ve vekil/market değişimlerinde dayanıklıdır. H2: aşırı arama sıçramaları büyük negatif getirileri permutasyon null'undan fazla önceler; eşikler quantile olarak ÖNCEDEN bildirilir, optimize edilmez. H3: fiyat marjinal üretim maliyeti tabanının altında uzun kalmaz; taban modern donanım/ücret için YENİDEN türetilir. Test için borsa fiyat/işlem (hak-kapılı), sosyal akış, revizyon-notlu arama trendleri, sezgisel-notlu zincir verisi gerekir. Tarihsel indirme HOLD (WF-MR-002). Hiçbiri bizim verimizde test edilmedi.

## Evidence and Action Boundary
Piyasa verisi analizi YAPILMADI. OHLCV analizi, sinyal/eşik optimizasyonu, işlem, OKX değişikliği YOK. Hiçbir kohort, eşik, ufuk veya işlem kuralı DOGRULANMADI. Kanıt tavanı: örneklem-İÇİ VAR bulgusu; holdout yok, dolayısıyla "geleceği öngörüyor" okuması YASAK. 2010–13 katsayıları (0,386; 0,243; 0,100; −0,233) modern çok-borsalı/türevli rejime mekanik taşınamaz. Arama sıçraması doğrulanmış işlem sinyali DEĞİLDİR. Bot entegrasyonu yok; korunan yollara dokunulmadı.
## Scientific Audit Addendum — 2026-12-19

### Agent-safe interpretation
- Kanıt tabanı Mt. Gox referanslı, 2010–2013, tek borsa ağırlıklı. Mt. Gox'un kendi çöküşü ve fiyat artefaktları bu evrenin içindedir; borsa-özgül etkiler ayrıştırılmamıştır.
- P3 rekonstrüksiyonu örneklem-İÇİ uyumdur: ρ fiyat 0,8422; W 0,6155; S 0,6838; U 0,2261. Tartışmadaki "gelecek düzeyleri doğru kestirir" ifadesi holdout'suz bu uyuma dayanır. ρ=0,2261'e "accurate" denmesi cömerttir (ρ²≈%5).
- Ana metin/ESM gerilimi: ana metin artıklar için "yapısal eksik yok" der; ESM Fig S5 Shapiro-Wilk normalliği REDDEDER. İkisi de kaydedildi, sessizce uzlaştırılmadı.
- Kaynak artefaktları korundu: "Due do" (p10), "nee dnot" (p4) basılı yazım hataları; ESM'de fi/fl ligatür düşmesi ÇIKARMA artefaktı (kaynak hatası değil); "üç dönem (Fig. 1b)" çapraz-referans belirsizliği. Uydurma düzeltme yapılmadı.
- Medya aracılığı (P→S) ve deflasyonist arz kanalı yazar HİPOTEZİDİR, ölçüm değil. Çöküşler dış olaylara atfedilir; döngüler yükselişi açıklar, çöküşü açıklamaz.

### Evidence labels
- **Verified (kaynak içi):** Tablo 1–2 ve S1–S7 sayıları; VAR katsayı anlamlılıkları (örneklem içi); vekil/market sağlamlık desenleri; dikiş yöntemi doğrulaması; P1+P2'de döngü yokluğu.
- **Source claim:** piyasa değeri ~277K→>14B USD ve Google arama >%10.000 artış [5,6]; madencilik ~7e19 FLOPS ≈ top500'ün ~300 katı [38]; önceki dönem Wikipedia bulgusu [17].
- **Hypothesis:** GAB-H1/H2/H3; medya aracılığı; deflasyonist arz kanalı; arama-sıçraması öncülü; maliyet tabanının bugüne transferi; her modern-kripto transferi.
- **Not established:** nedensel tanımlama, örneklem-dışı tahmin performansı, 4 olaydan genelleme, 2013 sonrası rejim geçerliliği, vekil kapsama hatalarının nicelendirilmesi (Topsy örnekleme, sezgisel kullanıcı hatası).

### Test contract (prospective only)
Sinyal tanımları (P/S/W/U ve vekilleri), durağanlık testi, VAR lag seçimi, arama-sıçrama quantile eşiği, ufuk ve metrikler ÖNCEDEN bildirilir; her özellik yalnız kesim anından önce gözlenmiş olaylardan hesaplanır; kronolojik walk-forward + dokunulmamış holdout; permutasyon/surrogate null'lar, Bonferroni veya eşdeğer çoklu-test düzeltmesi, HAC hatalar; borsa/vekil/rejim ayrımları ve gecikme raporlanır. Google Trends revizyon/normalizasyonu açıkça not edilir (proje-içi 065 kataloğuna çapraz-not). Kaynak katsayıları mekanik taşınmaz. Bu packet tarihsel kripto verisi, backtest veya bot entegrasyonu YETKİLENDİRMEZ; canlı ileri toplama ayrı sahip yetkisine tabidir (WF-MR-002 HOLD'u sürer).