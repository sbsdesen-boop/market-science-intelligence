# Agent Knowledge Packet 072 — Garcia & Schweitzer (2015): Social Signals and Bitcoin Trading

**Source:** David Garcia, Frank Schweitzer, *Social signals and algorithmic trading of Bitcoin*, Royal Society Open Science 2:150288 (2015). DOI 10.1098/rsos.150288.
**Archive:** `research/book_archives/1506.01513.pdf`
**Git blob SHA-1:** belirtilmedi (arsiv PDF'i acilmadi)
**Review:** `FULLTEXT_REVIEW_064_GARCIA_SCHWEITZER_BITCOIN_SOCIAL.md`

## Provenance
Hakemli, açık erişim (CC-BY 4.0). Kripto-native ampirik çalışma: BTC/USD, 2011-2014, sosyal + ekonomik sinyaller, maliyet dahil backtest.

**Kapsam sınırı:** Yayımcı HTML sürümü okundu; **arşivdeki PDF açılmadı**, iki sürümün eşdeğerliği doğrulanmadı. Ek materyal (SI) okunmadı — birçok robustness testi SI'de ve teyit edilemedi. Şekiller görsel incelenmedi.

**Veri sınırı:** Topsy tweet servisi ve 80 borsa hacim verisi bizim veri-hakkı matrisimizde yok. Bu packet veri edinme hakkı vermez.

## Concepts and Candidate Mappings
- **Polarizasyon valence değildir.** TPol, tweet başına pozitif/negatif oranların geometrik ortalaması — yönelim değil, **bir arada bulunma**. 3463 pozitif / 4061 negatif terim, >8M token.
- **Sekiz sinyalli tek VAR.** İkili Granger yerine tek model, yanlış pozitifi azaltmak için. ADF p<0.05 VE KPSS p>0.1 birlikte; birinci fark; Z-transform.
- **IRF + 10.000 bootstrap.** Hata korelasyonu ortogonalize şoklarla, sonlu örneklem artık yeniden örneklemeyle düzeltiliyor.
- **Öncelik zinciri:** valence → polarizasyon + borsa hacmi → getiri (1 gün). Fiyat düşüşü → polarizasyon artıyor.
- **Arama hacmi işe yaramadı.** Kumulatif IRF'te S(t) eşik altında; sadece polarizasyon, valence, FXVolume %0.1 üstünde, bir günde %0.5'e kadar.
- **Sharpe (yıllık, Rf=0, 365 gün):** Combined 1.7653 (%0.3229/gün), Polarization 1.0120, Momentum 0.9146, Valence 0.6410, FXVolume 0.5738, RSI -0.1772, Buy&Hold -0.7741, Random -1.6590.
- **Maliyet eşiği:** %0.25 üstünde Combined **karlı değil**. Gün sonu zorunlu kapatmayla %0.1'de hâlâ karlı.
- **Backtest kısıtları:** tek varlık, her adımda %100 sermaye, short bir iterasyon, alış/satış/ödünç maliyeti eşit varsayımı.

## GAR-01 .. GAR-07 — OPEN / NOT TESTED
Review §5. Kaynakta destekli olanlar tek varlık ve tek leave-out dönemiyle sınırlı; hiçbiri bizim verimizde test edilmedi.

- **GAR-01:** polarizasyon artışı getiri artışını 1 gün önceliyor.
- **GAR-02:** valence polarizasyonu ve hacmi önceliyor.
- **GAR-03:** fiyat düşüşü polarizasyonu artırıyor.
- **GAR-04:** Combined SR 1.7653 — **tek yıl, düşen piyasa**; yükselen dönemde test edilmedi.
- **GAR-05:** maliyet %0.25 üstünde kâr yok. **Bizim için en uygulanabilir madde.**
- **GAR-06:** polarizasyon valence'ten bağımsız boyut; yüksek korelasyon çıkarsa ayrım çöküyor.
- **GAR-07:** arama hacmi ek bilgi taşımıyor — Challet (1403.1715) ile aynı yönde bağımsız bulgu.

## Evidence and Action Boundary
Piyasa verisi analizi yapılmadı. Hipotez terfi ettirilmedi. Motor 1 kohort tanımlarında ve Motor 2 olasılık hesabında bu kaynağa dayanan değişiklik yetkilendirilmedi. Sosyal veri toplama hakkı verilmedi.

**Kabul edilmeyen:** bu makalenin bizim kohortlarımızı, eşiklerimizi veya işlem kuralımızı doğruladığı; Sharpe 1.7653'un başka dönem/varlıkta geçerli olduğu; SI testlerinin teyit edildiği; arşiv PDF'inin okunduğu.

## Scientific Audit Addendum — 2026-12-19

### Agent-safe interpretation
- En değerli tek sayı **%0.25 maliyet eşiği**. LIQ_DN'nin +0.192 lift'i işlem kârına çevrilirken spread+slippage+fee toplamı bu eşikle karşılaştırılmalıdır. Kaynak bunu %0.3'e kadar taramış, biz hiç taramadık.
- Leave-out **sadece düşen fiyat dönemi**. Yazarlar bunu açıkça sınır olarak yazıyor. Bizim LIQ_DN 9/9 iki yönlü ileri pencerede — rejim çeşitliliği açısından bizim kanıtımız daha geniş, maliyet açısından daha zayıf.
- GAR-07 + Challet birlikte: **arama hacmi getiriye ek bilgi taşımıyor**, iki bağımsız çalışma, farklı varlıklar. Dikkat hipotezinin "hacim" versiyonu için karşı kanıt.
- Polarizasyon ölçümü bizim elimizde yok. Twitter/Topsy hakkı yok. Bu yüzden GAR-01..03 **test edilemez** durumda; edilebilir gibi sunulmamalı.
- Yazarların kendi uyarısı: sinyaller traderlarca benimsenirse etkisi kaybolur. Bu, prospektif testin gerekçesi.

### Evidence labels
- **Verified:** RSOS 2:150288 yayımı; Table 1 değerleri; %0.25 maliyet eşiği; veri kaynakları ve hacimleri (19.578.671 tweet, 80 borsa, >152M BTC, >55M işlem); lexicon boyutları.
- **Source claim, not independently verified:** SI'deki lag-2 ve permütasyon robustness testleri; lognormal/otokorelasyonsuzluk testleri; Wilcoxon sonuçları; stratejinin genellenebilirliği.
- **Hypothesis:** GAR-01..07'nin başka varlık, dönem ve venue'lara taşınabilirliği.
- **Not established:** bizim verimizde herhangi bir lift; polarizasyonun kripto dışı varlıklarda çalışması; maliyet eşiğinin bugünkü Kraken koşullarında geçerli olması.

### Test contract (prospective only)
GAR-05 için: kohort bazında gerçek spread, tahmini slippage ve fee toplanır; net lift ayrı raporlanır; eşikler testten önce yazılır. GAR-01..03 sosyal veri hakkı olmadan test EDİLEMEZ — hak matrisi güncellenene kadar "veri yok" olarak kayda geçer, tahminle doldurulmaz. GAR-04 için rejim ayrımı zorunlu: ileri-yukarı ve ileri-aşağı pencereler ayrı raporlanır. GAR-06 için iki ölçümün korelasyonu önce ölçülür, ayrım varsayılmaz. Kronolojik walk-forward, dokunulmamış holdout, eşleştirilmiş kontrol, çoklu-test düzeltmesi ve referans sınıfı (base rate) zorunlu. Bu packet geçmiş kripto verisi, backtest veya bot entegrasyonu yetkilendirmez.