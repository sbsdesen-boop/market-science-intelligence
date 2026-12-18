# PARTIAL_REVIEW_065 — Challet & Bel Hadj Ayed (2014), Do Google Trend data contain more predictability than price returns?

**KISMİ OKUMA — TAM METİN DEGIL.** Dosya adi bilerek FULLTEXT_REVIEW degil.

**Inceleme tarihi:** 2026-12-19
**Eser:** Damien Challet, Ahmed Bel Hadj Ayed, arXiv:1403.1715v1 (7 Mart 2014), 15 sayfa, 5 sekil.
**Arsiv dosyasi:** `research/book_archives/1403.1715.pdf`
**Okunan kaynak:** arXiv HTML (arxiv.org/html/1403.1715v1).

**PROVENANCE SINIRI:** Arsivdeki PDF ACILMADI. arXiv HTML surumu okundu; surum esdegerligi dogrulanmadi.

## Okunan / okunmayan bolumler

**OKUNDU:**
- Abstract
- §2 giris paragraflari (lineer otokorelasyon yok, in-sample capraz korelasyon var)
- §2'deki 8 adimli backtest prosedur listesi
- §2.3 Choice of assets
- §2.4 Choice of keywords
- §2.5 Choice of Google Trends data (KISMEN — metin kirpildi)
- §2.8 Compare price returns and GT data as predictors + **Table 2**
- §3 Discussion (KISMEN)

**OKUNMADI:**
- §1 Introduction
- §2.1 Choice of trading strategies
- §2.2 Choice of period of backtest
- §2.6 Choice of the timescale of returns
- §2.7 Choice of parameters
- §2.5'in kalan kismi
- Figure 1, 2, 3 (gorsel)
- Kaynakca ve varsa ek

**Bu yuzden:** model mimarisi, kalibrasyon detaylari, varlik secim kriterleri ve parametre secimi hakkinda hicbir iddia bu incelemeden cikarilamaz. Asagidaki her sey okunan bolumlerle sinirlidir.

## 1. Okunan yontem parcalari

- Varlik evreni: **S&P 100 bilesenleri**. Cok varlikla calisma gerekcesi: merkezi limit teoremi — varlik basina kucuk bir edge, tek varliga yatirmaya gore cok daha hizli gorunur hale gelir.
- Haftalik GT verisi **2013-04-21** tarihinde indirildi.
- Kalibrasyon penceresi **~6 ay**, kayan.
- Tahminci uc tur: sadece GT, sadece gecmis getiri, ikisi birlikte. Ayni non-lineer ogrenme sistemi, sadece girdi degisiyor.
- **Islem maliyeti: 2bps.**

## 2. Table 2 — okunan tek sayisal tablo

| Tahminci | Haftalik getiri (bps) | Haftalik volatilite (bps) | Yillik IR | t-stat |
|---|---|---|---|---|
| GT + returns | 17.1 | 134 | 0.92 | 2.73 |
| returns | 16.9 | 133 | 0.92 | 2.72 |
| GT | 18.3 | 134 | 0.99 | 2.93 |

**Wilcoxon rank-sum p = 0.72** → fark yok.

**ONEMLI NUANS:** GT-only en yuksek skoru aldi (18.3 bps, IR 0.99, t 2.93). Yani tablo "GT daha kotu" demiyor; **"ayirt edilebilir fark yok"** diyor. Ayrica t≈2.7-2.9 nominal olarak anlamli — sifir edge degil. Yazarlarin iddiasi **artimsal deger** hakkinda: GT, fiyatin zaten tasidigi bilgiye bir sey eklemiyor.

Yazarlarin kendi ifadesi (hedged): "the predictors are simply equally useless" — ama bu, edge yok demek degil, GT'nin ek bilgi tasimadigi demek.

## 3. Yanlilik katalogu (okunan bolumlerden)

Bu makalenin en degerli kismi sayilar degil, **backtest yanliliklari listesi**:

