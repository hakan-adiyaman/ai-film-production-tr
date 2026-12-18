# Yapay Zekâ ile Sıfırdan Film Üretmek: Bildiğim Her Şeyi Anlatıyorum

*Bölüm 1 — Video üretim yöntemleri, senaryo, storyboard ve prompt yazma teknikleri*

Bir süredir yapay zekâ ile kısa filmler ve animasyonlar üretiyorum. Bu süreçte birçok farklı araç denedim, kendi üretim sistemlerimi geliştirdim, başarısız animasyonlar ürettim ve gereksiz yere dünya kadar kredi harcadığım zamanlar oldu.

İnternette bu konuyla ilgili çok fazla içerik var. Ancak genellikle bir yapay zekâ aracına prompt veriliyor, ortaya güzel bir video çıkıyor ve iş orada bitiyor.

Peki aynı karakterle on farklı sahne üretmek istediğimizde ne yapacağız? Karakterin yüzü değişirse nasıl düzelteceğiz? Bir animasyonun maliyetini nasıl düşüreceğiz? Her sahne için ücretli video modellerini kullanmak zorunda mıyız?

Ben biraz da bunları anlatmak istiyorum. Hiç kodlama bilmediğinizi, daha önce video üretmediğinizi ve nereden başlayacağınız konusunda hiçbir fikrinizin olmadığını varsayarak ilerleyeceğim.

## 1. Yapay zekâ ile video üretmenin farklı yolları

### Text-to-Video (Metinden video üretimi)

Bir modele görmek istediğimiz sahneyi yazılı olarak tarif ediyoruz. Model bize hareketli görüntü oluşturuyor.

> Yağmurlu bir gecede İstanbul'un dar sokaklarında yürüyen bir adam. Sokak lambalarının ışığı ıslak kaldırımlara yansıyor. Kamera adamı arkadan takip ediyor.

Herhangi bir başlangıç görseli hazırlamadık. Kamera kullanmadık. Sadece ne görmek istediğimizi anlattık.

Tek başına etkileyici bir video üretmek istiyorsanız oldukça kullanışlı. Ancak film üretmeye geldiğimizde karakterin yüzü, kıyafeti ve ortamı sahneden sahneye değişebiliyor. Beğenmediğiniz her sahneyi yeniden üretmenin de maliyeti var.

Tek bir güzel video üretmekle, birbirini tamamlayan sahnelerden bir film oluşturmak aynı şey değil.

### Image-to-Video (Görselden video üretimi)

Önce karakterimizin ve bulunduğu ortamın görselini oluşturuyor, ardından bu görseli video modeline vererek hareketlendiriyoruz.

> Adam yavaşça ileri doğru yürüsün. Yağmur doğal biçimde yağmaya devam etsin. Kamera karakteri arkadan takip etsin. Karakterin görünümü, kıyafetleri ve vücut oranları korunsun.

İlk yöntemde hem görüntüyü hem hareketi modele bırakıyorduk. Burada görüntüyü önceden biz belirliyoruz. Böylece daha fazla kontrol sahibi oluyoruz.

Yine de nesnelerin iç içe geçmesi, yüzlerin bozulması ve fiziksel olarak anlamsız hareketler gibi sorunlarla karşılaşabiliyoruz.

### Kod tabanlı animasyon

Bir video üretmek için her zaman video üretim modellerini kullanmak zorunda değiliz. Animasyonu oluşturacak kodu da yapay zekâya yazdırabiliyoruz.

Bunun için kullanabileceğimiz araçlardan bazıları Claude Code, Lemo-Opuscar, Remotion, Manim ve FFmpeg. Hepsi aynı işi yapmıyor; bazıları animasyon üretmek, bazıları süreci yönetmek, bazıları videoları işlemek için kullanılıyor.

Bu yöntemi önemsiyorum çünkü karakterin hareketini, sahnenin süresini, kamera açısını veya nesnelerin konumunu kod üzerinden değiştirebilirim. Düzenlememi yapıp sahneyi tekrar render edebilirim.

Render, hazırladığımız animasyonu izlenebilir video dosyasına dönüştürme işlemidir.

Özellikle 2D animasyon, motion graphics, piksel ve kâğıt animasyonu için oldukça değerli bir yaklaşım. Karmaşık gerçekçi insan hareketleri ve fotogerçekçi sahnelerde ise diğer yöntemler daha uygun olabilir.

### Hibrit video üretimi

Benim de kendi projelerimde kullandığım yaklaşımlardan biri bu. Neden bütün filmi tek bir araçla üretmeye çalışalım?

- Senaryo: Claude veya ChatGPT
- Görseller: FLUX veya başka bir görsel modeli
- Animasyon: Lemo-Opuscar ve Wan
- Seslendirme: ElevenLabs
- Montaj: FFmpeg veya Remotion

Donanımımız yeterliyse ComfyUI üzerinden bazı modelleri kendi bilgisayarımızda da çalıştırabiliriz. Yerel üretimin de elektrik, donanım ve zaman maliyetleri var.

