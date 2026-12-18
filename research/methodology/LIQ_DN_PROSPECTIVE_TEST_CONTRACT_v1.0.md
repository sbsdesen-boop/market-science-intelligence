# LIQ_DN Prospective Test Contract v1.0

**Durum:** IMZALANDI
**cutoff_commit:** 465859dee4509bf557a0012d37e0a3e3190a1b85
**cutoff_utc:** 2026-12-19T02:02:39+03:00
**Tarih:** 2026-12-19
**Kapsam:** Motor 1 LIQ_DN ve LIQ_STRICT_DN kohortlari
**Kural surumu:** mr-forecast-v0.2 (forecast_loop v0.3)

## 0. En kritik madde: kesif ve dogrulama AYRILIR

Bu sozlesmenin commit anindan itibaren islenen pencereler **dogrulama verisidir**. Onceki 9 damga **kesif verisidir** ve dogrulama istatistigine KATILMAZ.

- `cutoff_commit`: bu dosyayi iceren commit SHA
- `cutoff_utc`: o commit'in zamani
- `issued_at_utc <= cutoff_utc` → DISCOVERY (raporlanir, karara girmez)
- `issued_at_utc > cutoff_utc` → CONFIRMATION (karar bununla verilir)

Kesif verisiyle dogrulama iddiasi yapmak post-hoc secimdir. Yasak.

## 1. Imza anindaki olculmus durum (kesif)

| Kohort | n ham | n duplike haric | Precision | Base | Lift | Pozitif damga |
|---|---|---|---|---|---|---|
| LIQ_DN | 308 | 296 | 0.7662 | 0.5743 | +0.1919 | 9/9 |
| LIQ_STRICT_DN | 147 | 142 | 0.7755 | 0.5818 | +0.1937 | 9/9 |

Damga 9, ortusmeyen pencere 4. Ileri-yukari ve ileri-asagi rejimler ikisi de mevcut. Kume-robust t (8 damga) ≈ 6.4, df=7, p≈0.0004; 6 kohort Bonferroni p≈0.0024.

Bu sayilar karar gerekcesi DEGIL, baslangic durumudur. Karar sadece dogrulama verisiyle verilir.

## 2. Hipotez ve sifir

H1 (tek tarafli): UTC gun acilisindan issue anina >=%1 dusmus VE likidite filtresini gecen ciftler, issue'dan 6 saat sonra evren taban oranini en az 0.05 asan isabet orani gosterir.

H0: lift <= 0.05.

LIQ_STRICT_DN ayri test edilir. Iki kohort bagimsiz test sayilir; Bonferroni 6 kohort uzerinden.
## 3. Dondurulmus tanimlar

Asagidaki blok degistirilemez. Degisirse yeni rule_version acilir, eski seri ayri kalir.

    {
      "rule_version": "mr-forecast-v0.2",
      "horizon_hours": 6,
      "min_abs_change_pct": 1.0,
      "direction": "DN_if_change_pct_negative",
      "LIQ": {"min_trades": 500, "max_spread_pct": 2.0, "min_notional_usd_approx": 50000, "require_bid_gt0": true, "require_ask_gt0": true},
      "LIQ_STRICT": {"min_trades": 2000, "max_spread_pct": 1.0},
      "hit_definition": "realized_change_pct > 0.0",
      "base_rate_definition": "ups / len(common); common = issue keys INTERSECT due keys; ups = count(price_due > price_issue)",
      "lift_definition": "precision - mean(universe_base_rate)",
      "duplicate_guard_min_gap_hours": 2.0,
      "meaningful_lift_threshold": 0.05,
      "venue": "Kraken Spot public REST /0/public/Ticker",
      "universe_membership": "point_in_time_from_issue_snapshot"
    }

Not: kohort atamasi geriye bakar (gun acilisi -> issue), base rate ileriye bakar (issue -> due). Ikisi farkli olculerdir. "Boga/ayi gunu" etiketi base rate icin YANLISTIR; dogru etiket "ileri pencere yukari/asagi".

## 4. Orneklem ve pencere hedefi