1. **Kelime secimi en buyuk sucu.** Gelecek bilgiyi gecmise sizdirmanin en kolay yolu.
2. **Google Sets zamansal sizinti.** 2014'te "finance" ile ilgili kelimeler sorulup 2004 backtest'i yapilamaz. Google Sets'in wayback machine'i yok. Yazarlar bu yuzden **kullanilmamasi gerektigini** soyluyor. Bulunan "debt" kelimesi ornek veriliyor.
3. **Preis ve ark. (2013) "fancy keywords"** (restaurant, color, cancer) — ayni sizinti sinifi.
4. **GT verisi 6 Agustos 2008 oncesi guvenilmez**, birkac ayda bir rastgele guncelleniyordu.
5. **GT surekli revize ediliyor.** Veri tipi 2012'de degistirildi; simdi 0-100 arasi tam sayi.
6. **Arac yanliligi (tool bias):** backtest doneminin cogunda mevcut olmayan agir hesaplama gucu kullaniliyor.
7. Sekiz adimli prosedurun her adimi (strateji, donem, varlik, kelime, olcek, parametre) ayri bir serbestlik derecesi ve ayri bir asiri-uydurma firsati.

## 4. Iddia kaydi (okunan bolumlerle sinirli)

| ID | Iddia | Kanit durumu | Sinir |
|---|---|---|---|
| CHA-01 | GT, gecmis getiriye artimsal onguru katmiyor | Table 2 + Wilcoxon p=0.72 | S&P100, haftalik, tek indirme tarihi |
| CHA-02 | Uc tahminci de ~17-18 bps/hafta, t≈2.7-2.9 | Table 2, 2bps maliyet | Model detaylari OKUNMADI |
| CHA-03 | Kelime secimi en buyuk asiri-uydurma kaynagi | Yazarlarin argumani + Google Sets ornegi | Nicel olcum yok |
| CHA-04 | Google Sets gecmise gelecek bilgisi sizdirir | Yapısal arguman, mantiksal | — |
| CHA-05 | GT 2008-08-06 oncesi guvenilmez, surekli revize | Wikipedia kaynagina atif | Bagimsiz dogrulanmadi |
| CHA-06 | Cok varlik CLT ile edge'i daha hizli gorunur kilar | Istatistiksel arguman | — |
| CHA-07 | Arac yanliligi backtest'i sisirir | Yazarlarin uyarisi | Nicel olcum yok |

## 5. Garcia & Schweitzer (2015) ile birlikte okuma

Iki bagimsiz calisma, farkli varliklar:
- **Garcia:** arama hacmi S(t) kumulatif IRF'te esik altinda. Ise yarayan **polarizasyon** ve valence.
- **Challet:** arama hacmi getiriye artimsal bilgi tasimiyor.

**Sentez (hipotez, bulgu degil):** ham dikkat **hacmi** fiyatin zaten tasidigi bilgiye yakin; **gorus yapisi** (polarizasyon, anlasmazlik) farkli bir boyut olabilir. Bu ayrim iki calismanin hicbirinde dogrudan test edilmedi — bizim icin hipotez.

## 6. Momentum Radar icin cikarimlar

- CHA-03/04/07 bizim **Packet 050 post-hoc yasagimizin dis kaniti**. Ozellikle: ozellik/esik secimini sonuc gordukten sonra yapmak, ayni sizinti sinifina giriyor.
- CHA-01 bizim Motor 2 icin dogrudan uyari: OBI'nin yanina ham dikkat hacmi eklemek beklenen faydayi vermeyebilir.
- CHA-06 bizim kohort yapimizla uyumlu: 1300 ciftlik evren, tek varliga gore edge'i daha hizli gorunur kilar. Bu, evren genisliginin gerekcesi.
- **Bu makale bizim verimizde hicbir sey test etmedi.**

## 7. Siniflandirma

- **Dogrulanmis kaynak gercegi:** Table 2 degerleri ve 2bps maliyet okunan metinde yazili; Wilcoxon p=0.72; varlik evreni S&P100; indirme tarihi 2013-04-21.
- **Okunmadi, iddia edilemez:** model mimarisi, kalibrasyon, parametre secimi, donem secimi, sekil icerikleri.
- **Kabul edilmeyen sonuc:** bu makale "dikkat verisi ise yaramaz" demiyor; "fiyata artimsal katkisi yok" diyor. Bu ikisi ayni sey degil.