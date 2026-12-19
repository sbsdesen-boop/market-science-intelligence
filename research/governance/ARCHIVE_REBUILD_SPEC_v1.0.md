# Archive Rebuild Spec v1.0

**Tarih:** 2026-12-19
**Durum:** BAGLAYICI — yeni ajan oturumu talimati SOHBETTEN degil, BU DOSYADAN okur.

## 0. Bu dosya neden var

2026-12-19'da ajan sandbox'i sifirlandi. 20 review/packet dosyasi (review 066-075,
packet 074-083) ve triage urunleri kayboldu. Sebep: talimatlar sohbette yasiyordu,
is gecici diskte birikiyordu, push kimligi yoktu.

Cozum: talimat repoya tasindi. Sandbox olsa da olmasa da bu dosya okunabilir.

## 1. Kalicilik kurali — ihlal edilemez

- Sandbox GECICIDIR. Push kimligi YOKTUR. Varsayma.
- HER dosyadan sonra, bir sonraki kaynaga gecmeden, dosyanin TAM METNI sohbete basilir.
- Dosya adi ve bayt sayisi metnin basina yazilir.
- 5'lik parti biriktirmek YASAK. Bugun 61 dosya tam bu yuzden gitti.
- Sohbet kalici, disk degil.

## 2. Governans uzlastirmasi

Iki standart CELISMIYOR, farkli artefaktlari yonetiyor:

- `agents/ROLE_PROMPTS.md` -> SOURCE REVIEW'leri yonetir
- `research/governance/PACKET_PRODUCTION_STANDARD_v0.1.md` -> PACKET'leri yonetir

