# Momentum Radar — Oturum Devam Kaydı
Date: 2026-12-08
Workflow: WF-MR-002 / Context Keeper
Status: local scan completed; independent validation pending

## Kurucu niyeti ve hedef
Kurucu, Momentum Radar'ı herkesin ekran başında yaptığı standart mum/gösterge analizini tekrarlayan bir tarayıcı olarak değil, bilimsel birikimi öğrenip sorgulayarak özgün ve yanlışlanabilir piyasa hipotezleri geliştiren bir araştırma sistemi olarak inşa ediyor. Nihai hedef, kendi kullanımı için özgün araştırmaya dayalı bir uygulama geliştirmek ve bunun ekonomik değer/gelir üretmesini sağlamak. Amaç kopyalanmış stratejiyi "ben yaptım" diye satmak değil. Kurucunun kaynak kısıtları nedeniyle düşük maliyetli, yerel, denetlenebilir ilerleme öncelikli. Kullanıcı açıkça izin vermeden ücretli API/bulut/otomasyon işi başlatılmaz.

## Araştırma felsefesi
- Bilimsel bilgi başlangıç noktasıdır, sınır değildir. Newton örneğinde olduğu gibi mevcut açıklamalar üzerine daha kapsamlı açıklamalar inşa edilebilir.
- Bilimsel yayın, kitap, web, görsel, şema ve farklı disiplinlerden öğrenilebilir; kaynaklar mutlak doğru sayılmaz.
- Standart mumlar, RSI, MACD, EMA, ATR ve hacim araştırmanın kendisi değil, ölçüm araçlarıdır.
- Başarı daha iyi RSI üretmek olmak zorunda değildir; standart teknik analizde yaygın olmayan yeni ilişki veya piyasa davranış mekanizması keşfedilebilir.
- Fizik, faz geçişleri, kritik eşikler, karmaşık sistemler, bilgi teorisi, ağ bilimi ve davranış bilimleri gibi alanlardan fikir alınabilir; analoji kanıt değildir. Ölçülebilir proxy, yanlışlanabilir hipotez, kontrol ve bağımsız test gerekir.
- Her hipotez destekleyici kanıt, karşı kanıt, alternatif açıklama, başarısız örnek ve nötr kontrollerle sınanır.

## Bu oturumda kullanıcı tarafından vurgulananlar
- Asistan her sohbeti özetleyip devam kaydı olarak korumalı; yeni sohbetlerde bağlamı kaybetmemeli.
- Bir Context Keeper / Reminder Agent oluşturulmalı; kurucu niyetini, proje kararlarını, hipotezleri, açık işleri ve kaldığımız yeri hatırlatmalı.
- Kullanıcı yeni fikirler üretmeye devam edecek; fikirler kaybolmadan kaydedilmeli, ancak kullanıcı onayı ve kanıt olmadan doğrulanmış bulgu/karar statüsüne yükseltilmemeli.
- Kullanıcı nihai uygulamanın kendisine gelir sağlamasını istiyor; gerçekçi olunmalı, kâr garantisi verilmemeli.
- Asistanın hazır teknik analiz kalıplarını otomatik tekrarlamak yerine yeni araştırma soruları geliştirmesi bekleniyor.

## WF-MR-002 yerel çalıştırma sonucu
Kullanıcı PowerShell çıktısını paylaştı; yerel worker script COMPLETED:
- daily_files_found: 1,758
- files_processed: 1,758
- files_failed: 0
- valid_rows: 1,686,086
- gaps_over_one_day: 17,263
- estimated_missing_daily_slots: 37,395
- candidate_day_rows: 1,473,037
- episode_count bridge_0d: 100,082
- episode_count bridge_1d: 46,580
- episode_count bridge_2d: 29,165
- synthetic_tests: gap_splits_segment, calendar_return_does_not_bridge_gap, strict_episode_closes_on_zero, bridge_rules_are_segment_local — all true

## İlk değerlendirme
1,473,037 / 1,686,086 ≈ 87.35% satır aday günü olarak işaretlenmiş. Bu yüksek oran; aday bayrağı dağılımı ve aday tanımı öncelikle incelenmeli. ATR yüksekliği yön göstermez. Bayrak sayıları non-exclusive olabilir. Üç bridge kuralının episode sayıları ciddi farklılaşıyor; kümeleme kuralı sonuçları etkileyen metodoloji kararıdır. Sentetik testler gerçek piyasa verisinde bağımsız doğrulama değildir.
- Bağımsız validator henüz uygulanmış değil.
- Gerçek OHLCV örneklerinin ikinci bir uygulamayla karşılaştırılması gerekiyor.
- Manifestte flag_row_counts_nonexclusive incelenmeli.
- Gap segmentasyonu, feature warm-up ve episode hassasiyeti denetlenmeli.

## Önceki GitHub kayıtları
- Kurucu doktrini: research/doctrine/FOUNDER_INTENT_AND_ORIGINAL_RESEARCH_DOCTRINE_v0.1.md
- Doktrin commit: 40d855042edcdcc3d4193aac791b6e118bc19e38
- Context Keeper issue: #34 — https://github.com/sbsdesen-boop/market-science-intelligence/issues/34

## Açık işler / sonraki öncelik
1. worker_manifest.json içindeki flag_row_counts_nonexclusive sayılarını incele.
2. Segment-aware feature hesaplamalarını bağımsız ikinci uygulamayla karşılaştır.
3. Stratified raw OHLCV örnek denetimi yap: yukarı hareket+hacim, düşüş+hacim, yüksek ATR ama yönsüz, multi-flag, nötr kontroller.
4. Bridge 0/1/2 episode kümelerini vaka bazında karşılaştır.
5. Yeni bilimsel fikirleri IDEA/HYPOTHESIS/TESTED/CONFIRMED/REJECTED statüleriyle izle.
6. Context Keeper'ı önce deterministik continuation kaydı, sonra yerel worker, sonra izinli GitHub read/write ve heartbeat, en son scheduler olarak uygula.

## Çalışma sınırları
- OKX CryptoScalp Pro ayrı projedir; izinsiz kod/parametre/log değişikliği veya otomatik entegrasyon yok.
- Yerel dosya/Windows E: sürücüsü sohbetten doğrudan erişilebilir varsayılmaz.
- Gerçekten çalışmayan ajan "aktif" olarak tanımlanmaz.
- Tam piyasa kapsamı iddiası yoktur.
- Tarihsel günlük +20% etiket kriteri, erken tespit eşiği değildir.
