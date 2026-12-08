# Momentum Radar — Olay Kümeleme Şartnamesi v0.1

**Tarih:** 2026-12-08  
**Durum:** Önceden tanımlanmış keşif şartnamesi; parametre duyarlılık testi bekliyor.  
**Girdi:** `daily_features.csv` (tam günlük seri) + `candidate_events_part01.csv` + `candidate_events_part02.csv`.

## 1. Temel birim

Bir aday satırı olay değildir. İlk analiz birimi:
- `source_member` (dosya/venue arşiv kimliği),
- filename-derived symbol (kanonik varlık kimliği olduğu varsayılmaz),
- `timestamp_utc` ve UTC takvim tarihi,
- ham günlük seri içindeki kesintisiz veri segmentidir.

Aynı sembol ve UTC tarihte birden fazla bayrak varsa tek günlük gözlemde birleştirilir; bayrakların ayrı boolean değerleri korunur. Kaynak üye farklıysa otomatik birleştirme yapılmaz.

## 2. Veri boşluğu ve segment kuralı

Günlük aralık tam 86,400 saniye değilse seri yeni bir segmentte başlatılır. Boşluk üzerinden hiçbir olay, gösterge ısınması veya devamlılık taşınmaz. Eksik mum eklenmez ve eksik tarihler sıfır getiri sayılmaz.

Segmentler `segment_id` ile kaydedilir. Her segmentte ilk 20 gözlem/indikatör warm-up durumu ayrıca belirtilir. Takvim-günlük getiriler yalnızca tam UTC timestamp eşleşmesi varsa hesaplanır.

## 3. Olay adayının tanımı

Bir `candidate_day`, scanner'ın beş keşif bayrağından en az biri 1 olduğunda oluşur. Günlük kayıt, bayrak kombinasyonu ile birlikte tutulur; aynı güne düşen birden fazla bayrak birden fazla vaka üretmez.

**Temel kümeleme (strict):** Aynı segmentte, ardışık UTC günlerde candidate_day=1 olan maksimal koşu bir episode adayıdır. Arada candidate_day=0 bulunan gün episode'u kapatır. Veri boşluğu her koşulda episode'u kapatır.

**Duyarlılık analizi:** Ek olarak 1 ve 2 tam takvim günü kadar candidate olmayan ara günün birleştirilmesine izin veren alternatif episode kümeleri hesaplanır. Bunlar ayrı `bridge_1d` ve `bridge_2d` sonuçlarıdır; strict episode ile karıştırılmaz. Bu köprüler veri boşluğu üzerinden asla uygulanmaz. Köprü parametreleri sonuçlara bakılarak seçilip tek doğru gibi sunulmaz.

## 4. Günlük bayrak kesişimleri

En az şu ölçümler çıkarılır:
- Her bayrağın tekil günlük sayısı.
- Beş bayrağın tüm 2'li kesişimleri.
- Önceden belirlenmiş anlamlı 3'lü kesişimler.
- Beş bitlik tam bayrak paterni (ör. 10100).
- Sembol, segment, yıl ve piyasa dönemi kırılımları.
- Aynı episode içinde bayrakların ilk ortaya çıkış sırası.

Kesişim sayıları günlük gözlem ve episode düzeyinde ayrı raporlanır. Birbiriyle örtüşen kesişim sayıları toplanarak toplam olay sayısı üretilmez.

## 5. Episode alanları

- episode_id, cluster_rule, source_member, symbol_from_filename, segment_id
- start_utc, end_utc, duration_calendar_days, observed_bar_count
- candidate_day_count, non_candidate_bridge_days
- first_flag_utc ve her flag için ilk/son görülme zamanı
- flag_pattern_summary
- max/min close return (episode başlangıç kapanışına göre)
- max intraday range / ATR context (veri varsa)
- gap_before/gap_after, warmup_status
- raw_member_reference ve doğrulama durumu
- inclusion/exclusion reason

## 6. Ham veri doğrulama örneklemi

Örnekler yalnızca en yüksek getiriden seçilmez. Aşağıdaki tabakalardan seçilir:
- yüksek hacim + yükseliş bayrağı,
- yükseliş bayrağı fakat RVOL yok,
- yüksek ATR fakat yükseliş bayrağı yok,
- düşüş bayrağı ve yüksek RVOL,
- birden fazla bayrağın aynı anda görüldüğü gün,
- başarısız/kısa ömürlü episode,
- uzun süreli devam episode'u,
- negatif/nötr kontrol.

Her örnekte ham Kraken 1440m satırlarıyla OHLCV, timestamp, takvim getirisi ve bayrak girdileri yeniden hesaplanır. Gerekli intraday üyeler mevcutsa 720m/240m/60m/15m/5m pencereleri ayrıca incelenir; mevcut değilse eksik olarak kaydedilir.

## 7. Raporlama ve sınırlamalar

- Candidate row count, candidate day count, strict episode count ve sensitivity episode counts ayrı gösterilir.
- Kapsam yalnızca arşivde bulunan dosya ve tarihleri kapsar; tam piyasa iddiası yoktur.
- Kaynak boşlukları, sembol belirsizliği ve market subtype belirsizliği görünür kalır.
- Olay sonrası pencereler yalnızca gerekli gelecek verisi gerçekten mevcutsa hesaplanır.
- Bu kümeler keşif birimleridir; tahmin başarısı veya işlem kârlılığı kanıtı değildir.

## 8. Kabul kapıları

1. Scanner formül denetimi ve segment davranışı sentetik testlerden geçmeli.
2. CSV şema ve satır mutabakatı yapılmalı.
3. Segment sınırında gösterge reset/warm-up testi geçmeli.
4. Strict ve bridge kümeleme çıktıları tekrar üretilebilir olmalı.
5. Temsili olaylar ham OHLCV üzerinden yeniden hesaplanmalı.
6. Bağımsız reviewer bulunmuyorsa independent validation `NOT TESTED` kalmalı.
