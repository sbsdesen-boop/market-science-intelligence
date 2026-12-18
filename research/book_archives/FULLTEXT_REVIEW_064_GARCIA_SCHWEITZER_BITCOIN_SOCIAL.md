# FULLTEXT_REVIEW_064 — Garcia & Schweitzer (2015), Social signals and algorithmic trading of Bitcoin

**Inceleme tarihi:** 2026-12-19
**Eser:** David Garcia, Frank Schweitzer, *Social signals and algorithmic trading of Bitcoin*, Royal Society Open Science 2:150288 (2015). DOI 10.1098/rsos.150288. Chair of Systems Design, ETH Zurich.
**Arsiv dosyasi:** `research/book_archives/1506.01513.pdf`
**Okunan kaynak:** Yayimci acik erisim HTML (royalsocietypublishing.org/doi/10.1098/rsos.150288, CC-BY 4.0). arXiv:1506.01513v2.

**PROVENANCE SINIRI — ONEMLI:** Arsivdeki PDF ACILMADI. Yayimci HTML surumu okundu. Iki surumun icerik esdegerligi dogrulanmadi; sayfa numaralari PDF'e gore verilemedi. Ek materyal (SI) okunmadi — bircok robustness testi SI'de raporlaniyor ve buradan teyit edilemedi.

**Kapsam:** Giris, framework, Results 3.1-3.3, Concluding remarks, Materials and methods 5.1-5.5, Ethics/Data accessibility, kaynakca. Sekiller (Figure 1-5) gorsel olarak incelenmedi; metindeki tarifleri ve Table 1 okundu.

## 1. Veri kaynaklari ve tam sayilar

| Sinyal | Kaynak | Donem / hacim | Zaman damgasi |
|---|---|---|---|
| Fiyat P(t) | CoinDesk BPI, BTC/USD gunluk kapanis | 1 Subat 2011 – 31 Aralik 2014 | 23:59 GMT |
| Islem fiyat (backtest) | **Bitfinex** gercek BTC/USD kuru | ayni | BPI islem gorulebilir degil diye ayri |
| FXVol(t) | bitcoincharts.com, **80 borsa** | >152 milyon BTC | gunluk |
| BCTra(t) | blockchain.info | >55 milyon islem | 18:15:05 UTC, sonraki gun 00:00 GMT'ye yaklasiklandi |
| Dwn(t) | SourceForge Bitcoin istemci indirmeleri | — | gunluk |
| S(t) | Google Trends, **terim** "bitcoin" (topic degil) | — | **+1 gun gecikme, PST vs GMT ~+1 gun daha** |
| TN(t) | Topsy, Bitcoin terimli tweetler | **19.578.671 tweet** | 00:00 GMT 24s pencere |
| TVal(t) | Warriner ve ark. (2013) lexicon, **13.915 lemma** | >50 milyon valence token | gunluk frekans-agirlikli ortalama |
| TPol(t) | LIWC stem + Google Books genisletme, **3463 pozitif / 4061 negatif terim** | >8 milyon token | tweet basina pozitif/negatif oranlarin **geometrik ortalamasi** |

**Kritik olcum notu:** TPol valence'in ikinci bir olcumu DEGIL. Ayni anda pozitif ve negatif oznel icerigin **bir arada bulunmasini** olcer, genel yonelimi degil. Yazarlar bunu acikca ayiriyor.

## 2. Yontem

Analiz donemi 1 Ocak 2014'e kadar (~3 yil); leave-out 2014 (1 yil). **Leave-out donemi dusen BTC fiyatlari ile karakterize.**

Vektor: V(t) = [Ret(t), dFXVol, dBCTra, dDwn, dS, dTN, dTVal, dTPol]

