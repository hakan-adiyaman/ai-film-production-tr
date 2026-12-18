# Video Üretim Modeli Kullanmadan Film Üretmek: Claude Code ve Lemo-Opuscar

*Bölüm 2 — Kod tabanlı animasyon*

İlk makalede film üretiminin farklı yollarından, senaryo ve storyboard'dan bahsetmiştim. Bugün benim de üzerinde oldukça fazla çalıştığım bir konuya geçiyoruz: kod tabanlı animasyon.

Bir animasyonun kaynak koduna sahip olduğumuzda karakterin hareketini, sahnenin süresini ve kamera konumunu değiştirebiliriz. Her düzenlemede harici bir video modelinden yeniden üretim almak zorunda kalmayabiliriz.

Bu, yöntemin her durumda daha iyi olduğu anlamına gelmiyor. Fotogerçekçi görüntüler ve karmaşık insan hareketleri söz konusu olduğunda video modelleri daha uygun olabilir.

## 1. Claude Code nedir?

Normal sohbet ekranında yapay zekâ size cevap veriyor. Claude Code ise izin verdiğiniz dosyaları okuyabilen, kod yazıp çalıştırabilen ve hataları inceleyebilen bir ajan.

Biz Claude Code'u animasyon kodlarını hazırlamak, araçları yönetmek, render almak ve kalite kontrolü yapmak için kullanacağız. Claude Code'un kendi başına bir video üretim modeli olmadığını unutmayın.

## 2. Kurulum

Windows'ta PowerShell'i, Mac veya Linux'ta terminali açın.

Windows:

```powershell
winget install Anthropic.ClaudeCode
```

Alternatif resmî Windows kurulumu:

```powershell
irm https://claude.ai/install.ps1 | iex
```

Mac ve Linux:

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

Kurulumdan önce komutu resmî dokümantasyonla karşılaştırın. Uzaktan indirilen scriptleri güvenmediğiniz kaynaklardan çalıştırmayın.

```bash
claude --version
claude doctor
```