- n >= 600 duplike-haric gozlem (mevcut 296'nin ~2 kati)
- >= 12 ortusmeyen pencere (damgalar arasi >= 6 saat)
- her iki ileri rejimden >= 3 pencere (base >= 0.5 ve base < 0.5)

Guc notu (durust): gozlenen pencere-lift sd ~0.085, ortalama 0.193. 0.05 esigini %80 guc, tek tarafli a=0.05 ile ayirt etmek icin ~3 pencere yeterli. Yani n baglayici kisit degil. 12 pencere hedefi yeni rejimlerde sd sismesine ve rejim cesitliligine karsi tampon. Asil baglayici kisit maliyet ve rejim cesitliligi.

## 5. Negatif kontroller (onceden kayitli)

1. RAW_DN - ayni dusus, likidite filtresi yok. Zaten toplaniyor.
2. LIQ_UP - ayni likidite, ters yon. Zaten toplaniyor.
3. Etiket karistirma (placebo): pencere icinde kohort etiketleri rastgele yeniden atanir, lift yeniden hesaplanir. Beklenti ~0. 1000 tekrar, %95 aralik.
4. Ince-defter sicramasi: spread > %2 olup diger filtreleri gecen ciftler ayri raporlanir.
5. Venue/quote kumesi: lift tek quote para birimi veya tek kume tarafindan tasiniyor mu?
## 6. Maliyet modeli ve durust bosluk

Islem yapilabilirlik ayri kapidir, mevcut veriyle KARAR VERILEMEZ.

- Olcebilen: issue anindaki spread_pct (snapshot'ta var).
- Okunmasi gereken: Kraken fee tarifesi - test basinda cekilir, surumuyle kayda gecer. Varsayilan sayi kullanilmaz.
- OLEMILEYEN: slippage. Snapshot'larda L2 derinlik yok. Emir defteri yuruyusu hesaplanamaz.

Sonuc: gross lift raporlanir; net lift ancak derinlik eklenirse; derinlik yokken "islem yapilabilir" iddiasi YASAK. Referans: Garcia & Schweitzer 2015 (PACKET_072) Combined stratejisi %0.25 ustu maliyette karli degil - karsilastirma noktasi, bizim esigimiz degil.

## 7. Karar kurallari (onceden taahhut)

TERFI (aday sinyal, gross ustunluk dogrulandi): dogrulama lift >= 0.05; kume-robust tek tarafli p < 0.05/6; >= 12 ortusmeyen pencere, her iki rejimden >= 3; pencere isaret tutarliligi >= %75; placebo araligi sifiri kapsiyor.

RED: hedef n'de lift < 0.05; VEYA isaret tutarliligi < %60; VEYA havuz lift'inin %50'sinden fazlasi <= 2 pencereden.

ISLEM YAPILABILIRLIK: ayri kapi. L2 derinlik + fee tarifesi + gercekci slippage olmadan acilmaz. Bu sozlesme o kapiyi ACMAZ.

## 8. Yanlislama kosullari

n buyudukce lift 0.05 altina iner; yeni rejimde isaret tersine doner; lift tek venue/quote kumesiyle aciklanir; placebo testi sifirdan ayirt edilir; duplike guard ihlal edilir ve n sismis olur.

## 9. Test sirasinda YASAK

Kohort esiklerini degistirmek; ufugu degistirmek; filtre eklemek/cikarmak; raporlanacak pencereleri secmek; rejim tanimini sonradan yapmak; kesif verisini dogrulama istatistigine katmak; maliyet varsayimini sonradan degistirmek. Gerekirse yeni rule_version, eski seri ayri ve dokunulmamis.

## 10. Kayit zorunluluklari (her pencere)

issued_at_utc, due_at_utc, verified_at_utc, n, universe_n, universe_base_rate, precision, lift, forward_regime, overlap_flag, spread_pct_at_issue, fee_schedule_version, depth_available, rule_version, git_commit, discovery_or_confirmation.

## 11. Imza anindaki bilinen sinirlar

1. n=308 ham; 12 satir duplike partiden (18:14/18:15).
2. 9 damga ama 4 ortusmeyen pencere.
3. L2 derinlik yok, slippage yok, islem yapilabilirlik testi yok.
4. Tek venue (Kraken). Venue'lar arasi genelleme yok.
5. Grid disi partiler ufuk esnekligi yaratiyor; ayri isaretlenmeli.
6. Base rate ileriye, kohort atamasi geriye bakiyor.
7. Sosyal/dikkat verisi yok; GAR-01..03 ve CHA-01 bu sozlesmeyle test EDILEMEZ.

## 12. Imza

Bu dosya commit edildigi anda yururluge girer. cutoff_commit ve cutoff_utc commit sonrasinda doldurulur, ikinci commit ile kayda gecirilir. O ana kadar taslaktir. Imza sonrasi ilk dogrulama penceresi: sonraki grid kosusu (06:00 yerel / 03:00Z).