1. **Duraganlik:** ADF p<0.05 VE KPSS p>0.1 ikisi birlikte. Seviyeler duragan degilse birinci fark. Sonra Z-transform.
2. **VAR lag 1.** Tek modelde tum seriler — ikili Granger testlerinin yanlis pozitiflerinden kacinmak icin.
3. **IRF:** ortogonalize birim-kovaryans soklari + **10.000 bootstrap** artik yeniden ornekleme, %95 CI. Boylece hata korelasyonu ve sonlu orneklem birlikte duzeltiliyor.
4. **Robustness:** BIC-optimal lag 2 ile tekrar — niteliksel degisim yok. Monte Carlo permutasyon testi — tutarli. (Ikisi de SI'de, buradan teyit edilmedi.)

Strateji kurali: sign(Ret(t+1)) = sign(s_Y * (Y(t) - Y(t-1))). Combined = cogunluk oyu.

Backtest: her adimda sermayenin **%100'u**, tek varlik, short bir iterasyonla sinirli, odunc alma elde edilen sermayeyle sinirli. Alis/satis/odunc maliyeti esit varsayildi.

## 3. Bulgular

**IRF yonleri:**
- Polarizasyon ve borsa hacmi sokundan **1 gun sonra** getiride pozitif yanit, sonra hizla sonuyor.
- Valence artisi → polarizasyon artisi ve borsa hacmi artisi (gecikmeli).
- **Fiyat dususu → polarizasyon ARTIYOR** (negatif etki): crash'te topluluk anlasmazligi buyuyor.
- Kumulatif IRF: sadece **polarizasyon, valence, FXVolume** %0.1 esiginin ustunde; bir gunde **%0.5'e kadar** etki.

**Table 1 — Sharpe (yillik, Rf=0, 365 gun) ve gunluk ortalama getiri:**

| Strateji | SR | mu_R (%/gun) |
|---|---|---|
| **Combined** | **1.7653** | **0.3229** |
| Polarization | 1.0120 | 0.1779 |
| Momentum | 0.9146 | 0.1625 |
| DJIA | 0.7995 | 0.0345 |
| Valence | 0.6410 | 0.1183 |
| FXVolume | 0.5738 | 0.1082 |
| RSI | -0.1772 | -0.0346 |
| Buy & Hold | -0.7741 | -0.1635 |
| UPD | -0.8990 | -0.1736 |
| Random (10.000) | -1.6590 | -0.0963 |

Wilcoxon testleri (SI) Combined ve Polarization'i en karli olarak dogruluyor. Combined donemin cogunda %100 ustu kumulatif kar.

**Maliyet analizi:** maliyet 0 → %0.3 tarandi. **%0.25 ustunde strateji artik karli degil.** Gun sonu pozisyon zorunlu kapatma kisitiyla bile %0.1 maliyette karli kaliyor.

**Ek testler:** sadece-short > sadece-long (dusen donem beklentisiyle uyumlu). Gunluk getiri lognormal (ML + KS), otokorelasyonsuz, duragan.

## 4. Yazarlarin kendi sinirlari

- Gecmis backtest kari gelecegi garanti etmez.
- **Bu sinyaller traderlar tarafindan benimsenebilir** — piyasa bilgiyi hizla emer (Google Trends ornegi).
- Leave-out **sadece dusen fiyat donemi**; yukselen donemde performans degerlendirilmemis.
- Olceklenebilirlik bilinmiyor; piyasa buyuk hacimli islemlere tepki veren adaptif sistem.
- Algoritmik rezonans / flash crash sistemik riski.
- Borsa kapanmasi veya duzenleme **odunc alma kurallarini degistirebilir**, strateji calismayabilir.

## 5. Iddia kaydi

| ID | Iddia | Kanit durumu | Yanlislama kosulu |
|---|---|---|---|
| GAR-01 | Polarizasyon artisi getiri artisini 1 gun onceliyor | Kaynakta IRF + bootstrap ile destekli, tek varlik/donem | Baska varlik/donemde IRF anlamsizlasirsa |
| GAR-02 | Valence polarizasyonu ve hacmi onceliyor | Kaynakta destekli | Zincir baska donemde kirilirsa |
| GAR-03 | Fiyat dususu polarizasyonu artiriyor | Kaynakta destekli | Ters yon bulunursa |
| GAR-04 | Combined SR 1.7653, %0.32/gun | **Tek leave-out yili, dusen piyasa** | Yukselen/yatay donemde tekrarlaniyorsa genellenir, kirilirsa genellenmez |
| GAR-05 | Maliyet %0.25 ustunde kar yok | Kaynakta taranmis | Gercek spread+slippage+fee bu esigi asarsa strateji olu |
| GAR-06 | Polarizasyon valence'ten farkli boyut | Olcum tanimiyla destekli | Iki olcum yuksek korelasyonlu cikarsa ayrim cokuyor |
| GAR-07 | Search volume (S) ise yaramadi | Kumulatif IRF esik altinda | — |

**Onemli:** GAR-07 ile Challet & Bel Hadj Ayed (arXiv:1403.1715) bulgusu **ayni yonde**: arama hacmi getiriye ek bilgi tasimiyor. Iki bagimsiz calisma, farkli varliklarda, ayni sonuca variyor.

## 6. Momentum Radar icin cikarimlar (hipotez, bulgu degil)

- Motor 2 sadece OBI kullaniyor. Bu calisma **sosyal boyutun** (ozellikle polarizasyon) ek bilgi tasiyabilecegini soyluyor — ama Twitter/Topsy verisi bizim veri-hakki matrisimizde yok.
- GAR-05 maliyet esigi **dogrudan uygulanabilir**: LIQ_DN kohortunun +0.192 lift'i islem karina cevrilirken spread+slippage+fee toplami bu esikle karsilastirilmali.
- Challet'in kelime-secimi uyarisi (gelecek bilgiyi gecmise sizdirma) bizim **post-hoc ozellik secimi** yasagimizin dis kaniti.
- Bu calismanin leave-out'u tek rejim. Bizim LIQ_DN 9/9 iki yonlu rejimde — bu acidan bizim kanitimiz daha genis, ama maliyet testimiz hic yok.

## 7. Siniflandirma

- **Dogrulanmis kaynak gercegi:** makale RSOS 2:150288'de yayimlandi; Table 1 degerleri ve maliyet esigi metinde yazili; veri kaynaklari ve hacimleri belirtildi.
- **Kaynak iddiasi, bagimsiz dogrulanmadi:** SI'deki robustness testleri; stratejinin baska donem/varliklarda calisacagi; olceklenebilirlik.
- **Arastirma hipotezi:** GAR-01..07'nin kripto disi veya farkli donemlere tasinabilirligi.
- **Kabul edilmeyen sonuc:** bu makale bizim herhangi bir kohortumuzu, esigimizi veya islem kuralimizi dogrulamaz. Arsiv PDF'i okunmadi.