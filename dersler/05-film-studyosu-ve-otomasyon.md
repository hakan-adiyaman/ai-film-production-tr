# Kendi Yapay Zekâ Film Stüdyomuzu Kuruyoruz: Seslendirme, Montaj ve Üretim Otomasyonu

*Bölüm 5 — Ses, kurgu, kalite kontrolü ve otomasyon*

Bu eğitim serisine başlarken amacım insanlara birkaç aracı tanıtmak değildi. Bir fikri alıp baştan sona filme dönüştürebileceğimiz bir üretim sistemi oluşturmak istiyordum.

Görüntüler ne kadar güzel olursa olsun yanlış tempo, kötü seslendirme ve anlamsız müzik bütün anlatımı bozabiliyor. Bugün bütün aşamaları birbirine bağlayacağız.

## 1. Seslendirmeden önce

Kendi üretimlerimde senaryo kesinleşmeden ücretli seslendirme almamaya dikkat ediyorum. Bir cümleyi değiştirince bütün ses, sahne süreleri ve altyazılar yeniden düzenlenebiliyor.

1. Senaryoyu tamamlayın.
2. Bilgileri doğrulayın.
3. Metni doğal konuşma diline uyarlayın.
4. Kelime sayısını ve tahmini süreyi hesaplayın.
5. Final metnini onaylayın.
6. Seslendirmeyi üretin.
7. Sahneleri gerçek ses süresine göre ayarlayın.

120 kelime/dakika konuşma hızıyla 30 saniye yaklaşık 60 kelime, 150 kelime/dakikada yaklaşık 75 kelime eder. Duraklamalar nedeniyle gerçek süre farklı olabilir.

Bizim robot filmimizde anlatıcı yok. Bu bilinçli bir tercih. Görsel anlatı ve ses tasarımına alan veriyoruz.

## 2. Yapay zekâ ile seslendirme

ElevenLabs, OpenAI ses modelleri, Azure Speech, Google Cloud Text-to-Speech ve yerel ses modelleri gibi seçenekler var. Seçimi gerçekçi sesin yanında Türkçe telaffuz, vurgu, hız ve tutarlılığa göre yapıyorum.

ElevenLabs'te desteklenen modellere göre Stability (anlatım tutarlılığı), Similarity (ses benzerliği), Style Exaggeration (tarzın vurgusu) ve Speed (hız) gibi ayarlar bulunabilir. Başlangıçta tek ayarı değiştirip etkisini dinleyin.

Başkasının sesini klonlamak için gerekli izinlere sahip olun.

Seslendirme öncesinde yapay zekâya şu görev verilebilir:

> Metni doğal konuşma dili, bilgi doğruluğu, telaffuz, kelime sayısı, süre, açılış, anlatı ve final açısından incele. Gereksiz tekrarları kaldır. Tek bir final metni hazırla ve onaya sun. Ücretli seslendirme üretimine başlama.

## 3. Ses tasarımı

Ses tasarımı yalnızca müzik değil. Ortam sesleri, adımlar, eklem sesleri, nesne etkileşimleri, geçişler ve sessizlik de bunun parçası.

| Süre | Robot filmindeki ses |
| --- | --- |
| 0–5 sn | Rüzgâr ve metal ayak sesleri |
| 5–10 sn | Hafif mekanik ses, müzikte değişim |
| 10–15 sn | Yaprak hışırtısı, eklem sesleri |
| 15–20 sn | Yağmur ve metal yüzey sesleri |
| 20–25 sn | Azalan yağmur, yumuşak ortam |
| 25–30 sn | Umut veren müzikal yükseliş |

Pixabay, Freesound ve Mixkit gibi kaynaklardan efektler edinilebilir. Kendi sesimizi de kaydedebiliriz. İndirilen her sesin lisansı aynı değil; kaynak ve ticari kullanım koşullarını kontrol edin.

Müzik hikâyeye hizmet etmeli, varsa seslendirmeyi bastırmamalı. Yapay zekâ müzik araçlarını kullanırken abonelik koşulları ve eser haklarını ayrıca inceleyin.