Windows kullanıcıları [Git for Windows](https://git-scm.com/downloads) da kurabilir. Güncel gereksinimler için [Claude Code kurulum rehberine](https://code.claude.com/docs/en/setup) bakın.

Claude Code'u model erişimi olan desteklenen hesap veya API üzerinden kullanabilirsiniz. Kurulumun ücretsiz olması, model kullanımının da ücretsiz olduğu anlamına gelmiyor. Ben kendi üretimlerimde Claude Max kullanıyorum; başlangıçta hemen pahalı bir abonelik almanızı önermiyorum.

## 3. İlk proje klasörü

```bash
mkdir robot-filmi
cd robot-filmi
claude
```

İlk defa açıyorsanız hesap girişini tamamlayın. Artık Claude Code ekranında Türkçe konuşabilirsiniz.

> 30 saniyelik, diyalogsuz bir robot filmi hazırlamak istiyorum. Henüz animasyon üretme. Mevcut klasör içerisinde senaryo, storyboard, karakterler, görseller, animasyon, ses, render ve kalite-kontrol için klasörler hazırla. README.md dosyası oluştur. Mevcut proje klasörü dışındaki kişisel dosyalara dokunma. İşlemleri Türkçe açıkla.

Ben her film için ayrı proje klasörü kullanmayı tercih ediyorum. Hangi sahnede problem yaşadığımızda ilgili dosyaya rahatça ulaşabilmeliyiz.

## 4. CLAUDE.md nedir?

Her projede aynı kuralları sürekli tekrar etmek istemiyorum. Bunları CLAUDE.md dosyasında saklayabiliriz.

[Örnek CLAUDE.md dosyasını](../ornekler/robot-filmi/CLAUDE.md) inceleyebilirsiniz.

Karakterin korunması, fiziksel tutarlılık, ücretli servis onayı, düşük çözünürlüklü önizleme ve insan kalite kontrolü gibi kurallarımız burada yer alıyor.

Ancak CLAUDE.md bir güvenlik mekanizması değildir. Gerçek araç izinlerini ve harcama sınırlarını ayrıca kontrol edin. Şifreleri ve API anahtarlarını kaynak koda koymayın.

Claude Code'da başlangıç için /help, /model, /context, /compact ve /clear gibi komutları inceleyebilirsiniz. Kullanılabilir komutlar sürüme göre değişebileceği için /help ekranından kontrol edin.

## 5. Lemo-Opuscar nedir?

Lemo-Opuscar, yapay zekâ destekli kodlama ajanlarıyla film üretmek için kullanılabilen bir araç ve görsel tarz kütüphanesi.

[GitHub projesi](https://github.com/lemomo-ai/lemo-opuscar) · [Stil galerisi](https://lemomo-ai.github.io/lemo-opuscar/)

Watercolor Brush, 16-bit Pixel RPG, Shadow Puppetry, Paper-cut Lightbox, Mid-century Cartoon ve Text Flash Cuts gibi tarzlar bulunabiliyor. Kütüphane geliştiği için tarzların sayısı ve adlarını güncel galeriden kontrol edin.

Bunlar yalnızca filtre değil; çizimin, animasyonun ve görsel dilin nasıl oluşturulacağına yönelik üretim yaklaşımları. Bazı stiller ayrıca görsel üretim araçları gerektirebilir.

## 6. Lemo-Opuscar kurulumu

Normal terminalde:

```bash
claude plugin marketplace add lemomo-ai/lemo-opuscar
claude plugin install lemo-opuscar@lemolab
```

Projeye ait güncel README'yi kontrol edin. Claude Code'u yeniden başlatın. Önceden yayımlanan gereksinimler arasında Node.js 20+, FFmpeg 7+ ve Python 3.11+ veya uv bulunuyor.

```bash
node --version
python --version
ffmpeg -version
git --version
```

Mac/Linux üzerinde Python komutu python3 olabilir.

Claude Code'a kurulu araçları kontrol ettirebilir, eksikleri size açıklamasını ve kurulumdan önce onay istemesini sağlayabilirsiniz.

Eklenti kurulumundan sonra /help ile kullanılabilir komutları inceleyin. İlgili eklenti komutu sürümünüzde mevcutsa çalıştırın:

```text
/lemo-opuscar:lemo-opuscar
```

## 7. İlk animasyonumuzu üretelim

İlk denemede bütün filmi oluşturmak yerine beş saniyelik bir sahne deneyeceğiz. Mid-century Cartoon tarzını örnek alıyorum; karakterimizi sade geometrik şekillerden kurabiliriz.

> Lemo-Opuscar ile Mid-century Cartoon tarzında 5 saniyelik bir animasyon oluştur. Önce ilgili stil ve teknik dokümanları oku. Robot yuvarlak metal başlı, iki mavi ışıklı gözlü, kompakt paslanmış gövdeli ve göğsünde üç çizikli olsun. Terk edilmiş bir şehirde 0–3 saniye yürüsün, 3–4 saniyede sarı çiçeği fark edip dursun, 4–5 saniyede başını çiçeğe eğsin. 1920x1080, 24 FPS. Kamera sabit. Baş, gövde ve uzuvlar bağımsız hareket edebilsin. Ayaklar zeminde kaymasın. Harici ücretli görsel veya video API'si kullanma. Önce karakter tasarımı ve sahne taslağını onaya sun. Ardından düşük çözünürlüklü önizleme oluştur. Final render öncesi onay iste. Kaynak kodlarını koru.

Bu sahne ilk makaledeki yürüyüş ve keşif anlarının teknik denemesidir; final filmde iki plana ayrılabilir.

## 8. Animasyonun arkasında ne var?

24 FPS ile beş saniyelik video 120 karedir. Her karede karakterin konumu ve duruşu değişiyor.

- **Keyframe:** Belirli bir anda karakterin veya nesnenin durumu.
- **Interpolation:** İki durum arasındaki hareketin hesaplanması.
- **Easing:** Hareketin hızlanma ve yavaşlama biçimi.
- **Rigging:** Karakterin hareket ettirilebilir iskelet ve eklem yapısı.

Robotun yatay konumunu değiştirip bacaklarını hareket ettirmezsek yürüyüş değil, kayan bir görsel elde etmiş oluruz.

## 9. Hataları nasıl düzeltiriz?

Ben “Animasyon çok kötü, düzelt” demek yerine hatayı zaman aralığı ve fiziksel nedenleriyle anlatmaya çalışıyorum.

> 0–3 saniye arasında robotun ayakları zeminde kayıyor. Yürüyüş döngüsüyle yatay konum değişimini karşılaştır. Ayak basma anlarını ve adım uzunluğunu düzelt. Gövdeye uygun ağırlık aktarımı ekle. Karakterin tasarımına ve arka plana dokunma. Yalnızca yürüyüşü düzeltip önizleme al.

Sonrasında kareler çıkararak vücut oranlarını, uzuvların bağlantısını ve nesne etkileşimlerini inceleyebiliriz. Ama videonun tamamını insan olarak izlemeyi de ihmal etmeyelim.

## 10. Kendi animasyon tarzımızı oluşturmak

Hazır tarzla başlamak mümkün, fakat kendi görsel dilimizi de geliştirebiliriz.

Örneğin geometrik 2D karakterler, hafif kâğıt dokusu, ince konturlar, sıcak soluk renkler, sade arka planlar ve hikâyeye uygun kamera hareketleri.

Claude Code'dan mevcut stili temel alarak yeni bir stil önermesini isteyin. Önce statik örnek, ardından kısa gerçek animasyon demosu. Onaydan sonra tekrar kullanılabilir şekilde kaydedin.

Bir süre sonra kendi karakter, renk, hareket ve ortam kütüphanemiz oluşabilir.

## 11. Remotion

Remotion, React ile programatik video oluşturabileceğimiz bir araç. Özellikle teknoloji haberleri, veri görselleştirmeleri, altyazılar, eğitim ve tekrar kullanılabilir sosyal medya şablonları için güzel bir seçenek.

Node.js kuruluysa:

```bash
npx create-video@latest --yes --blank remotion-video
cd remotion-video
npm run dev
```

Proje oluşturma parametreleri değişirse [resmî dokümantasyondan](https://www.remotion.dev/docs/) kontrol edin.

Aynı proje içinde Claude Code'u başlatıp 5 saniye, 24 FPS, 1920x1080 bir RobotDemo kompozisyonu hazırlamasını isteyin. Robot kolunu kaldırıp selam versin. Hareketler kare bazında tanımlansın.

Kompozisyon hazırsa:

```bash
npx remotion render RobotDemo robot-demo.mp4
```

Ticari kullanım için Remotion'ın güncel lisans koşullarını ayrıca inceleyin.

## 12. FFmpeg

FFmpeg video ve ses işlemek için kullandığımız araçlardan biri.

```bash
# Üçüncü saniyeden bir kare çıkar.
ffmpeg -ss 00:00:03 -i robot-demo.mp4 -frames:v 1 kare-03.png
# İlk üç saniyeyi ayrı bir dosyaya al.
ffmpeg -i robot-demo.mp4 -t 3 kisa-video.mp4
# Video özelliklerini kontrol et.
ffprobe -v error -show_format -show_streams robot-demo.mp4
# 16:9 videoyu 720p yap.
ffmpeg -i robot-demo.mp4 -vf scale=1280:720 robot-720p.mp4
```

Komutları ezberlemek zorunda değilsiniz. Ne yaptıklarını anladığınızda Claude Code'a daha doğru görevler verebiliriz.

## 13. Önizleme, final ve lisans

İlk olarak karakter tasarımını, ardından sahne kompozisyonunu ve düşük çözünürlüklü hareket testini onaylayın. Sonra final render alın.

Onaylanan robot tasarımını ve storyboard'u kullanarak altı adet 5 saniyelik sahneyi ayrı animasyonlar olarak üretin. Her sahneyi inceleyip onayladıktan sonra 30 saniyelik filmi birleştirin.

Kaynak kodlarını, önizlemeleri, final videoyu, maliyet ve kalite kontrol raporlarını ayrı saklayın.

GitHub'daki bir projenin kaynak kodlarının herkes tarafından görülebilmesi, her stil veya varlığın herhangi bir koşul olmadan yeniden dağıtılabileceği anlamına gelmiyor. Lemo-Opuscar ve Remotion'ın güncel lisanslarını, ayrıca font, müzik ve görsellerin lisanslarını kontrol edin.

Bu makaledeki komutlar ve promptlar bir eğitim örneğidir; kendi işletim sisteminizde ve güncel araç sürümlerinizde test etmeniz gerekiyor.

— Hakan Adıyaman

[← Bölüm 1](01-temeller.md) · [Eğitim dizini](../README.md) · [Bölüm 3 →](03-gorsel-video-uretimi.md)
