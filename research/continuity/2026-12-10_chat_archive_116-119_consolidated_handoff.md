# Momentum Radar — 116–119 Geçmiş Sohbet Birleştirme ve Devam Notu
**Tarih:** 10 Aralık 2026  
**Kapsam:** Kullanıcının yüklediği 116.docx, 117.docx, 118.docx ve 119.docx sohbet dökümlerinin metin incelemesi.  
**Amaç:** Önceki araştırmayı tekrar etmeden, mevcut birikimi ve gerçek sıradaki işi korumak.

## 1. Dört belgenin ortak sonucu
Bu dört sohbet aynı araştırma çizgisinin devamıdır; dört ayrı proje veya bağımsız araştırma gibi sayılmamalıdır. Ana hat:
1. Kitap/arşiv kaynaklarını tanıma ve tam metin eleştirel incelemeye geçme.
2. Tarihsel piyasa fikirlerini modern ampirik literatürle karşılaştırma.
3. Fikirleri ölçülebilir, yanlışlanabilir piyasa sorularına dönüştürme.
4. Soruları uzman rol görevlerine aktarma; ajanların çıktısını kanıt yerine koymama.
5. Entropi ve bilgi kuramı temellerini, tahminci ve örneklem belirsizliğini de kapsayacak biçimde derinleştirme.

## 2. Belgelerde görülen araştırma sicili

### 116.docx — Kitap arşivinin açılması ve Kahn
- Önceki odak, Binance 10 sembollük çoklu zaman panelinden kitap/arşiv doktrin çalışmasına çevrildi.
- İlk kaynak denetiminde beş HTML eser konu yönlendirmesiyle tanımlandı: John Venn, The Logic of Chance; William James, The Principles of Psychology; Charles Duguid, The Stock Exchange; Page Fox, One Thousand Ways to Make Money; Wallace D. Wattles, The Science of Getting Rich.
- Bu ilk denetimin tam metin okuması olmadığı özellikle kaydedildi.
- Sonraki somut incelemede Otto H. Kahn'ın 1917 tarihli The New York Stock Exchange and Public Opinion metni ele alındı. Kaynağın borsa çevresinden gelen savunma konuşması olduğu, bu nedenle mekanizma iddialarının bağımsız kanıt sayılamayacağı not edildi.
- Kahn için 10 ana iddia, 5 ölçüm fikri ve 5 iç gerilim kaydedildi. Şeffaflığın bilgi asimetrisini azaltması ile kalabalığın eşzamanlı tepkisini artırması iki ayrı, rejime bağlı hipotez olarak tutuldu.
- Kalan 60 HTML kaynağın envanteri ve Kahn tam metin eleştirel incelemesi GitHub'a kaydedilmiş olarak raporlandı.

### 117.docx — Doktrin çerçevesi ve veri hakları
- Çalışmanın bir sinyal botu değil, büyük hareket öncesi koşulları araştırma projesi olduğu tekrar sabitlendi.
- Araştırma modelleri: Terazi Doktrini; Kalabalık Yükü Doktrini; PTM-YT; SPEM; olasılık/bilimsel doğrulama; karşı tez.
- Bunlar kanıtlanmış yasa değil, araştırılacak modeller olarak tanımlandı.
- Selden, Straker ve Gibson tarihsel kaynaklarının farklı mekanizma katmanları sunduğu; birlikte yeni araştırma sorusu oluşturduğu belirtildi: kalabalık davranışı, sermaye yönü ve piyasanın emme kapasitesi hareket öncesinde nasıl değişiyor?
- 9 Aralık devam kaydına göre Phase 0.3 veri hakları kapısı geçilmeden Binance Vision arşivi indirilmeyecek, Binance REST kalıcı veri toplamasına geçilmeyecek, Massive'ın erişilemeyen eski tarihleri varmış gibi gösterilmeyecek ve spot/türev serileri karıştırılmayacak.

