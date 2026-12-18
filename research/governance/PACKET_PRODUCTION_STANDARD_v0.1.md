# Packet Production Standard v0.1

**Date:** 2026-12-18
**Scope:** research/agents/AGENT_KNOWLEDGE_PACKET_*.md uretimi ve dogrulamasi
**Status:** Active. Sohbet icinde verilen ad-hoc talimatlarin yerine gecer.

## 1. Sablon kilidi
Referans: `AGENT_KNOWLEDGE_PACKET_045_YURA_BROWNIAN_PARTICLE_FDR.md`
Sekiz bolum, ayni sira ve ayni adlar:
1. `## Provenance`
2. `## Concepts and Candidate Mappings`
3. `## <SRC-ID> ... OPEN / NOT TESTED`
4. `## Evidence and Action Boundary`
5. `## Scientific Audit Addendum ... <tarih>`
6. `### Agent-safe interpretation`
7. `### Evidence labels`
8. `### Test contract (prospective only)`

Baslik blogu dort alan tasir: Source, Archive, Git blob SHA-1, Review.
`^#` ile eslesen satir sayisi = 9 (bir H1 + sekiz bolum). 8 cikarsa bir bolum eksiktir.

## 2. Numaralandirma
- Mevcut en yuksek numaradan sirayla devam.
- Bilinen cakisma: `021` iki farkli packet tarafindan kullaniliyor
  (BOOK_METHODS_LIFECYCLE_BRIDGE ve KEYNES_OPINION_ANTICIPATION_TRANSFERS). 021 tekrar kullanilmaz.
- Bilinen bosluk: `043`, `053`. Sebep bilinmiyor. Sahip karari olmadan doldurulmaz.
- Review numarasi ile packet numarasi bagimsizdir; eslesmek zorunda degildir.

## 3. Boyut
| Kaynak review boyutu | Packet hedefi |
|---|---|
| <= 30 KB | 4000-8000 bayt |
| > 30 KB | 6000-12000 bayt |

Gerekce (2026-12-18): Kategori A kaynaklari 5-15 KB idi ve 4000-8000'e sigdi.
Kategori B'de Selden 32269, Straker 39965 bayt. Bunlari 8000'e sikistirmak iddia
kaydini veya dis-kanit sinirlarini kesmeyi gerektirir. Ust tavan precedent'i:
mevcut `AGENT_KNOWLEDGE_PACKET_002_v0.1.md` = 12360 bayt.
Sifir bayt basarisiz gorevdir, teslim degildir.

## 4. Icerik kurallari
- Yalnizca kaynak review'da yazanlar. Eklenen tarih, sayfa veya denklem numarasi yok.
- Eksik sayfa/denklem numarasi "belirtilmedi" olarak yazilir, uydurulmaz.
- Review'daki kapsam sinirlari Provenance'a tasinir (orn. "sekiz bolum incelendi",
  "ilk gecis tarama, satir satir degil").
- Ureticinin kendi yorumu ayri ve etiketli bolumde durur.
- Kanit etiketleri (U/T/H/N; Verified / Source claim / Hypothesis / Not established)
  kaynak gucunde kopyalanir, yukseltilmez.
- Hipotez durumu, prospektif test sozlesmesi calistirilip kaydedilene kadar
  `OPEN / NOT TESTED` kalir.
- Review icinde anilan dis calismalar "dis capraz kontrol" olarak isaretlenir,
  birincil yazarin icerigi sayilmaz.

## 5. Yasaklar
- Arama yapilmadiginda `[[1]]`, `[[14]]` gibi uydurma referans isareti.
- Bilgi packet'i icinde kod blogu veya kod entegrasyon onerisi.
- Veriye bakmadan uretilmis hipotez.
- Sifir bayt dosya.
- Dil kirlenmesi: Turkce/Ingilizce metin icinde CJK veya baska yazim sisteminden
  kacmis karakter parcalari.

