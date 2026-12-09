# Momentum Radar — Hareketi izleme, pozisyondan çıkış ve yeniden giriş ilkesi
**Kayıt tarihi:** 2026-12-09  
**Durum:** Kullanıcı tarafından açıklanan araştırma/strateji ilkesi; sayısal eşikler henüz kalibre edilmemiştir.

## 1. %20 kuralının doğru anlamı
UTC günlük kapanıştan kapanışa en az +20% şartı yalnızca tarihsel olay etiketleme ve geriye dönük vaka arşivleme kriteridir. Erken hareket algılama, pozisyona giriş, pozisyondan çıkış veya yeniden giriş için zorunlu bir eşik değildir.

+1%, +2.33%, +9.72% gibi daha küçük fiyat hareketleri de gözlem ve davranış analizi için anlamlı olabilir. Bu değerler otomatik sinyal eşiği değildir.

## 2. Kullanıcının tarif ettiği pozisyon döngüsü
Araştırılacak yaklaşım tek seferlik al-tut değil, fiyat davranışı değiştikçe pozisyonu yönetme döngüsüdür:
1. Erken hareket davranışı gözlemlenir; uygun koşullarda pozisyon açılması değerlendirilir.
2. Açık pozisyonda düşüş/zayıflama emareleri görülürse pozisyondan çıkış (satış) değerlendirilir.
3. Satıştan sonra varlık izlenmeye devam edilir; izleme sonlandırılmaz.
4. Fiyat davranışında yeniden artış/hareket belirtileri oluşursa yeniden giriş değerlendirilir.
5. Bu döngü yeni davranış değişimleri oldukça tekrar edebilir.

## 3. Yüzdeli örnek — eşik değil, senaryo
Kullanıcının verdiği örnek: hareket yaklaşık +9.72% seviyesindeyken zayıflama/düşüş emareleri ortaya çıkarsa pozisyon satılarak kapatılır; fiyat yaklaşık +2.33% seviyesine kadar geri çekildiğinde yeniden artış davranışı gözlenirse tekrar giriş değerlendirilir.

Bu anlatım örnek bir fiyat yolu ve karar mantığıdır. +9.72% zorunlu satış seviyesi, +2.33% zorunlu yeniden alım seviyesi değildir. Önceki konuşmada geçen +2.11% örneği de aynı şekilde örnek senaryodur; iki değer arasında sabit bir eşik kararı verilmemiştir. Yüzdelerin hangi referans fiyata göre hesaplandığı ve hareketin hangi zaman penceresinde ölçüldüğü ayrıca tanımlanmalıdır.

## 4. Zarar kes / risk sınırı
Kullanıcı zarar kes konusunda yaklaşık 1.5% gibi bir değer de gündeme getirmiştir. Bu değer şimdilik **öneri/araştırılacak parametre** olarak kaydedilir; onaylanmış veya test edilmiş sabit stop kuralı değildir.

Açık kalan tanımlar:
- 1.5% fiyatın pozisyon giriş fiyatına göre aleyhte hareketi mi?
- Yoksa toplam sermayenin/pozisyon risk bütçesinin 1.5%'i mi?
- Stop tetiklemesi kapanışta mı, gün içi fiyatla mı, yoksa emir defteri/likidite koşuluyla mı?
- Komisyon, spread, slippage, gap ve kısmi gerçekleşme nasıl hesaba katılacak?
- Stop sonrası yeniden giriş hangi bağımsız koşullarla mümkün olacak?

Bu ayrıntılar netleşmeden 1.5% kodlanmayacak, canlı işlem kuralına dönüştürülmeyecek ve performans iddiası yapılmayacaktır.

## 5. Araştırma ve doğrulama gereksinimleri
- Fiyat davranışı ve düşüş/zayıflama emareleri ölçülebilir, önceden tanımlanmış değişkenlere çevrilmelidir.
- Çıkış ve yeniden giriş olayları ayrı ayrı etiketlenmelidir.
- Ücret/slippage dahil net sonuç; MFE, MAE, maksimum geri çekilme, yeniden giriş gecikmesi ve kaçırılan devam hareketi ölçülmelidir.
- Başarılı örneklerin yanında erken satış, geç satış, yanlış yeniden giriş ve yeniden giriş sonrası başarısızlık örnekleri de test edilmelidir.
- Eşikler eğitim örnekleminde seçilip bağımsız test döneminde değerlendirilmelidir; geleceği görme ve aşırı uyum engellenmelidir.
- +20% tarihsel vaka etiketi ile bu pozisyon yönetim yaklaşımı ayrı veri alanları ve ayrı amaçlar olarak tutulmalıdır.

## 6. Proje sınırı
Bu ilke Momentum Radar araştırmasına aittir. OKX CryptoScalp Pro kodu, parametreleri, logları ve testleri değiştirilmez; otomatik entegrasyon yapılmaz.

**Kanıt durumu:** Kullanıcı niyeti/strateji ilkesi olarak doğrulanmıştır. Sayısal parametrelerin etkinliği, kârlılığı ve genellenebilirliği henüz test edilmemiştir.