Önemli olan en popüler aracı değil, sahneye en uygun yöntemi seçmek.

## 2. Bir film üretirken nereden başlamalıyız?

Bir prompt yazıyorsunuz, video üretiyorsunuz, beğenmiyorsunuz, tekrar üretiyorsunuz. Bir bakmışsınız ortada düzgün bir film yok ama dünya kadar kredi harcamışsınız.

Ben üretim sürecini kabaca şu aşamalara ayırıyorum:

1. Fikir bulma
2. Senaryo yazma
3. Storyboard
4. Karakter ve ortam tasarımı
5. Görsel üretimi
6. Animasyon
7. Seslendirme ve ses efektleri
8. Kurgu ve montaj
9. Kalite kontrolü

### Fikir bulmak

Başlangıçta çok karmaşık hikâyeler peşinde koşmanızı önermiyorum. Karakter sayısı, mekân sayısı ve hareketlerin karmaşıklığı arttıkça üretim de zorlaşıyor.

Eğitim boyunca geliştireceğimiz filmimiz şu olsun:

**İnsanların terk ettiği bir dünyada küçük bir robot, betonun arasından çıkan canlı bir çiçek buluyor.**

Tek karakterimiz var. Diyalog kullanmadan anlatabileceğimiz bir olayımız var. Filmimizin vermek istediği duygu umut.

### Fikri senaryoya dönüştürmek

| Süre | Olay |
| --- | --- |
| 0–5 sn | Robot terk edilmiş şehirde dolaşır. |
| 5–10 sn | Betonun arasındaki sarı çiçeği fark eder. |
| 10–15 sn | Çiçeğe yaklaşır ve merakla inceler. |
| 15–20 sn | Şiddetli yağmur başlayınca bir metal parçasıyla çiçeği korur. |
| 20–25 sn | Yağmur diner, robot çiçeğin zarar görmediğini fark eder. |
| 25–30 sn | Kamera uzaklaşır; şehirde başka küçük bitkiler görülür. |

Hikâyemizde tek bir kelime konuşulmadan yalnızlığı, merakı ve umudu anlatabiliriz.

### Yapay zekâ ile senaryo yazmak

Yapay zekâya yalnızca “Bana güzel bir kısa film senaryosu yaz” dediğimizde yaratıcı kararların neredeyse tamamını modele bırakıyoruz.

Ben şöyle bir prompt kullanırdım:

> İnsanların terk ettiği bir dünyada küçük bir robotun canlı bir çiçek bulmasını konu alan 30 saniyelik kısa film senaryosu oluştur. Tek ana karakter kullan. Diyalog ve seslendirme kullanma. Hikâyeyi davranışlar ve görsel anlatımla aktar. İlk üç saniyede izleyicinin dikkatini çek. Her sahnenin süresini ve fiziksel hareketlerini belirt. Karakter ve mekân tutarlılığını koru. Gereksiz karmaşık hareketlerden kaçın. Finalde umut duygusu bırak.

Süreyi, karakter sayısını, anlatım biçimini, teknik sınırları ve duyguyu belirledik. Çıkan sonucu olduğu gibi kabul etmek zorunda değiliz.

## 3. Storyboard nedir?

Senaryodaki bir cümlenin ekranda nasıl görüneceğine henüz karar vermedik.

Storyboard filmin görsel taslağıdır. Her sahnede karakterin nerede olacağını, kameranın konumunu, hareketi, süreyi ve izleyicinin neye odaklanacağını belirliyoruz.

“Robot çiçeği fark ediyor” cümlesini ele alalım:

- Kamera yere yakın.
- Ön planda çiçek, arka planda yürüyen robot var.
- Robot çiçeği fark edince duruyor.
- Sahne 5 saniye sürüyor.

Böylece ne üretmek istediğimizi çok daha iyi biliyoruz. İlk aşamada storyboard'u yazıyla hazırlayıp sonradan görselleştirebiliriz.

### Temel sinematografi kavramları

| Kavram | Kullanım |
| --- | --- |
| Wide Shot (Geniş plan) | Karakteri ve çevreyi gösterir. |
| Medium Shot (Orta plan) | Karakterin hareketlerine odaklanır. |
| Close-up (Yakın plan) | Duyguyu veya önemli nesneyi vurgular. |
| Extreme Close-up (Çok yakın plan) | Yağmur damlası gibi küçük detayları gösterir. |
| Low Angle (Alttan çekim) | Karakteri güçlü, büyük gösterebilir. |
| High Angle (Üstten çekim) | Yalnızlık veya küçüklük hissi verebilir. |

İlk dört kavram çekim ölçeği, son ikisi kamera açısı ile ilgilidir. Kamera açısını yalnızca güzel göründüğü için değil, hikâyeye katkısı için seçmeliyiz.

## 4. Prompt yazmayı öğrenelim

İnternette sürekli mükemmel promptlar ve gizli prompt teknikleri görüyorum. Bana göre başlangıçta en önemli şey ne istediğimizi bilmek ve bunu doğru tarif etmek.

