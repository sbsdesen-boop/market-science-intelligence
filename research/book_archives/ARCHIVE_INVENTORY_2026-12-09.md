# Momentum Radar — Kitap Arşivi Envanteri

**Denetim tarihi:** 2026-12-09  
**Kaynak:** GitHub `research/book_archives/` dizininin GitHub Contents API üzerinden alınan doğrudan dizin listesi.  
**Amaç:** İçerik incelemesi başlamadan önce arşiv kapsamını ve veri kalitesini sabitlemek.

## Kapsam sayımı

| Tür | Dosya adedi |
|---|---:|
| PDF | 322 |
| HTML | 95 |
| RAR | 2 |
| Markdown | 1 |
| **Toplam** | **420** |

Bu sayılar dosya girdilerini gösterir; benzersiz eser veya tam metin sayısı değildir.

## Yinelenen içerik

Aynı Git blob SHA'sına sahip farklı dosya adları bulundu. Örnekler:
- `1401.1236.pdf` ve `1401.1236 (1).pdf`
- `1402.3483.pdf` ve `1402.3483 (1).pdf`
- `1511.05404.pdf` ve `(1)/(2)/(3)` kopyaları
- `1602.01013.pdf` ve `(1)/(2)` kopyaları
- `1610.08143.pdf` ve `(1)/(2)` kopyaları
- `Vlaseros2014_repaired.pdf` ve `gönerildi githuba.pdf`

Aynı SHA, dosya içeriğinin Git nesnesi düzeyinde birebir aynı olduğuna kanıttır. Aynı eser olup farklı SHA taşıyan dosyalar ayrıca bibliyografik eşleştirme gerektirir.

## İçerik inceleme durumu

**Henüz içerik incelemesi tamamlanmış değildir.** Bu denetim yalnızca dizin envanteridir. PDF'lerin tam metinleri, HTML'lerin metin/görsel niteliği ve RAR içeriği tek tek okunmuş sayılmaz. Dosya adlarından bilimsel sav veya sonuç çıkarılmamıştır.

## İnceleme protokolü

Her benzersiz içerik için kayıt:
1. Kaynak yolu, Git SHA, boyut ve format.
2. Bibliyografik kimlik: başlık, yazar, yıl, yayın/çalışma türü, DOI/arXiv/Gutenberg kimliği.
3. Erişim/okunabilirlik: tam metin, kısmi metin, yalnız metadata, OCR/görsel, bozuk veya erişilemez.
4. İncelenen kapsam: sayfa/satır/bölüm; tam metin değilse açıkça kapsam sınırı.
5. Ana savlar ve operasyonel tanımlar.
6. Yöntem, örneklem, veri, sonuç ve belirsizlik.
7. Sınırlılıklar, karşı kanıtlar ve çelişen çalışmalar.
8. Momentum Radar'a aktarılabilecek test edilebilir hipotezler; kanıt sınıfı ve yanlışlama koşulu.

## Doktrin için kanıt sınıfları

- **E1 — Güçlü ampirik destek:** Bağımsız örneklemlerde tekrarlanmış, uygun karşılaştırma ve sağlamlık testleri bulunan bulgu.
- **E2 — Sınırlı ampirik destek:** Tek/az sayıda örneklem, dar piyasa veya rejim; genellenebilirlik belirsiz.
- **T — Teorik/mekanizma:** Mantıksal veya matematiksel mekanizma; tek başına ampirik doğrulama değildir.
- **H — Araştırma hipotezi:** Makul fakat bu projede doğrulanmamış önerme.
- **N — Desteklenmiyor/çelişkili:** Kanıt yetersiz, sonuçlar karışık veya karşı kanıt baskın.
- **U — İncelenmedi/veri eksik:** Kaynak içeriği okunamadı ya da iddiayı değerlendirmek için veri yok.

## Sıradaki işler

1. PDF'leri SHA ile tekilleştir; bibliyografik metadata'yı başlık/DOI/arXiv üzerinden doğrula.
2. HTML dosyalarını gerçek metin mi, görsel sayfa mı diye sınıflandır; tam metin erişimini ayrıca bul.
3. RAR dosyalarının içeriğini güvenli biçimde listele/çıkar; içindeki dosyaları envantere dahil etmeden önce hash ve format doğrula.
4. Kaynakları tema kümelerine ayır: piyasa mikro yapısı, momentum/trend, hacim-fiyat/likidite, volatilite/jump, davranış/sürü, sosyal dikkat, ağ/rotasyon, tahmin/ML/ABM, risk ve piyasa rejimi.
5. Kaynak bazlı okuma kayıtlarından sonra örtüşme/çelişki matrisi ve doktrin üret.

**Uyarı:** Bu envanter, arşivdeki 420 dosyanın tamamının okunduğu veya doktrinin tamamlandığı anlamına gelmez.
