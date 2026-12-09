# Momentum Radar — Sohbet Devam ve Hatırlama Notu
**Tarih:** 2026-12-10  
**Amaç:** Yeni sohbetlerde araştırma bağlamını, kullanıcının bilimsel yaklaşımını ve bir sonraki işleri kaybetmeden sürdürmek.

## Kullanıcının vurguladığı çalışma anlayışı
- Entropi önemli bir dayanak ve belirsizliği hatırlatan bir pusula olabilir; fakat ona körü körüne bağlanılmayacak, entropinin kendisi de sorgulanacak.
- Rastlantı ile entropi arasında güçlü matematiksel ilişki vardır; rastlantı entropinin tek başına başka adı değildir. Rastlantısal sürecin belirsizliği entropiyle ölçülebilir; önce olasılık modeli ve gözlem çerçevesi tanımlanmalıdır.
- Kullanıcı yansıma ve yanılsama kelimelerinin yakınlığını epistemik bir uyarı olarak kullanıyor: Gözlem, gerçekliğin kendisiyle karıştırılmamalı; görülen/duyulan bilgi sorgulanmalı.
- Kullanıcı fikirlerin sorgulandıkça güçlenmesini istiyor. Bir fikri sevdiğimiz için korumayacağız; henüz kanıtlanmadı diye de erken reddetmeyeceğiz.
- İletişim sıcak, samimi Türkçe; kardeşim hitabına uygun. İçerik ciddi, kanıta dayalı ve iddiası ölçülü olmalı.
- Kullanıcı, sohbetin anlamlı devam/hatırlama notlarının GitHub araştırma arşivine kaydedilmesini özellikle istedi.

## Entropi üzerine son önemli matematiksel düzeltme
- Ayrık değişkenlerde ortalama koşullu entropi H(Y|X) ≤ H(Y); daha fazla koşul değişkeni eklemek H(Y|X,Z) ≤ H(Y|X) sonucunu verir.
- Fakat belirli gerçekleşmiş koşul x için H(Y|X=x), H(Y)'den büyük olabilir. Koşullu entropi ortalama bir niceliktir.
- Gerçek koşullu belirsizlik ile sınırlı veriden koşullu entropiyi tahmin etme belirsizliği ayrıdır. Çok fazla koşul değişkeni seyrek alt örnekler, daha yüksek tahmin varyansı, model karmaşıklığı ve aşırı uyum doğurabilir.
- Daha uzak gelecek tahmin ufku, daha fazla koşul bilgisi eklemekle aynı şey değildir; hedefin belirsizliği ufukla artabilir.
- Sürekli değişkenlerde diferansiyel entropi negatif olabilir ve koordinat/birim duyarlıdır. Shannon'ın dönüşüm ilişkisi h(aX)=h(X)+log|a| biçimindedir.

## Son kaynak incelemesinden doğrulanmış noktalar
1. Shannon (1948), sürekli yoğunluk için h(X)=-∫f(x)log f(x)dx tanımlar; sürekli ve ayrık entropilerin tüm özelliklerinin aynı olmadığını söyler.
2. Shannon, koordinat değişiminde diferansiyel entropinin Jacobian üzerinden değiştiğini; negatif olabileceğini ve sıfır noktasının ölçüm ölçeğine bağlı olduğunu açıklar.
3. Shannon, ardışık örneklerden oluşan sürekli süreç için uzun blok üzerinden örnek başına entropi ve zaman başına entropi tanımı verir.
4. Cover & Thomas (2006), koşullandırmanın ortalama belirsizliği azalttığını, ancak belirli bir koşulun belirsizliği artırabileceğini açıkça örnekler.
5. Paninski (2003), sonlu örneklem entropi/karşılıklı bilgi tahmininde yanlılık ve güven aralığı sorunlarını inceler; bazı yaygın yöntemler belirli veri rejimlerinde yanıltıcı olabilir.

## GitHub arşivindeki ilgili belgeler
- research/synthesis/SHANNON_JAYNES_LANDAUER_ENTROPY_SOURCE_REVIEW_v0.1.md
- research/synthesis/SHANNON_CONTINUOUS_ENTROPY_TIME_DEPENDENCE_AND_ESTIMATION_v0.1.md
- research/continuity/SESSION_MEMORY_2026-12-10_ENTROPY_CONTINUATION.md

## Proje durumu / sınırlar
- Phase 0.3 kapalı; yeniden açma gerekçesi yok.
- Phase 1 sınırlı Binance Spot USDT aday evreni: BTCUSDT, ETHUSDT, ADAUSDT, SOLUSDT, XRPUSDT, DOGEUSDT, SHIBUSDT, AAVEUSDT, PEPEUSDT, PARTIUSDT.
- Tam piyasa taraması iddiası yok.
- Veri hakları ve ham OHLCV kalite kapıları geçilmeden ampirik test başlatılmayacak.
- Şu anda entropi çalışmaları kavramsal/kaynak incelemesi; kripto verisi üzerinde hesaplama veya sinyal doğrulaması yapılmadı.
- OKX CryptoScalp Pro ayrı proje; kodu, parametreleri, eşikleri ve logları değiştirilmez; Momentum Radar ile otomatik entegrasyon yok.

## Sıradaki işler
1. Shannon Part III, Sections 20–21'in kaynak-faithful incelemesini tamamlayıp yeni belgeyi GitHub'a kaydet ve read-back doğrula.
2. Koşullu entropi / mutual information / diferansiyel entropi için matematiksel koşulları ve istisnaları kaynak kartı düzeyinde netleştir.
3. Paninski'nin örneklem ve bin/durum uzayı koşullarını daha ayrıntılı incele; bağımlı zaman serisine aktarım sınırlarını ayır.
4. Entropy rate, conditional entropy ve mutual information için ayrı kaynak kartları hazırla.
5. Bağımsız red-team: entropi araştırma pusulasının kendisini de sorgula; ölçünün tanımı ve veri temsili değişince çıkarımların nasıl bozulduğunu ara.
6. Henüz ampirik test başlatma; arşiv/doctrine olgunlaşmasını bekle.

## Kanıt disiplini
Her iddiayı şu üç sınıftan birine ayır:
- Kaynak temelli doğrulanmış bulgu
- Araştırma yorumu/hipotezi
- Henüz doğrulanmamış veya veri eksikliği