### 118.docx — FPP3 ve ajan iş bölümü
- Hyndman & Athanasopoulos, Forecasting: Principles and Practice (FPP3), özellikle Bölüm 5 üzerinden değerlendirme disiplini işlendi:
  - Karmaşık model önce naïve/random-walk ve uygun benchmark'ları yenmeli.
  - Residual diagnostikleri tek başına model üstünlüğü kanıtlamaz.
  - Tahmin aralıkları ve belirsizlik raporlanmalı.
  - Rolling-origin / dış örneklem değerlendirmesi kullanılmalı.
- Üç ayrı araştırma kapısı netleştirildi: (1) tanımlama, (2) öngörü, (3) ekonomik değer. Birini geçmek diğerlerini geçirmez.
- Ajan görevleri uzman rollere dağıtılabilir; fakat Operating Pack v0.2 kalıcı runtime, scheduler veya bağımsız model örnekleri kurulduğu anlamına gelmez.
- Ortak temel, uzmanlık bilgisi ve eleştirel doğrulama katmanları ayrıldı.
- Bu belgedeki son açık karar: Paket 002 — Withers ve Henderson incelemesine geçmek; FPP3 teknik özelliklerini daha derin inceleyip ajanların ortak bilgi paketine aktarmak. Bu, daha sonra oluşan entropi çalışmasıyla karıştırılmamalı.

### 119.docx — Mekanizma haritası ve entropi araştırması
- Beş tarihsel kaynağın açıklama rolleri eşleştirildi: Henderson (marjinal koşullar/fiyat), Selden (beklenti/pozisyon/dikkat/akış), Straker (fonlama/teminat/likidite ağı), Withers (aracı envanteri ve bağımsız talep), Gibson (rejim ve spekülatif evreler).
- S0–S8 durum geçişi taslağı oluşturuldu: arka plan; kırılganlık/kapasite; aktivasyon; ilk fiyat tepkisi; genişleme; hızlanma/geri besleme; daralma/yorulma; çözülme; yeniden aktivasyon. Bu bir ontoloji/araştırma taslağı, doğrulanmış evre yasası değil.
- Q-027–Q-031: hareket öncesi değişen koşul, evre sırası kararlılığı, fiyat yükselirken kalite bozulması, görünür hacmin bağımsız talep olup olmadığı, gözlenemeyen likidite/fonlama kapasitesi proxy'leri.
- Gibson'ın 1907 anlatısının evrensel yasa olmadığı ve S0–S8 etiketlemesinde hindsight bias riskinin önlenmesi gerektiği kaydedildi.
- Q-032–Q-037 kapsamında Shannon, spektral, permutation ve koşullu/transfer entropi ayrımları açıldı.
- Entropi ve bilgi kuramı kaynak hattı: Shannon (1948), Bandt & Pompe (2002), Schreiber (2000), Paninski (2003); ayrıca Jaynes/Landauer bağlantısı ayrı ve dikkatli konumlandırıldı.
- Diferansiyel entropi için ölçek bağımlılığı, negatif değer alabilmesi; koşullu entropi, entropy rate, mutual information ve örneklem/tahminci belirsizliği ayrımları işlendi.
- Sonraki yöntem çalışmaları: plug-in, Miller–Madow, jackknife, kNN, model tabanlı tahminciler; bağımlı zaman serileri için blok yöntemleri ve etkin örneklem büyüklüğü; CTW ve permutation entropy adaylarının varsayım/sınırları.
- MI/CMI yüksek boyut, karıştırıcı değişkenler, yanlış koşullandırma, çoklu deneme/seçim yanlılığı, veri sızıntısı, purge ve embargo için red-team çerçevesi oluşturuldu.
- Ajanlar için ortak GitHub kaydı oluşturulduğu bildirildi; Notion'da her ajanın özel belleğine yazıldığı iddia edilmedi.