### Deney 1: Basit ve detaylı prompt

**A:** Bir robotun çiçeğe baktığı güzel bir animasyon sahnesi oluştur.

**B:** Yuvarlak başlı, paslanmış metal gövdeli, iki mavi ışıklı göze sahip küçük bir robot. Terk edilmiş şehirde, çatlamış betonun arasından çıkan sarı çiçeğin önünde diz çökmüş. Yere yakın kamera, orta plan; çiçek ön planda, robot arkasında. Bulutlu hava, yumuşak ışık, soluk gri renk paleti ve canlı sarı çiçek. El çizimi 2D animasyon, melankolik fakat umut veren atmosfer.

İlk promptta modelin karar vermesi gereken çok fazla ayrıntı var. İkinci promptta karakteri, mekânı, kompozisyonu, ışığı ve duyguyu belirledik. Uzun prompt her zaman daha iyi değildir; detayın işe yaraması önemlidir.

### Deney 2: Hareket karmaşıklığı

Aynı başlangıç görselinden 5 saniyelik iki klip üretelim.

**A:** Robot ayağa kalksın, yürüsün, çiçeğin etrafında dönsün, eğilsin, çiçeği koklasın, gökyüzüne baksın ve tekrar diz çöksün. Kamera 360 derece dönsün.

**B:** Robot başını yavaşça çiçeğe doğru eğer. Elini dikkatlice uzatır ancak dokunmaz. Çiçeğin yaprakları hafif rüzgârla hareket eder. Kamera sabit kalır. Karakter tasarımı korunur.

Her hareketi tek klibe sığdırmak zorunda değiliz. Gerektiğinde hareketleri ayrı planlarda üretip kurguda birleştirebiliriz.

### Deney 3: Karakter tutarlılığı

Robotun kimliğini belirleyelim:

- Yuvarlak metal baş, iki mavi ışıklı göz.
- Paslanmış, kompakt metal gövde.
- Kısa mekanik kollar ve bacaklar.
- Göğsünde üç çizik.

Karakteri terk edilmiş sokak, eski bina ve yağmurlu meydan olmak üzere üç ortamda üretelim. Önce yalnızca karakter tanımıyla, ardından aynı tarif ve bir referans görselle deneyelim.

Mümkün olduğunca aynı model, ortak ayarlar ve desteklenen durumlarda aynı seed kullanılmalı. Sonuçları gerçekten ürettikten sonra değerlendirelim; tek bir üretim her modelin genel başarısını göstermez.

## 5. Negatif prompt

Bazı modellerde görmek istemediğimiz detayları da belirtebiliyoruz:

> Bozuk anatomi, fazladan uzuvlar, değişen tasarım, titreyen görüntü, nesnelerin iç içe geçmesi.

Her model negatif promptu aynı şekilde desteklemez. Bir modele fizik hatası yapmamasını söylemek tek başına hatayı önlemez.

## 6. Kod tabanlı animasyonda prompt

> 1920x1080, 24 FPS, 5 saniyelik 2D animasyon oluştur. Robot soldan sağa yürüsün ve üçüncü saniyede çiçeği fark ederek dursun. Kollar ve bacaklar koordineli hareket etsin. Ayaklar zemine temas etsin. Baş, gövde ve uzuvları bağımsız hareket ettir. Karakter ve arka plan ayrı katmanlarda olsun. Kaynak kodu düzenlenebilir kalsın.

Bu defa görselin yanında teknik gereksinimleri, zamanlamayı ve animasyonun yapısını da tarif ettik. 24 FPS saniyedeki kare sayısıdır.

Durağan bir görsele yalnızca kamera hareketi uygulamakla karakterin gerçekten yürümesi farklı şeylerdir.

## 7. Kalite kontrolü

Bir sahne kötü çıktığında hemen yeniden üretmeyin.

- Problem promptta mı?
- Başlangıç görseli hatalı mı?
- Modelin kapasitesi yetersiz mi?
- Hareket fazla mı karmaşık?
- Yanlış üretim yöntemini mi seçtim?

Claude Code'dan animasyondan örnek kareler çıkarıp zemin teması, uzuvlar, nesne etkileşimleri ve sahne geçişlerini incelemesini isteyebilirsiniz.

Ancak tek tek kareler bütün zamansal hataları göstermez. Son videoyu mutlaka kendiniz izleyin.

## Bugünün uygulaması

Tek cümlelik bir film fikri bulun. 30 saniyelik senaryoya dönüştürün. Sahneleri ve karakterinizi belirleyin. Bir sahne için görsel, hareket ve kod tabanlı animasyon olmak üzere üç ayrı prompt hazırlayın.

Henüz ücretli bir video modeli kullanmak zorunda değilsiniz.

Bir sonraki makalede bilgisayarımızın başına geçeceğiz.

— Hakan Adıyaman

[← Eğitim dizini](../README.md) · [Bölüm 2 →](02-kod-tabanli-animasyon.md)