**Review zorunlu icerik (ROLE_PROMPTS'tan):**
1. Kaynak kimligi, kanonik yol, hash, surum/tarih, erisim zamani, hak durumu, incelenen kapsam
2. Uc satirli fonksiyon tablosu: dogrudan alan kaniti / bilimsel yontem ve kavramsal cerceve /
   kesifci fikirler ve analojiler. Her satir: destek, desteklenmeyen, kanit tavani, test durumu, referans
3. Role A raporu: provenance, kimlik, hak, iddia/referans haritasi, bosluklar, durum
4. Role B raporu: kavramlar, olculebilir konstruktlar, yanlislanabilir sorular, kontroller, veri ihtiyaci
5. Role C raporu: madde bazinda PASS/FAIL/NOT TESTED, incelenen kanit, kapsam, reviewer bagimsizlik siniri
6. Orchestrator uzlastirmasi: kabul edilen, sadece hipotez, reddedilen, cozulmemis anlasmazlik, sonraki adim
7. Acik ifade: OHLCV analizi / esik optimizasyonu / islem / OKX degisikligi YAPILMADI

**Packet zorunlu icerik:** 045 sablonu, sekiz bolum, dokuz `^#` satiri.

**Bilinen eksik (retrofit gerekli):** FULLTEXT_REVIEW_064 (Garcia) ve PARTIAL_REVIEW_065 (Challet)
uc-fonksiyon tablosu ve Role A/B/C bolumlerini TASIMIYOR. Bu iki dosya ROLE_PROMPTS'a uymuyor.
Yeniden insadan ONCE veya sonra retrofit edilir; sessizce birakilmaz.

**Reviewer bagimsizligi:** Ayni oturumda yapilan Role C gecisi MEKANIK KONTROLDUR,
bagimsiz degerlendirme DEGILDIR. Oyle etiketlenir. ROLE_PROMPTS bunu acikca yasakliyor:
"do not simulate independence with another role label in the same session."

## 3. Tarihsel veri HOLD durumu — netlestirme

`WF-MR-002` / `TASK-MR002-DOCTRINE`: tarihsel piyasa verisi indirme HOLD, sahip talimat
degistirene kadar.

`LIQ_DN_PROSPECTIVE_TEST_CONTRACT_v1.0` CANLI ileri toplama kullanir — tarihsel arsiv
indirme DEGIL. Celiski YOK. Kraken kisisel kullanim programatik toplama izni MR-P1-002'de kayitli.

Hicbir packet hicbir kohortu, esigi, ufku veya islem kuralini DOGRULAMAZ.
## 4. Numaralandirma

Mevcut numaralar IKI dizinden taranir:
- `research/book_archives/` (*_REVIEW_*.md — FULLTEXT ve PARTIAL)
- `research/agents/` (AGENT_KNOWLEDGE_PACKET_*.md)

Iki listeden maksimum alinir, bir sonraki kullanilir. Dolu numara tekrar KULLANILMAZ.
021 iki dosyada cakisiik — KULLANMA. 043 ve 053 bos — DOLDURMA.

## 5. Yeniden insa envanteri — KESIN

Onekler: `FULLTEXT_REVIEW_` ve `AGENT_KNOWLEDGE_PACKET_`, uzanti `.md`

| Packet | Review | arXiv | Okunacak surum | Sayfa | Kapsam |
|---|---|---|---|---|---|
| 074_THEISSEN_ORDER_FLOW_REGULARITIES | 066_THEISSEN_ORDER_FLOW_REGULARITIES | 1702.04289 | v1 [q-fin.TR] 14 Feb 2017 | 10 | I-IV + refs 1-38; SI yok |
| 075_GOULD_ORDER_FLOW_LONG_MEMORY_FX | 067_GOULD_ORDER_FLOW_LONG_MEMORY_FX | 1504.04354 | v2 [q-fin.TR] 22 Oct 2015 | 38 | 1-7 + Ek A/B/C + refs 1-72; Tablo 1-4 |
| 076_GUASONI_MAYERHOFER_LIMITS_OF_LEVERAGE | 068_GUASONI_MAYERHOFER_LIMITS_OF_LEVERAGE | 1506.02802 | v2 [q-fin.PM] 18 Feb 2016 | 42 | 1-6 + Ek A-E + refs 1-113; TEORIK |
| 077_GARCIA_BITCOIN_SOCIO_ECONOMIC_BUBBLES | 069_GARCIA_BITCOIN_SOCIO_ECONOMIC_BUBBLES | 1408.1494 | v1 [physics.soc-ph] 7 Aug 2014 | 28 (16 ana + 12 ESM) | 1-4 + ESM S1-S7 + refs 1-40 |
| 078_PERZINA_SWART_MARKET_MAKERS | 070_PERZINA_SWART_MARKET_MAKERS | 1612.00981 | v1 [q-fin.MF] 3 Dec 2016 | 14 | 1-3 + refs; TEORIK |
| 079_GONCALVES_QUANTUM_NEURAL_NETWORKS | 071_GONCALVES_QUANTUM_NEURAL_NETWORKS | 1508.06586 | v1 26 Aug 2015 | — | Quantum Econophysics; FINANS, saf quant-ph degil |
| 080_GOULD_QUASI_CENTRALIZED_LIMIT_ORDER_BOOKS | 072_GOULD_QUASI_CENTRALIZED_LIMIT_ORDER_BOOKS | 1502.00680 | v2 | 43 | 067'nin companion'i |
| 081_CRISAFI_MACRINA_DARK_POOL_MARKET_MAKING | 073_CRISAFI_MACRINA_DARK_POOL_MARKET_MAKING | 1502.02863 | v1 | 27 | dark-pool envanter kontrolu |
| 082_LAUB_TAIMRE_POLLETT_HAWKES_PROCESSES | 074_LAUB_TAIMRE_POLLETT_HAWKES_PROCESSES | 1507.02822 | v1 | — | Hawkes survey; self-exciting |
| 083_BORGE_HOLTHOEFER_TRANSFER_ENTROPY_COORDINATION | 075_BORGE_HOLTHOEFER_TRANSFER_ENTROPY_COORDINATION | 1507.06106 | v1 | 46 (16 ana + 30 SI) | Science Advances 2(4) e1501158 |

**070/078 dosya adinda STIGLER_LUCKOCK YOK.** Onlar ortak yazar degil, ozette atif yapilan
onceki mucitler (Stigler 1964, Luckock 2003). Yazarlar: Vit Perzina, Jan M. Swart.
Bilgi review govdesinde "atif yapilan onceki mucitler" olarak kalir.

**1612.00981 provenance notu:** arsiv PDF (v1) basligi "How many market makers does a market need?";
guncel arXiv metadata "How much market making does a market need?" (v2, "Changed the title").
Okunan surumun basligi kullanilir, fark kaydedilir.

**1506.02802 kaynak artefakti:** giriste cozulmemis atif anahtarlari ([]MR0469196 vb.) ve
referans listesinde cift kayitlar var. Uydurma referans URETILMEZ, artefakt not edilir.

**Bayt hedefleri (referans, aralikta kalmak yeterli):**
review 066~12912 067~13372 068~13421 069~14069 070~13700
packet 074~5753 075~6145 076~6090 077~6497 078~6650 083~7988
review 075~15960

Parti 2 (079-083) icin ayrintili okuma kaydi elimizde YOK — sifirdan okunur, ayni disiplinle.

**ZATEN MEVCUT, tekrar okunmaz:** 1506.01513 -> PACKET_072; 1403.1715 -> PACKET_073 + PARTIAL_REVIEW_065
## 6. Mekanik kapilar — CALISTIR, iddia etme

Her dosya icin olc ve ciktiyi goster:
- bayt > 0; packet aralikta (review <=30KB -> 4000-8000; >30KB -> 6000-12000)
- `^#` sayisi = 9 (packet)
- "OPEN / NOT TESTED" >= 1
- dogru review dosya adi packet icinde geciyor
- uydurma referans `[[n]]` = 0
- python kod blogu = 0
- CJK `[\u3000-\u9FFF]` = 0
- kismi okumaysa PARTIAL_REVIEW adi + "KISMI OKUMA" banner'i
- dort baslik alani: Source / Archive / Git blob SHA-1 / Review
- uc-fonksiyon tablosu review'da VAR (ROLE_PROMPTS)

Bayt TESLIMDEN ONCE olculur. Tahminle yazip sonra kirpmak yasak.

## 7. Korunan yollar — DOKUNMA

- `MomentumRadarCollector/**` (kod ve logs)
- `QuANN_Forecast/**` (kod ve logs)
- `research/methodology/LIQ_DN_PROSPECTIVE_TEST_CONTRACT_v1.0.md` (imzali, cutoff 2026-12-18T23:02:39Z)
- Kohort tanimlari, esikler, ufuk, motor kodu
- OKX CryptoScalp Pro (hicbir sekilde)

## 8. Dogrulama kaynagi

`git show origin/main:<yol>` veya `git ls-tree -r -l origin/main` — GIT OBJESI yetkilidir.
`raw.githubusercontent.com` CDN ~5 dk onbellek tutar, BAYAT okuyabilir.
Konsol echo'su dosya icerigi degildir; bayat echo'dan bozulma iddia edilmez.

## 9. Dosya guvenligi

- Yollar absolute veya `__file__`-relative. CWD'ye bagli yol YASAK.
- Okuma basarisizsa YAZMA satirina gelinmez. Icerik guard'i + throw.
- Uzun metinler parca parca yazilir, her parcanin bayti olculur.
- main gecmisi yeniden yazilmaz; duzeltme ileri commit ile olur.

## 10. Baslangic komutu (yeni ajan oturumu icin)

Sahip tek satir yapistirir:

    research/governance/ARCHIVE_REBUILD_SPEC_v1.0.md dosyasini oku ve uygula.
    Ilk kaynak 1702.04289. Her dosyadan sonra tam metni sohbete bas.

Geri kalan her sey bu dosyada. Sohbet hatirasina guvenilmez.
## 11. KAPSAM GENISLEMESI — v1.1 (2026-12-19, sahip talimati)

Sahip: "butun kitaplar elden gecsin." §5'in 10 kaynaklik siniri KALKTI.

### 11.1 Yeni kapsam
Arsivdeki TUM tekil kaynaklar. Envanter: 426 dosya, 378 ham okunmamis,
41 kopya -> **337 tekil**. Kirilim: 244 arXiv + 68 Gutenberg kitap + 25 diger.
Kopya " (1)" ekleri ayri kaynak sayilmaz, DUPLICATE olarak isaretlenir.

### 11.2 Her dosya bir disposition alir — hicbiri sessiz gecilmez
- **REVIEWED** — tam/kismi okundu, review + packet uretildi
- **OFF_DOMAIN** — alan disi. Gerekce ZORUNLU (kategori + tek cumle).
  Ornek: math.AG Hodge modules, sayilar teorisi Chowla, quant-ph self-adjoint.
  Bunlara review/packet URETILMEZ. Uydurma ilgi alani yazilmaz.
- **UNREADABLE** — metin katmani yok / erisilemiyor. Gerekce zorunlu.
- **DUPLICATE** — kanonik kopya zaten REVIEWED. Hangi dosya oldugu yazilir.
- **ALREADY_DONE** — mevcut packet var. Packet numarasi yazilir.

OFF_DOMAIN bir KACIS degil, mesru sonuctur. Orneklemde 65 arXiv makalesinin
13'u saf matematikti (~%20). 244'e yayilirsa ~50 dosya. Onlari okumak sifir
deger uretir; ama kayit altina almak zorunludur.

### 11.3 Sira
1. §5'teki 10 kaynak (mevcut envanter, sirayla) — 2'si bitti
2. Kalan YUKSEK ilgili arXiv (emir akisi, likidite, dikkat-bulasma, fonlama/ag)
3. **68 Gutenberg kitap** — tarihsel finans/iktisat; ROLE_PROMPTS uc-fonksiyon
   tablosu burada ozellikle onemli: tarihsel metin modern kripto kaniti DEGIL
4. ORTA ilgili
5. DUSUK ilgili
6. OFF_DOMAIN adaylari — hizli triage, toplu disposition

### 11.4 Triage hizi
OFF_DOMAIN elemesi icin tam PDF okuma gerekmez. arXiv API kategori + ozet
yeterli; CAGRI BASINA EN FAZLA 20 ID (50 kirpiliyor). Gutenberg icin pg<ID>
sayfa basligi/konusu yeterli. Bir oturumda ~20-50 dosya triage edilebilir.
Tam okuma gerektiren kaynaklarda tempo 2 kaynak/oturum'dur (olculmus).

### 11.5 Ledger — her disposition kayda gecer
Dosya: `research/governance/ARCHIVE_DISPOSITION_LEDGER.jsonl` (append-only)
Her satir tek JSON:

    {"file":"1401.5654.pdf","canonical":"1401.5654.pdf","disposition":"OFF_DOMAIN",
     "reason":"math.AG - mixed Hodge modules, cebirsel geometri, finans ilgisi yok",
     "category":"math.AG","review_file":null,"packet_file":null,
     "review_bytes":null,"packet_bytes":null,"read_source":null,
     "ts_utc":"...","session":"..."}

REVIEWED satirlarinda review_file/packet_file/bytes/read_source DOLU olur.
Bilinmeyen alana null yaz, uydurma. Bu dosya sahibin denetim yuzeyidir.

### 11.6 Dur kosullari (degismedi)
DUR: mekanik kapi FAIL; korunan yol degismesi gerekiyor; kapsam disi karar.
DURMA: kaynak okunamiyor (UNREADABLE yaz, atla); alan disi (OFF_DOMAIN yaz,
atla); zaten yapilmis (ALREADY_DONE yaz, atla). Onay bekleme, devam et.

### 11.7 Kalicilik kurali §1 GECERLI
Her REVIEWED dosyadan sonra tam metin sohbete basilir. OFF_DOMAIN/DUPLICATE/
UNREADABLE satirlari ledger'a yazilir ve sohbette ozet tablo olarak verilir
(tam metin gerekmez, ortada metin yok).

### 11.8 Throughput gercegi
Tam okuma + tam metin basimi ile ~2 kaynak/oturum. 287 ilgili kaynak ->
~144 oturum. Push kimligi olsaydi basim gerekmez, tempo ~3 kat artardi.
Bu bir tahmin degil, bu oturumda olculmus orandir. Sahip bilgilendirildi.