## 3. GitHub'da zaten var olduğu bildirilen kayıtlar — tekrar oluşturma
Aşağıdaki kayıtları yeni iş gibi tekrar yazma. Önce mevcut dosyaları açıp içerik ve sürüm kontrolü yap:
- Hareketin Oluşum Mekanizması: Önce Ne Değişir, Ne Gözlenir, Zincir Nerede Kırılır? v0.1 — commit 12290e9c1a0f3f82201234e2a413b3cfd5a7c4a9
- Entropi, Rastlantı, Bilgi ve Piyasa Durumu v0.1 — commit 6f5885ede22f1f16be3e584602f03b1431610b67
- Entropi: Belirsizlik Dayanağı ve Araştırma Pusulası v0.1 — commit 3f80589e1072a1f7903dbad9b65151ffa343fbb1
- SHANNON_JAYNES_LANDAUER_ENTROPY_SOURCE_REVIEW_v0.1.md
- Shannon — Sürekli Entropi, Zaman Bağımlılığı ve Tahmin Belirsizliği
- Momentum Radar — 10 Aralık 2026 Devam Notu
- Entropy Rate, Conditional Entropy ve Mutual Information v0.1 — commit fb17e1d
- 10 Aralık 2026 — Entropy Araştırması Devam Notu — commit 7645cbf
- Ampirik Entropi Tahmin Yöntemleri – Karşılaştırmalı Literatür Notu v0.1 — commit 8e6b88095926f39d01b2e060594e9e98a9a2090e
- ENTROPY_ESTIMATION_DEPENDENCE_UNCERTAINTY_AND_NULL_MODELS_v0.1.md — commit 312ac5c4e75da6d86b4e4e81eab58833112bb92e
- MI/CMI yüksek boyut, karıştırıcılar ve seçim yanlılığı red-team sentezi.
- Agent Shared Memory — MI/CMI Red-Team.

Commit/hash bilgileri sohbet dökümlerinde bildirilen değerlerdir; bu not tek başına güncel GitHub read-back doğrulaması değildir.

## 4. Tekrarı önlemek için kilit kararlar
1. Selden, Kahn, Gibson ve Shannon'ın temel anlatılarını yeniden baştan özetleme. Yeni iş ancak eksik bölüm, kaynak doğrulaması, karşı kanıt veya yeni ölçülebilir sonuç getiriyorsa yapılmalı.
2. Entropi türlerini tek bir “entropi göstergesi” altında birleştirme. Ölçü, veri temsili, tahminci, varsayım ve hedef ufku ayrı kaydedilmeli.
3. H(Y|X) <= H(Y) gibi kuramsal sonuçları, sonlu örneklemde tahmin edilen koşullu entropi/MI'nin mutlaka güvenilir olduğu şeklinde yorumlama.
4. Entropi, MI veya transfer entropy tek başına yön, nedensellik, öngörü başarısı ya da kârlılık kanıtı değildir.
5. FPP3'ün benchmark, residual, prediction interval ve rolling-origin ilkeleri zaten gündemde; aynı temel açıklamayı yeniden üretmek yerine bunları somut doğrulama protokolüne bağla.
6. Ajanlar arası uzlaşma bağımsız doğrulama değildir. Ortak görev şeması ve ortak kayıt, gerçek bağımsız runtime varmış gibi sunulmamalı.
7. Phase 0.3 veri hakları/coverage kapısı geçilmeden ampirik piyasa testi veya bulk OHLCV toplama başlatma.
8. OKX CryptoScalp Pro tamamen ayrı kalır.

## 5. Açık işler ve önerilen gerçek ilerleme sırası

### P0 — Önce GitHub sicilini read-back ile denetle
- Yukarıdaki kayıtların gerçekten mevcut olup olmadığını, güncel dosya yollarını, içeriklerini ve son commit'lerini kontrol et.
- Aynı içeriğin farklı adlarla çoğaltıldığı kayıtları işaretle; hiçbirini silme veya birleştirme işlemini onaysız yapma.
- Q-001–Q-037 listesinin güncel sürümünü aç; yeni soruların gerçekten eklenip eklenmediğini doğrula.