## 4. Ses seviyeleri

dB ses seviyesi ve gain değişimleri için kullanılan ölçü; LUFS algılanan ses yüksekliği için kullanılan ölçüm; True Peak ise dijital sesin tepe seviyelerinin tahmini.

Ben sosyal medya içeriklerimde yaklaşık -14 LUFS, -1 dBTP gibi değerleri başlangıç hedefi olarak değerlendirebiliyorum. Bunlar bütün platformlar veya videolar için zorunlu standart değil.

Müziğin anlatıcıyı bastırmadığını hem kulaklık hem telefon hoparlöründe dinleyin.

## 5. Kurgu ve montaj

Robotun önce çiçeği, sonra tepkisini göstermekle önce robotun durduğunu, sonra gördüğü çiçeği göstermek aynı görüntülerle farklı deneyim oluşturur. Kurgu, izleyiciye bilgiyi ve duyguyu ne zaman verdiğimizle ilgilidir.

CapCut başlangıç seviyesinde, DaVinci Resolve renk ve ses alanında, Premiere Pro profesyonel kurguda değerlendirilebilir. Remotion tekrar kullanılabilir şablonlar, FFmpeg otomatik video işleme için faydalı.

### Altı sahneyi birleştirmek

Her sahnenin 5 saniye olduğunu varsayalım. Önce görüntü oranlarını koruyarak çözünürlük, FPS, codec ve piksel formatını standardize edelim.

```bash
ffmpeg -i scene-01.mp4 -vf "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=24" -an -c:v libx264 -pix_fmt yuv420p normalized-01.mp4
```

Diğer sahneler için tekrarlayın. Görüntünün çevresinde siyah alan oluşabileceğini kontrol edin.

scenes.txt:

```text
file 'normalized-01.mp4'
file 'normalized-02.mp4'
file 'normalized-03.mp4'
file 'normalized-04.mp4'
file 'normalized-05.mp4'
file 'normalized-06.mp4'
```

```bash
ffmpeg -f concat -safe 0 -i scenes.txt -c copy silent-film.mp4
```

Uyumlu dosyalar yeniden kodlanmadan birleştirilebilir. Süreleri ayrıca ölçün.

### Ses eklemek

Görüntü ve ses tasarımımız aynı süredeyse:

```bash
ffmpeg -i silent-film.mp4 -i sound-design.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 192k -movflags +faststart final-film.mp4
```

Seslendirme ve müzik için örnek karışım:

```bash
ffmpeg -i voice.wav -i music.wav -filter_complex "[0:a]volume=1[v];[1:a]volume=0.12[m];[v][m]amix=inputs=2:duration=longest:normalize=0,loudnorm=I=-14:TP=-1:LRA=11" mixed.wav
```

Müzik için 0.12 evrensel seviye değil; kaynaklara göre ayarlayın. Hassas normalizasyonda iki aşamalı loudnorm kullanılabilir.

### Altyazı

Whisper kuruluysa:

```bash
whisper voice.wav --model turbo --language Turkish --output_format srt
```

SRT dosyasında başlangıç ve bitiş zamanları yer alır. Özellikle özel isimler, noktalama ve yabancı kelimeleri kontrol edin. Robot filmimizde diyalog olmadığı için konuşma altyazısı kullanmak zorunda değiliz.

### Çıktı formatları

| Format | Çözünürlük |
| --- | --- |
| 16:9 | 1920 × 1080 |
| 9:16 | 1080 × 1920 |
| 1:1 | 1080 × 1080 |
| 4:5 | 1080 × 1350 |

Yatay videoyu otomatik olarak merkezden kırpmak her zaman doğru değil. Hedef platformu storyboard aşamasında düşünmek daha faydalı.

## 6. Araçları tek bir sistemde birleştirmek

Claude Code senaryo ve storyboard'u hazırlayabilir. Uygun entegrasyon varsa ComfyUI iş akışlarını kullanabilir. Lemo-Opuscar ile kod tabanlı, Wan ile görselden video, gerektiğinde harici modellerle hibrit üretim yapabiliriz. Ses ve kurgu FFmpeg, Remotion veya başka uygun araç üzerinden tamamlanabilir.