## 6. Dogrulama kapilari (bitti demeden once)
- `git ls-tree -r -l origin/main -- <yol>` : bayt sifir degil, aralikta
- `^#` satir sayisi = 9
- `OPEN / NOT TESTED` >= 1
- `FULLTEXT_REVIEW_<nnn>` >= 1 (dogru kaynak numarasi)
- `\[\[\d+\]\]` = 0
- python kod blogu = 0
- Yerel dosyada `[\u3000-\u9FFF]` = 0 (CJK taramasi)

## 7. Olcum dersi
Konsol echo dosya icerigi degildir. 2026-12-18'de em dash PowerShell echo'sunda `-`
olarak gorundu, dosya baytlari dogruydu (19 em dash sayildi, "onarim" sonrasi bayt
degismedi). Bozulma iddia etmeden once bayt ve codepoint olculur.

## 8. Kusur kaydi
- 2026-12-17: `verify/final-2026-12-15` dalinda packet 041/042/044 ve review
  055/056/057 sifir bayt olarak bulundu; icerik main'den blob SHA karsilastirmasiyla
  geri yuklendi.
- 2026-12-18: packet 066 Turkce metin icinde 5 CJK karakterle yazildi (S13 satiri ve
  test sozlesmesi). Codepoint taramasiyla yakalandi, ileri duzeltme commit'i ile
  onarildi (gecmis yeniden yazilmadi). Bayt 10957 -> 10975.
## 9. Runtime log politikasi (2026-12-18)
Takipli kalir: QuANN_Forecast/logs/quann_console.log, runtime_state/logs/supervisor.log,
runtime_state/service-status.json. Gerekce: kucuk metin dosyalari ve uzaktan dogrulama
yuzeyi - raw URL ile motor kosusu teyit edilebilir. Buyume ~3 KB/gun.
Esik: 500 KB'i gecen dosya rotate edilir.
Takipten cikarildi (ede6c77): __pycache__, *.pyc, *.bak, runtime_state/msi.sqlite,
QuANN_Forecast/quann_ledger.db - binary veya uretilebilir yerel durum.

## 10. Guvenlik taramasi sonucu (2026-12-18)
markets/governance/trusted-reviewer-keys.json incelendi. BEGIN PRIVATE blogu: 0.
private_key_storage alani 97 karakterlik politika metni: "Reviewer-controlled local
machine only; never commit or transmit." Dosya public anahtar sicilidir
(public_key_pem, fingerprint, proof_of_possession imzasi). Sir sizintisi yok.
Ayni endise tekrar acilmasin diye kayda gecirildi.
## 11. Yol ve hata kurallari (2026-12-19)
Iki kaza ayni siniftan cikti: sessiz veri kaybı.

KURAL 1 - Yol: Dosya yollari absolute veya __file__-relative olmali.
CWD'ye bagli yol yasak. Sebep: PowerShell'in cd'si .NET'in calisma dizinini
degistirmez; Python'da Path(".") process CWD'sine baglidir.
Uc kaza: ReadAllText(".\quann_lift.py") yanlis dizinde aradi; quann_lift.py
icindeki Path(".") MSI kokunde predictions.jsonl aradi; Set-Content goreli yolu
PS konumuna gore cozdurdu.

KURAL 2 - Hata: Okuma basarisiz olursa yazma satirina gelinmez.
Her yazma blogunda: (a) absolute yol, (b) okunan icerikte beklenen isaret
ornegi var mi kontrolu, (c) yoksa throw.
Kaza: ReadAllText patladi, $t eski degerini korudu (071 packet metni),
sonraki WriteAllText onu quann_lift.py'nin ustune yazdi. Script bozuldu,
git'ten geri yuklendi.

KURAL 3 - Kapilar icerigi olcer, hatayi olcmez. Bayt/CJK/baslik kapilari
gecmis olsa bile dosya bozulabilir. Icerik guard'i ayri ve zorunludur.