### P1 — Entropi literatürünü tekrar anlatmak yerine yöntem karar tablosunu tamamla
Her yöntem için şu alanları tek tabloda karşılaştır:
- Hedef nicelik: marginal entropy / conditional entropy / entropy rate / MI / CMI / transfer entropy.
- Veri tipi ve temsil: ayrık sembol, sürekli getiri, sıralama örüntüsü, frekans temsili.
- Varsayımlar: IID, durağanlık, ergodiklik, Markov varsayımı, karıştırıcı kontrolü.
- Tahminci ve hiperparametreler.
- Örneklem ihtiyacı ve bağımlı gözlem hassasiyeti.
- Bias/variance ve belirsizlik aralığı.
- Null/surrogate tasarımı.
- Başarısızlık koşulları ve yanlış yorum riski.
- Radar'da yalnızca hangi araştırma sorusuna hizmet edebileceği.

### P2 — Null model ve yanlışlama tasarımını netleştir
- IID shuffle, blok shuffle, faz randomizasyonu/surrogate ve rejime koşullu null modellerin hangi yapıyı koruyup hangisini bozduğunu açıkça belirt.
- Fiyat, hacim, işlem yönü ve likidite için ayrı veri üretim/null senaryoları düşün.
- Çoklu deneme, veri sızıntısı, purge/embargo, look-ahead ve selection bias kontrollerini önceden belirle.
- Hedef ufuklarını ayrı tut: 5m, 15m, 1h, 6h, 24h. Hedef değişken ve feature availability cutoff önceden tanımlansın.

### P3 — Kitap hattını kaldığı yerden sürdür
- Paket 002: Withers ve Henderson kaynaklarının mevcut inceleme kapsamını ve eksiklerini kontrol et.
- Ardından Straker incelemesinin tam metin durumu, Selden/Kahn/Gibson incelemelerinin iddia kayıtları ve modern literatür eşleştirmelerindeki boşlukları denetle.
- Yalnızca eksik veya çelişkili iddialara dön; tamamlanmış bölümleri tekrar yazma.

### P4 — Ajanlara ortak, sürümlü bilgi paketi
- Yeni bilgi paketini doğrudan her ajanın özel belleğine yazılmış gibi gösterme.
- Her görevde ortak temel kurallar, uzmanlık eki, karşı tez/red-team girdisi, kaynaklar ve beklenen çıktı şeması bulunsun.
- Ajan çıktıları taslak/inceleme statüsünde kalsın; bağımsız insan veya ayrı model doğrulaması olmadan kanıt derecesi yükseltilmesin.

## 6. Şu anki bilimsel statü
- Doğrulanmış olan: sohbet dökümlerinde belirtilen bazı GitHub dosyalarının commit/read-back ile kaydedildiği raporlanmış; matematiksel tanımların bir bölümü kaynak incelemesine bağlanmış.
- Araştırma hipotezi: entropy rate, conditional entropy, MI/CMI, transfer entropy ve permutation/spectral entropy belirli piyasa koşullarında birbirini tamamlayan durum betimleyicileri veya ilave bilgi ölçüleri olabilir.
- Henüz doğrulanmamış: bunların kripto piyasasında erken hareketi öngördüğü, yön verdiği, fiyat düşüşünden önce bozulmayı yakaladığı veya maliyet sonrası ekonomik değer ürettiği.
- Henüz yapılmamış: bu dört sohbetin içeriğine dayanarak yeni bir ampirik piyasa testi başlatmak. Önce yöntem/null tasarımı ve Phase 0.3 veri hakları/coverage koşulları gerekir.

## 7. Bir sonraki oturumun açılış cümlesi
“116–119 sohbet sicilini esas al. Önce mevcut GitHub kayıtlarını read-back ile kontrol et; tekrar üretme. Entropi yöntem/tahminci/null model karşılaştırma tablosundaki eksik alanlardan ilerle. Ardından Paket 002 Withers–Henderson kaynak kapsamını denetle. Phase 0.3 veri hakları kapısı ve OKX ayrılığını koru.”

**Ana ilke:** Önceki çalışmayı tekrar anlatmak ilerleme değildir. Yeni adım, ya kaynak kanıtını güçlendirmeli, ya belirsizliği azaltmalı, ya da yanlışlanabilir bir testi daha iyi tanımlamalıdır.
