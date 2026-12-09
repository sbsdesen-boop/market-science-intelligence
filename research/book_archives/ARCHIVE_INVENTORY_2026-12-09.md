# Momentum Radar — Kitap ve Araştırma Arşivi Envanteri
**Canlı denetim:** 2026-12-09  
**Kaynak:** GitHub Contents API, `research/book_archives/`  
**Amaç:** Kaynak kapsamını sabitlemek; dosya varlığı, bibliyografik kimlik, okunma ve iddia incelemesini birbirinden ayırmak.

## 1. Canlı dizin sayımı

| Tür | Dosya girdisi |
|---|---:|
| PDF | 322 |
| HTML | 95 |
| RAR | 2 |
| Markdown | 3 |
| CSV | 1 |
| **Toplam** | **423** |

Önemli kapsam notu: Daha önceki 420 girdilik sayım, arşiv kaynaklarının önceki envanteridir. Canlı dizinde şu anda 423 dosya var; sonradan eklenen denetim/indeks belgeleri de bu sayıya dahildir. Bu nedenle 423 sayısı 423 bağımsız kitap/makale demek değildir.

## 2. SHA-tekilleştirme

- Dosya girdisi: **423**
- Benzersiz Git blob SHA: **377**
- Birden fazla dosya adıyla temsil edilen SHA grubu: **42**
- Yinelenen ek dosya adı girdisi: **46**

Aynı Git blob SHA, içerik baytlarının Git nesnesi düzeyinde aynı olduğunu gösterir. Farklı SHA'lı iki PDF aynı makalenin farklı sürümü olabilir; bunun için DOI, başlık, yazar, sürüm ve sayfa karşılaştırması gerekir. Dolayısıyla 377 benzersiz blob sayısı da 377 bağımsız eser anlamına gelmez.

## 3. Dosya bazlı okuma envanteri

Her dizin girdisi için yol, dosya adı, uzantı, Git SHA, byte boyutu, SHA kopya grubu, ilk kaynak türü, geçici konu açıklaması ve üç ayrı inceleme durumu kaydedildi.

**Dosya bazlı kayıt:** [SOURCE_READING_INVENTORY_2026-12-09.csv](./SOURCE_READING_INVENTORY_2026-12-09.csv)

CSV'deki `provisional` sınıflandırma yalnızca dosya adı/uzantı örüntüsüne dayanır. Özellikle arXiv biçimine benzeyen numaralı PDF adları başlık ve konu doğrulaması yapılmadan konu sınıfı sayılmaz. Tüm kaynakların metadata, tam metin ve iddia kodlama durumları başlangıçta `not_checked / not_read / not_coded` olarak işaretlidir.

## 4. İlk tematik yönlendirme — henüz kaynak içeriği sınıflandırması değildir

Arşivdeki dosyalar şu araştırma eksenlerine yönlendirilecek; bir dosya bu eksene ancak başlık/özet/tam metin incelendikten sonra atanacaktır:

1. Olasılık, istatistik, tahmin ve belirsizlik.
2. Piyasa mikro yapısı, emir defteri, likidite, spread ve işlem akışı.
3. Momentum, trend, teknik analiz ve zaman serileri.
4. Hacim-fiyat ilişkisi, fiyat etkisi ve piyasa etkinliği.
5. Volatilite, jump, rejim değişimi ve kuyruk riski.
6. Davranışsal finans, sürü davranışı, dikkat ve sosyal yayılım.
7. Ağ teorisi, varlıklar arası etkileşim, liderlik ve rotasyon.
8. Makine öğrenmesi, istatistiksel öğrenme, ABM ve stratejik etkileşim.
9. Risk, kaldıraç, türev piyasalar, fonlama ve likidasyon.
10. Tarihsel/piyasa pratiği, biyografi, kişisel gelişim veya metafizik iddialar — bunlar ampirik piyasa bilimiyle aynı kanıt statüsüne alınmaz.

## 5. Okuma ve kanıt durumları

Her kaynakta şu durumlar ayrı tutulur:
- `metadata_checked`: başlık/yazar/yıl/yayın/kimlik doğrulandı.
- `text_access_checked`: metin çıkarılabilir mi, OCR/görsel mi, bozuk mu?
- `full_text_reviewed`: tam metnin tamamı gerçekten incelendi.
- `claims_coded`: iddialar sayfa/bölüm referansıyla kaydedildi.
- `external_evidence_checked`: iddialar bağımsız literatür ve karşı kanıtla karşılaştırıldı.

Dosyanın indirilmesi, açılması veya başlığının görülmesi tam metin okuması değildir. Özet/abstract incelemesi de tam metin incelemesi olarak işaretlenmez.

## 6. Kanıt sınıfları

- **E1:** Bağımsız örneklemlerde tekrarlanmış, uygun karşılaştırma ve sağlamlık testleri bulunan ampirik bulgu.
- **E2:** Sınırlı örneklem, tek/az sayıda piyasa veya rejim; genellenebilirlik belirsiz.
- **T:** Teorik/mekanizma; ampirik doğrulama değildir.
- **H:** Test edilmesi gereken hipotez.
- **N:** Desteklenmiyor, çelişkili veya karşı kanıtı baskın.
- **U:** Henüz incelenmedi veya iddiayı değerlendirecek veri yok.

## 7. Sonraki işlem sırası

1. RAR içeriğini ayrı bir dosya listesi ve SHA zinciriyle açığa çıkarmak.
2. 95 HTML kaynağının başlık/yazar/ana metin ve görsel oranını tek tek kontrol etmek.
3. 322 PDF için DOI/arXiv/başlık metadata eşleştirmesi yapmak; aynı eser farklı sürüm/kopyalarını ayırmak.
4. Öncelikli temalarda tam metin okuması ve iddia çıkarımı yapmak.
5. Örtüşen ve çelişen iddiaları aynı operasyonel tanım ve hedef değişken üzerinden karşılaştırmak.
6. Doktrin maddelerini yalnızca kaynak, karşı kanıt, sınır ve yanlışlama testi ile kabul etmek.

**Mevcut sonuç:** Dosya envanteri ve SHA kopya haritası oluşturuldu. Kaynakların tamamı okunmuş değildir; tematik yönlendirme henüz kesin sınıflandırma değildir. Doktrin tamamlanmış ilan edilmemiştir.
