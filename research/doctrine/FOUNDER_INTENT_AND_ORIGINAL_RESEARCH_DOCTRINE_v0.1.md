# Momentum Radar — Kurucu Araştırma Niyeti ve Çalışma Doktrini
Version: 0.1
Date: 2026-12-08
Status: project-level governing note

## 1. Kurucunun amacı
Momentum Radar, yalnızca piyasadaki yaygın teknik göstergeleri yeniden paketleyen veya herkesin ekran başında yaptığı gözlemleri tekrarlayan bir tarayıcı olarak tasarlanmamaktadır.

Kurucunun nihai amacı; kendi araştırma ve bilimsel geliştirme sürecinin sonunda, kendisinin kullanabileceği, özgün araştırma yaklaşımına dayalı bir uygulama geliştirmektir. Bu uygulamanın ekonomik değer üretmesi ve kurucuya gelir sağlayabilmesi hedeflenmektedir. Ürün, başkalarının yöntemlerini kopyalayıp "ben yaptım" diye pazarlama amacı taşımaz; amaç kendi araştırması, deneyleri, doğrulamaları ve geliştirdiği özgün yöntemler üzerinden bir ürün inşa etmektir.

Proje gerçekçi kaynak kısıtlarını dikkate almalı; mümkün olduğunca düşük maliyetli, yerel çalıştırılabilir, denetlenebilir ve aşamalı ilerlemelidir. Kullanıcı açıkça bütçe ve ücretli işlem yetkisi vermedikçe ücretli API çağrısı, ücretli otomasyon veya ücretli bulut işi başlatılmaz.

## 2. Araştırma felsefesi
Bilimsel bilgi, yeni araştırmanın başlangıç noktasıdır; bitiş noktası değildir. Newton'un yerçekimi açıklaması üzerine daha kapsamlı fizik teorileri inşa edilebildiği gibi, Momentum Radar da mevcut bilimsel birikimi öğrenme, sorgulama, sınırlarını anlama ve daha ileri ölçülebilir açıklamalar geliştirme amacıyla kullanır.

Araştırma; bilimsel yayınlar, kitaplar, açık kaynaklar, web araştırmaları, görseller, şemalar, Wikipedia/Wikimedia ve farklı disiplinlerdeki fikirlerden öğrenebilir. Bu kaynaklar mutlak doğru kabul edilmez. Çelişkiler, varsayımlar, sınırlar ve alternatif açıklamalar incelenir. Öğrenilen fikirler doğrudan sonuç veya hazır strateji olarak alınmaz; özgün, açıkça tanımlanmış ve yanlışlanabilir hipotezlere dönüştürülür, kendi verimizde sınanır.

## 3. Standart göstergelerin yeri
Mumlar, RSI, MACD, EMA, ATR, hacim ve benzeri araçlar araştırmanın kendisi değildir; ölçüm araçlarıdır. Gerekli olduklarında kullanılabilirler fakat araştırma bunlarla sınırlandırılamaz.

Başarı, mutlaka "daha iyi RSI" üretmek değildir. Piyasa hareketinin başlangıcını veya evrimini açıklayan, standart teknik analizde yaygın kullanılmayan yeni bir ilişki, durum değişimi veya davranış mekanizması keşfedilebilir. Bu olasılığa açık kalınmalıdır.

Ana araştırma soruları:
- Piyasada hangi koşullar değişmeye başlıyor?
- Hangi davranışlar normal akıştan ayrışıyor?
- Hareket öncesinde hangi değişkenler veya ilişkiler değişiyor?
- Bu değişimler hangi koşullarda devam ediyor, hangi koşullarda başarısız oluyor?
- Hareket nasıl oluşuyor, yayılıyor, güçleniyor, sönüyor veya tersine dönüyor?
- Gözlenen örüntü gerçek bir mekanizma mı, tesadüf, veri artefaktı veya seçim yanlılığı mı?

## 4. Disiplinler arası bilimsel araştırma
Fizik, karmaşık sistemler, faz geçişleri, kritik eşik davranışları, istatistik, bilgi teorisi, ağ bilimi, biyoloji, kimya ve davranış bilimleri gibi alanlardan kavramsal ilham alınabilir.

Ancak analoji kanıt değildir. Her disiplinler arası fikir:
1. açık tanımlı bir kavrama,
2. ölçülebilir piyasa proxy/değişkenlerine,
3. önceden belirlenmiş test ve kontrol koşullarına,
4. yanlışlama ölçütüne,
5. bağımsız doğrulamaya
dönüştürülmeden bulgu veya yöntem olarak kabul edilmez.

## 5. Bilimsel kanıt standardı
Her sonuç şu sınıflardan biriyle etiketlenir:
- Doğrulanmış bulgu
- Araştırma hipotezi
- Henüz doğrulanmamış / veri eksikliği

Her hipotez için destekleyici kanıt, karşı kanıt, alternatif açıklama, başarısız örnekler, nötr kontroller ve bağımsız test aranır. Ajanların aynı sonuca ulaşması başarı şartı değildir; kanıtın kalitesi belirleyicidir. Gerçek fikir ayrılığı korunmalı, bağımsız doğrulama aynı hesaplamayı kopyalayan bir öz-denetim olmamalıdır.

Önceden belirlenmiş testler; lookahead/leakage, survivorship, seçim ve hindsight yanlılığı, çoklu test, overfitting, rejim kayması, etiket çakışması ve veri kalitesi risklerini dikkate almalıdır.

## 6. Ürün hedefi ile araştırmanın ayrımı
Nihai hedef özgün araştırmaya dayalı, kurucunun kullanacağı ve ekonomik değer üretebilecek bir uygulamadır. Ancak gelir hedefi bilimsel sonuçları yönlendiremez. Araştırma sonucu olumsuzsa olumsuz raporlanır. Ürünleştirme, yeterli doğrulama ve gerçekçi performans değerlendirmesinden sonra ele alınır. Hiçbir bulgu kârlılık garantisi veya otomatik al/sat talimatı olarak sunulmaz.

## 7. Asistanın sorumluluğu
Asistan:
- kullanıcının kurucu niyetini ve araştırma felsefesini bağlamdan koparmamalı;
- standart göstergelere otomatik olarak geri dönüp araştırmayı bunlarla sınırlamamalı;
- yeni ve alışılmadık araştırma soruları önermeli;
- hipotezleri destekleyici ve çürütücü kanıtlarla sınamalı;
- rutin görev takibini kullanıcıya yüklememeli;
- kaynak, maliyet ve erişim sınırlarını dürüstçe belirtmeli;
- yapılmamış işi yapılmış, başlatılmamış ajanı çalışıyor gibi göstermemeli;
- OKX CryptoScalp Pro projesine izinsiz değişiklik veya otomatik entegrasyon yapmamalı.

## 8. Bağlamı koruma
Bu belge, proje içindeki yeni konuşmalarda ve ajan görevlerinde kurucu niyetini hatırlatmak için temel bağlam kaydıdır. Bağlamı koruma ajanı bu doktrini, son tamamlanan aşamayı, açık işleri, kararları, kanıtları ve bekleyen riskleri izlemelidir. Yeni fikirleri ham fikir olarak kaydetmeli; kullanıcının onayı olmadan bilimsel bulgu veya proje kararı statüsüne yükseltmemelidir.