Araç sayısından çok bunların nasıl iletişim kurduğu önemli.

Örnek proje mimarisi:

```text
ai-film-studio/
  CLAUDE.md
  configs/
  projects/
  workflows/
  assets/
    characters/
    music/
    sound-effects/
  modules/
    script/
    storyboard/
    image-generation/
    animation/
    video-generation/
    voiceover/
    editing/
    quality-control/
  logs/
  previews/
  exports/
```

Her bileşeni ayrı tasarlarsak yeni bir video modeli çıktığında bütün sistemi yeniden yazmak zorunda kalmayabiliriz.

## 7. Sahne bilgilerini yapılandırmak

[Örnek scene_03.json](../ornekler/robot-filmi/scene_03.json) dosyasında sahne süresi, FPS, çözünürlük, karakter, stil, yöntem, prompt, kamera, ses efektleri ve onay durumu yer alıyor.

Böylece sahne bilgilerini her üretimde yeniden yazmayız. Aynı zamanda hangi koşullarda üretim yaptığımızı daha sonra inceleyebiliriz.

## 8. Claude Code Skills, ajanlar ve kontrol

Film başına aynı görevleri tekrar ettiğimizde tekrar kullanılabilir skill'ler oluşturabiliriz. Örneğin .claude/skills/quality-control/SKILL.md içerisinde kalite kontrolü talimatları bulunabilir.

```markdown
---
name: quality-control
description: Film sahnelerini teknik ve görsel olarak kontrol et.
---
1. Video süresi, FPS ve çözünürlüğü doğrula.
2. Farklı zamanlardan kareler çıkar.
3. Karakter, zemin teması ve nesne etkileşimlerini incele.
4. Ses ve görüntü senkronizasyonunu kontrol et.
5. Hataları sahne ve zaman bilgisiyle raporla.
6. İnsan incelemesi tamamlanmadan yayın onayı verme.
7. Onaysız ücretli üretim başlatma.
```

