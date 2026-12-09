# Momentum Radar — Sohbet Devam ve Hatırlama Notu
**Tarih:** 2026-12-10  
**Oturum konusu:** Entropy rate, conditional entropy, mutual information.

## Kullanıcının araştırma anlayışı
- Entropi araştırmada önemli bir pusula/epistemik koruma olabilir; fakat entropiye körü körüne bağlanılmayacak, entropi fikrinin kendisi de sorgulanacak.
- Rastlantı entropinin başka bir adı değildir. Olasılık modeli ve gözlem çerçevesi tanımlanmadan rastlantı/entropi hakkında kesin konuşulmaz.
- Yansıma ve yanılsama yakınlığı, gözlem ile gerçekliği karıştırmama uyarısıdır.
- Bir fikir sevildiği için korunmaz; henüz kanıtlanmadığı için de erkenden çöpe atılmaz.
- Samimi, sıcak Türkçe; ama bilimsel ciddiyet ve kanıt disiplini korunur.
- Kullanıcı anlamlı sohbet devam/hatırlama notlarının GitHub'a kaydedilmesini özellikle ister.

## Bu oturumdaki kritik matematiksel ayrımlar
1. Entropy rate, tek zaman noktasının marjinal entropisi değildir. Sıralı sürecin blok entropisinin örnek başına uzun dönem büyüme hızıdır:
   Hbar = lim (1/n) H(X1,...,Xn).
2. Uygun durağan süreçlerde entropy rate, geçmişe koşullu belirsizliğin limitidir. Birinci dereceden durağan Markov zincirinde Hbar=H(X[t+1]|X[t]).
3. Marjinal sembol dağılımları aynı olan iki serinin sıralı geçişleri farklı olabilir; entropy rate bu farkı yakalayabilir.
4. Aynı hedef Y için koşullandırma ortalama koşullu entropiyi artırmaz: H(Y|X,Z) <= H(Y|X) <= H(Y). Ancak belirli x gerçekleşmesi için H(Y|X=x) koşulsuz entropiden yüksek olabilir.
5. Tahmin ufkunu değiştirmek koşul değişkeni eklemek değildir. Durağan Markov süreçte H(X[t+k]|X[t]) gelecekteki ufuk k ile artabilir.
6. Mutual information:
   I(X;Y)=H(Y)-H(Y|X)=D_KL(p(x,y)||p(x)p(y)).
   Simetriktir, negatif değildir, ayrık değişkenlerde sıfır olması bağımsızlığa eşdeğerdir. Nedensellik veya yön göstermez.
7. Conditional mutual information:
   I(X;Y|Z)=H(Y|Z)-H(Y|X,Z).
   Z biliniyorken X'in Y hakkında ilave ortalama bilgi taşıyıp taşımadığını ölçer. Koşullu MI, koşulsuz MI'dan büyük olabilir; ortak koşula koşullandırma yeni ilişki açığa çıkarabilir.
8. Piyasa için kavramsal hedef: I(Volume_t; FutureReturn[t+h] | PastPrice_t, market context_t). Bu yalnızca ilave istatistiksel bilgi sorusudur; tahmin başarısı, nedensellik veya ekonomik fayda kanıtı değildir.
9. Veri işleme eşitsizliği: X→Y→Z Markov zincirinde I(X;Y)>=I(X;Z). RSI/EMA gibi aynı fiyat serisinden türetilmiş deterministik göstergeler kaynak veride bulunmayan gerçek bilgi yaratmaz.
10. Paninski (2003): sonlu örneklemde entropy/MI tahmini yanlılık ve güven aralığı sorunları taşır. Makalenin IID sonuçları bağımlı piyasa zaman serisine doğrudan aktarılmaz.

## Bu oturumda GitHub'a eklenen dosyalar
- research/synthesis/ENTROPY_RATE_CONDITIONAL_ENTROPY_AND_MUTUAL_INFORMATION_v0.1.md
- research/continuity/SESSION_MEMORY_2026-12-10_ENTROPY_RATE_AND_MUTUAL_INFORMATION.md

## Proje durumu ve sınırlar
- Phase 0.3 kapalı; yeniden açma gerekçesi yok.
- Phase 1 sınırlı Binance Spot USDT aday evreni: BTCUSDT, ETHUSDT, ADAUSDT, SOLUSDT, XRPUSDT, DOGEUSDT, SHIBUSDT, AAVEUSDT, PEPEUSDT, PARTIUSDT.
- Tam piyasa taraması iddiası yok.
- Veri hakları ve ham OHLCV kalite kapıları geçilmeden ampirik test başlatılmayacak.
- Bu oturumda Binance/Massive piyasa verisi sorgulanmadı; kripto üzerinde ölçüm/test yapılmadı.
- OKX CryptoScalp Pro ayrı projedir; kod, parametre, eşik, log değişikliği ve otomatik entegrasyon yok.

## Sıradaki araştırma işleri
1. Entropy rate, conditional entropy, MI ve conditional MI için tahminci ailelerini (plug-in, bias correction, kNN/continuous estimators, model-based) karşılaştır.
2. Paninski'nin IID örneklem varsayımı ve sonlu örneklem sınırlarını; bağımlı zaman serisine aktarımda blok yöntemleri ve etkin örneklem büyüklüğü konularını ayrıca incele.
3. MI/CMI'nin sürekli değişkenlerde dönüşüm değişmezliği, yoğunluk tekillikleri ve yüksek boyut sınırlarını kaynak kartıyla araştır.
4. Bağımsız red-team: bu ölçüler neyi gizler, hangi sahte ilişkileri açığa çıkarabilir, hangi null modeller gereklidir?
5. Henüz ampirik test başlatma. Önce yöntem/doctrine ve veri hakları/kalite kapıları.

## Kanıt sınıflandırması
- Kaynak temelli doğrulanmış bulgu
- Araştırma yorumu/hipotezi
- Henüz doğrulanmamış veya veri eksikliği
