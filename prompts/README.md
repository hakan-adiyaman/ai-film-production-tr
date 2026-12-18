# Kopyalanabilir promptlar

Bu promptların sonuçları kullanılan modele, ayarlara ve referanslara göre değişir. Onay almadan ücretli üretim yaptırmayın.

## Senaryo

> 30 saniyelik, tek ana karakterli, diyalogsuz bir film senaryosu hazırla. Küçük bir robot terk edilmiş şehirde sarı bir çiçek bulsun. Hikâyeyi davranış ve çevre üzerinden anlat. Açılış dikkat çekici, final umut verici olsun. Her sahnenin süresini, fiziksel hareketlerini ve karakter sürekliliğini belirt. Karmaşık hareketleri sadeleştir. Senaryoyu üretim öncesi onaya sun.

## Karakter tasarımı

> Yuvarlak metal başlı, iki mavi ışıklı gözlü, kısa mekanik kollu ve bacaklı, paslanmış kompakt gövdeli bir robot tasarla. Göğsünde üç paralel çizik olsun. El çizimi 2D animasyon, sade arka plan, tam vücut, yumuşak ışık. Yazı, logo veya filigran ekleme.

## Karakter kartı

> Onaylanmış robot referansını kullan. Görünümünü değiştirme. Önden, yandan, arkadan ve üç çeyrek açıdan tam vücut, yakın plan yüz ve dört duygusal ifade oluştur. Aynı gövde oranlarını, gözleri ve üç göğüs çiziğini koru.

## İlk hareket testi

> Robot ekranın solundan sağına yürüsün. 3. saniyede sarı çiçeği fark edip dursun, 4–5. saniyede başını çiçeğe eğsin. 5 saniye, 24 FPS, 1920x1080, kamera sabit. Zemin temasına ve adım uzunluğuna dikkat et. Harici ücretli görsel veya video modeli kullanma. Önce tasarım ve düşük çözünürlüklü önizleme hazırla, finali onaya bırak.

## Görselden video

> The small robot slowly lowers its head toward the yellow flower. Its blue eyes gently brighten. The flower moves slightly in the wind. Static camera. Preserve the character design, proportions, colors and hand-drawn 2D style. Natural motion.

## Görsel kalite kontrolü

> Videonun süresini, FPS ve çözünürlüğünü doğrula. Farklı zamanlardan örnek kareler çıkar. Karakter tasarımını, vücut oranlarını, uzuv bağlantılarını, zemin temasını, nesne etkileşimlerini ve sahne geçişlerini kontrol et. Hataları saniye, açıklama, muhtemel neden ve önerilen çözüm olarak raporla. İnsan incelemesi tamamlanmadan yayına hazır olduğunu iddia etme.

## Seslendirme kontrolü

> Metni doğal konuşma dili, bilgi doğruluğu, telaffuz, kelime sayısı, süre, açılış, anlatı ve final açısından değerlendir. Gereksiz tekrarları çıkar. Tek final metnini onaya sun. Ücretli seslendirme üretme.

## Üretim sistemi

```text
Modüler bir yapay zekâ film üretim sistemi geliştirmek istiyorum.
Tek bir video üretim modeline bağımlı olmasın. Kod tabanlı animasyon,
yerel yapay zekâ modelleri ve gerektiğinde harici servisleri desteklesin.

1. Mevcut işletim sistemi, donanım ve çalışan araçları incele.
   Çalışan kurulumları izinsiz değiştirme.
2. Senaryoyu ve süresini planla, insan onayı olmadan sonraki aşamaya geçme.
3. Storyboard'u sahne JSON'larına dönüştür; kamera, karakter, süre,
   görsel ve hareket promptlarını kaydet.
4. Karakter kartını ve görsel tarzı onaylat; sonraki sahnelerde koru.
5. Her sahne için kod tabanlı, yerel veya harici üretim yöntemini öner;
   gerekçesini ve tahmini maliyetini bildir.
6. ComfyUI'da önceden çalıştığı doğrulanan FLUX/Wan API workflow'ları
   için yerel entegrasyon geliştir; üretim durumunu ve çıktıları takip et.
7. Lemo-Opuscar veya uygun animasyon yöntemleriyle düzenlenebilir
   kod tabanlı sahneler oluştur.
8. Varsa seslendirme metnini doğrula, süre/telaffuz kontrolü yap,
   final metnini kilitle; ücretli TTS öncesi onay al.
9. Müzik, ortam ve efektleri ayrı katmanlarda sakla; lisansları kaydet.
10. FFmpeg ile sahneleri birleştir, ses ve görüntüyü senkronize et,
    gerekirse altyazı ve platforma uygun versiyonlar oluştur.
11. Dosya, süre, çözünürlük, FPS, ses kanalı, bütçe ve bütünlüğü
    programatik kontrol et. Hareket kalitesi için insan onayı iste.
12. API harcamalarını, denemeleri, süreleri, hata ve çözüm kayıtlarını tut.
    Harcama sınırını üretim kodu seviyesinde uygula.
13. Onaylı sahneleri koru. Yalnızca hatalı sahneyi yeniden üret.
    API anahtarlarını kaynak koda yazma veya loglama.
14. Önce mimariyi, dosya ağacını ve uygulama planını hazırla.
    Sonra tek bir kısa sahneyle minimum çalışan sistemi doğrula.
    Ücretli üretim başlatma; mevcut dosyaları izinsiz silme.
```