Claude Code sürümünüz destekliyorsa /quality-control ile çağırabilirsiniz. Güncel [Skills dokümantasyonunu](https://code.claude.com/docs/en/skills) inceleyin.

İlerleyen aşamalarda senaryo, storyboard, animasyon, ses, kurgu ve kalite kontrolü için ayrı subagent'lar oluşturabiliriz. Ancak çok ajan kullanmak otomatik olarak daha iyi sisteme sahip olduğumuz anlamına gelmiyor. Bağlam kaybı ve ek model kullanımı yaşanabilir.

Ben önce tek bir oturum ve iyi hazırlanmış birkaç skill ile başlardım.

## 9. Otomasyon ve insan onayı

Senaryo, karakter tasarımı, ücretli TTS/API üretimi, sahne önizlemeleri ve final yayın öncesi onay alınmalı.

Süre, çözünürlük, FPS, dosyanın açılabilirliği, ses kanalı ve bütçe gibi kontroller kodla doğrulanabilir. Görsel hikâye kalitesi ve fiziksel hareketler insan incelemesi de gerektirir.

CLAUDE.md içindeki “bütçeyi aşma” kuralı gerçek bir harcama limiti değildir. Kod ve mümkünse hizmet sağlayıcısının limitleriyle kontrolü uygulayın. Hooks ve izin ayarları kullanırken çalıştırılan scriptlerin gerçek işlemler yapabildiğini unutmayın.

## 10. Kendi üretim altyapımızı geliştirmek

Claude Code'a verebileceğiniz ayrıntılı [üretim sistemi promptu](../prompts/README.md#üretim-sistemi) kod tabanlı, yerel ve harici üretim yöntemlerinin seçimini; ses, montaj, kalite kontrolü ve maliyet yönetimini kapsar.

Her şeyi aynı anda geliştirmeye çalışmayın.

İlk sürümümüz sadece:

1. JSON dosyasından bir sahnenin bilgilerini okusun.
2. Çalışan ComfyUI görsel workflow'una istek göndersin.
3. Görseli kaydetsin.
4. Görseli video workflow'una aktarsın.
5. Videoyu kaydetsin.
6. Sonucu ve hataları raporlasın.

Bu sistem çalıştıktan sonra ses, montaj, QC ve bütçe ekleyebiliriz. Böylece hata oluştuğunda kaynağını daha kolay buluruz.

Bu yapının modüller, bütçe kontrolü ve üretim loglarıyla çalışan en küçük hâlini [ai-film-studio örneğinde](../ornekler/ai-film-studio/README.md) bulabilirsiniz. Ücret ödemeden test görüntüsüyle bütün hattı deneyebilir, ardından kendi ComfyUI veya servis sağlayıcınızı ekleyebilirsiniz. v0.2.0 ile örnekte altı sahne tek komutla üretiliyor; FFmpeg klipleri aynı formata getiriyor, hazır ses miksini ekliyor ve tek geçişli loudnorm uyguluyor. Her sahneden üç kare alan kontak sayfası insan incelemesini kolaylaştırıyor. Çalıştırmak için stüdyo klasöründe `python film.py projects/robot-filmi` komutunu kullanabilirsiniz. Bu hâli gerçek model çıktısı değil, ücretsiz teknik testtir.

## 11. Başarısız üretimler ve maliyet

Model, sürüm, prompt, seed, çözünürlük, kare sayısı, yöntem, süre, maliyet, hata ve uygulanan çözümü kaydedin.

Bir model güzel görüntüler üretse de her kullanılabilir sahne için altı deneme gerekiyorsa üretim sisteminiz için en mantıklı model olmayabilir.

Örnek bir hesap:

| İşlem | Film başına varsayımsal maliyet |
| --- | ---: |
| Görsel | 0,60 USD |
| Video | 4,00 USD |
| Seslendirme | 0,50 USD |
| Diğer | 0,40 USD |
| Toplam | 5,50 USD |

30 film = 165 USD. Harici servis maliyeti film başına 1,50 USD olursa 30 film = 45 USD. Fark 120 USD, ama gerçek tasarruf için donanım, elektrik, abonelik ve zamanı dahil etmek gerekir.

Bu rakamlar servis fiyatı veya ölçülmüş sonuç değil, örnek hesaplamadır.

## 12. Yayın öncesi kalite kontrolü

| Kriter | Puan |
| --- | ---: |
| Hikâye | 20 |
| İlk saniyeler | 15 |
| Görsel kalite | 15 |
| Karakter tutarlılığı | 10 |
| Animasyon ve fizik | 10 |
| Ses | 10 |
| Kurgu ve tempo | 10 |
| Duygusal etki | 10 |

Kendi projelerimde 90 puan altındaki işleri yeniden değerlendirmeyi tercih ediyorum. Bu bilimsel bir ölçüm veya viral olma garantisi değil.

Yayın sonrasında erişebildiğiniz ortalama izlenme süresi, tamamlanma, paylaşım ve kaydetme verilerini inceleyin. Tek bir videodan kesin nedensellik çıkarmayın.

## Son olarak

Beş makalede fikir, senaryo, storyboard, prompt, kod tabanlı animasyon, görsel ve video modelleri, yerel üretim, seslendirme, kurgu ve otomasyonu anlattım.

Bence yapay zekâ ile film üretmek yalnızca doğru promptu bulmaktan ibaret değil. Yönetmenlik, hikâye anlatımı, teknik bilgi, sabır ve merak da gerekiyor.

Ben de hâlâ yeni yöntemler deniyorum, başarısız üretimler yapıyorum. Bazen saatlerce uğraştığım sahneyi değiştirmek zorunda kalıyorum.

Bir şey üretmek için her şeyi öğrenmiş olmayı beklemeyin. Küçük bir fikirle başlayın. İlk videonuz hayal ettiğiniz kadar güzel olmayabilir. Ama her üretimde bir önceki sefer bilmediğiniz bir şeyi öğrendiğinizi göreceksiniz.

— Hakan Adıyaman

[← Bölüm 4](04-yerel-uretim.md) · [Eğitim dizini](../README.md)
