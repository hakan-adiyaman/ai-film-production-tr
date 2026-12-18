# Yapay Zekâ ile Sinematik Video Üretimi: Karakter Tasarımından Kısa Filme

*Bölüm 3 — Görsel ve video modelleri*

İlk makalede filmin temelini, ikinci makalede kod tabanlı animasyonu ele almıştık. Bugün görsel üretim ve video modellerine geçiyoruz.

Muhtemelen sosyal medyada oldukça etkileyici yapay zekâ videolarıyla karşılaşmışsınızdır. Peki neden bizim ürettiğimiz videolar her zaman onlar kadar iyi görünmüyor? Model mi kötü? Prompt mu yanlış? Daha fazla para mı harcamalıyız?

Bazen bunların hiçbiri değil. Üretim sürecimizi yanlış yönetiyoruz.

## 1. Neden önce görsel oluşturuyorum?

Bir film boyunca karakterin yüzü, kıyafeti veya çevresi değişiyorsa tek tek sahneler güzel görünse bile film tutarlı olmayabiliyor.

Bu nedenle ben önce karakteri, sonra bulunduğu dünyayı ve sahnelerin başlangıç görsellerini oluşturmayı, en son bunları hareketlendirmeyi tercih ediyorum.

ChatGPT'nin görsel üretim araçları, Gemini modelleri, FLUX, Midjourney ve Stable Diffusion gibi seçenekler var. Tek bir modeli her iş için en iyi ilan etmek yerine istediğimiz görsel tarza, referans desteğine, düzenleme imkânına, maliyete ve yerel çalışabilmesine bakıyorum.

## 2. Karakter tasarımı

Robotumuzun değişmemesi gereken özelliklerini hatırlayalım:

- Yuvarlak metal baş, iki mavi ışıklı göz.
- Paslanmış kompakt gövde.
- Kısa mekanik kollar ve bacaklar.
- Göğsünde birbirine paralel üç çizik.
- Sade ve duygusal ifade.

> Özgün bir 2D animasyon filmi için küçük bir robot karakteri tasarla. Yuvarlak metal başı, iki mavi ışıklı gözü, kısa mekanik kolları ve bacakları, paslanmış kompakt gövdesi ve göğsünde üç paralel çizik olsun. El çizimi hissi veren sinematik 2D animasyon kullan. Tam vücut görünümü, sade açık arka plan, yumuşak ışık. Yazı, logo veya filigran ekleme.

Burada henüz şehir ortamını oluşturmuyoruz. Karakteri beğenmeden filmin sahnelerine geçmek istemiyorum.

## 3. Character Sheet

Karakter tasarım kartı, bir karakterin farklı açılardaki görünümünü ve ifadelerini saklayabileceğimiz referans.

İlk robot görselini modele yükleyip şu talimatı verebiliriz:

> Yüklediğim robotu yeniden tasarlama. Baş, gözler, gövde oranları, metal dokusu, eklemler ve göğsündeki üç çizik aynı kalsın. Önden, yandan, arkadan ve üç çeyrek açıdan tam vücut görünümü oluştur. Yüz yakın planı ve meraklı, üzgün, şaşkın, mutlu ifadelerini göster. Sade arka plan. Bütün açılar aynı karaktere ait olsun.

Çıktıları inceleyin. Bir açıda kol uzunluğu, diğerinde gövde değişebilir. Gerekirse hatalı açıları ayrı ayrı üretip birleştirin.

## 4. Aynı karakteri farklı sahnelerde korumak

Yalnızca aynı promptu tekrar etmek tutarlılığı garanti etmiyor. Model destekliyorsa onayladığımız referans görselini de verelim.

> Yüklediğim referanstaki robotu kullan. Baş şeklini, göz rengini, gövde oranlarını ve üç çiziği değiştirme. Terk edilmiş bir şehrin boş sokaklarında yürürken göster. Çatlak beton, eski binalar, kullanılmayan sokak lambaları. Geniş plan, bulutlu hava, soluk gri ve kahverengi renkler. Referansın 2D stilini koru.

Birden fazla referans kullanıyorsanız hangisinin karakter, hangisinin ortam veya stil için olduğunu belirtin. Birbiriyle çelişen çok sayıda referans kullanmak her zaman daha iyi değil.

### Seed, LoRA, ControlNet

- **Seed:** Rastgelelik sürecinin başlangıç değeri. Sabit ayarlarla tekrar üretime yardımcı olabilir; karakter tutarlılığı garantisi değildir.
- **LoRA:** Uyumlu bir modeli tamamen yeniden eğitmeden belirli bir karaktere, stile veya özelliğe uyarlama yöntemi.
- **ControlNet:** Uyumlu modellerde poz, derinlik, kenar gibi yapısal bilgilerle üretimi yönlendirmeye yardımcı olur.

Bir model ailesine yönelik hazırlanmış LoRA veya ControlNet dosyasını başka bir mimaride doğrudan kullanamazsınız.

## 5. Görsel tarz ve dünya tutarlılığı

Karakter aynı olsa bile bir sahnenin suluboya, diğerinin fotogerçekçi olması bütünlüğü bozabilir.

Robot filmimizin görsel kimliği:

- El çizimi sinematik 2D animasyon, ince konturlar, kâğıt dokusu.
- Soluk gri, kahverengi ve mavi tonları.
- Yumuşak doğal ışık, terk edilmiş şehir.
- Sarı çiçeğin renk kontrastıyla öne çıkması.
- Finalde umut duygusunun ışıkla aktarılması.

Bu kuralları bir STYLE.md dosyasında saklayabiliriz. Profesyonel işlerde buna Style Guide veya Style Bible deniyor.

## 6. Başlangıç görselleri

Güzel bir illüstrasyonla hareketlendirmeye uygun bir başlangıç görseli her zaman aynı şey değil. Karakter yürüyorsa ayaklarının, nesne tutuyorsa el ve nesnenin görünmesi önemli. Hareket için yeterli kadraj alanı bırakın.

| Sahne | Başlangıç görseli |
| --- | --- |
| Yalnızlık | Geniş şehir planı, robot solda, yürüyüş alanı açık. |
| Keşif | Yere yakın kamera, çiçek ön planda, robot arkada. |
| Merak | Robot çiçeğin karşısında, eğilme alanı var. |
| Koruma | Yağmur ve robotun ulaşabileceği metal parçası. |
| Rahatlama | Robot çiçeğin üzerinde metal parçayı tutuyor, yağmur azalıyor. |
| Umut | Robot çiçeğin yanında, şehrin diğer bitkileri görülüyor. |

Görselleri yan yana getirip karakter, renk, ışık ve mekân bütünlüğünü inceleyin. Görsel aşamasındaki problemi video aşamasına taşımayalım.

## 7. Video modelleri

Kling, Veo, Seedance, Wan ve LTX-Video gibi farklı model aileleri var. Kullanılabilir sürümleri, giriş türleri, referans ve kamera kontrolü gibi özellikler değişiyor.

İlk aşamada hepsine abone olmanızı önermem. Aynı başlangıç görselini ve hareket promptunu birkaç erişilebilir model üzerinde deneyip kendi içerik tarzınızda karşılaştırın.

### Hareket promptu

Robotun yürüyüş sahnesi:

> Robot ekranın solundan sağına yavaşça yürür. Mekanik kollar ve bacaklar koordineli hareket eder. Ayakları zemine temas eder, gövdesinde hafif ağırlık aktarımı görülür. Kuru yapraklar rüzgârla hareket eder. Kamera robotu yandan takip eder. Karakterin tasarımı ve görsel tarz korunur.

Keşif sahnesi:

> Robot yürürken sarı çiçeği fark edip durur. Başını aşağı çevirir. Mavi göz ışığı hafifçe güçlenir. Çiçeğin yaprakları rüzgârda hareket eder. Kamera yere yakın ve sabittir. Karakter değişmez.

Hareketleri sınırlandırdım. Her şeyi tek klibe sığdırmak zorunda değiliz.

## 8. Start Frame ve End Frame

Bazı video modelleri başlangıç ve bitiş karelerini birlikte kabul ediyor.

Robotun ayakta durduğu görseli başlangıç, çiçeğin önünde diz çöktüğü görseli bitiş karesi olarak kullanalım.

> Robot yavaşça dizlerini bükerek çiçeğe doğru eğilir. Mekanik eklemler doğal biçimde hareket eder. Kamera sabit kalır. Başlangıç pozundan bitiş pozuna fiziksel olarak tutarlı geçiş yapar.

İki görselin karakter, ortam ve kamera açısından uyumlu olması gerekir. Bitiş karesinin doğru olması ara hareketlerin de doğru olduğunu garanti etmez.

## 9. Kamera hareketleri

| Hareket | Anlamı |
| --- | --- |
| Static Camera | Kamera sabit kalır. |
| Pan | Kamera yerinde yatay döner. |
| Tilt | Kamera yerinde yukarı veya aşağı döner. |
| Dolly In/Out | Kamera fiziksel olarak yaklaşır veya uzaklaşır. |
| Tracking Shot | Hareket eden karakteri takip eder. |
| Orbit | Karakterin çevresinde hareket eder. |
| Zoom | Kamera yeri değişmeden görüş açısı değiştirilir. |

Yakın plan bir çekim ölçeği; dolly veya pan bir kamera hareketidir. Zoom ile Dolly In aynı şey değil, perspektifi farklı etkiler.

Aynı robot görselinden üç video üretelim: birinde kamera sabit, birinde yavaşça yaklaşsın, diğerinde küçük bir orbit hareketi yapsın. Model, süre ve karakter hareketini eşit tutmaya çalışalım.

Sormamız gereken soru hangisi daha güzel değil, hangisi duyguyu daha iyi aktarıyor?

## 10. Bir sahne kötü sonuç verdiğinde

Robotun kolu gövdesinin içine giriyorsa önce başlangıç görseline bakarım. Kolun konumu sorunlu mu? Hareket için yeterli alan var mı? Eklemler anlaşılır mı?

Sonra hareket promptunu incelerim. Çok fazla görev mi verdim? Kamerayla karakter hareketi birbirini zorlaştırıyor mu?

Metal parçayı yerden alıp çiçeğin üzerinde tutma hareketi tek klipte zor olabilir. Parçayı fark etmesi, elin uzanması ve parçayı üzerinde tutması ayrı planlarda gösterilebilir.

### Inpainting

Görselin yalnızca hatalı bölgesini düzenlemeye yönelik bir yaklaşım.

> Yalnızca seçili göğüs alanına referanstaki üç çiziği ekle. Metal dokusunu ve ışığı koru. Diğer bölgeleri değiştirme.

Bazı modeller seçili alanın dışını da değiştirebildiği için sonucu orijinalle karşılaştırın.

## 11. Model karşılaştırması

Aynı başlangıç görselini ve hareket promptunu birkaç modelde, mümkün olduğunca aynı süre ve ayarlarda deneyelim.

| Kriter | Puan |
| --- | ---: |
| Karakter tutarlılığı | 25 |
| Fiziksel doğruluk | 25 |
| Prompt uyumu | 20 |
| Görsel kalite | 15 |
| Kamera kontrolü | 10 |
| Zamansal tutarlılık | 5 |

Bu bilimsel benchmark değil, kendi filmimiz için önerdiğim puanlama yöntemi. Üretim süresini, maliyetini, denenme sayısını ve kullanılabilir çıktıları da kaydedelim. Gerçek test yapmadan model sıralaması açıklamayalım.

## 12. Maliyet ve hibrit üretim

Örneğin altı adet 5 saniyelik sahnede bir üretim 0,50 dolar, sahne başına ortalama dört deneme ise video maliyeti 12 dolar olur. İki denemeye düşürebilirsek 6 dolar olur.

Bu rakamlar varsayımsaldır. Görsel ve ses maliyetleri dahil değil.

Senaryoyu, karakteri ve başlangıç görsellerini onaylayıp hareketleri sadeleştirmek çoğu zaman maliyeti azaltabilir.

Ayrıca bütün sahneleri aynı yöntemle üretmek zorunda değiliz. Bazı hareketlerde kod tabanlı animasyon, yağmur veya karmaşık çevre hareketlerinde video modeli kullanabiliriz. Görsel bütünlüğü koruyabilmemiz şart.

## 13. Claude Code ile üretim planlama

Claude Code'a mevcut film projesini, karakter kartını ve senaryoyu okutun. Her sahne için başlangıç görseli promptu, referanslar, hareket promptu, kamera, süre, olası hatalar ve kontrol kriterlerini ayrı dosyalarda hazırlamasını isteyin.

İlgili API erişimi yoksa Claude Code harici video modellerini kendiliğinden çalıştıramaz. İlk aşamada planlamayı yapın. Ücretli üretim öncesi onay isteyin.

## 14. Kalite kontrolü

- Karakterin gözü, gövdesi ve oranları değişiyor mu?
- El ve ayak hareketleri anlamlı mı?
- Nesneler sebepsizce ortaya çıkıyor, kayboluyor veya iç içe geçiyor mu?
- Arka plan titriyor mu?
- Işık ve renk sahneler arasında tutarlı mı?
- Kamera hikâyeye katkı sağlıyor mu?
- Sahne geçişleri anlaşılır mı?

Videoyu normal hızda ve gerekirse yavaşlatarak inceleyin. Sonra teknik ayrıntılara takılmadan sıradan bir izleyici gibi izleyin: hikâyeyi anlıyor, bir şey hissediyor musunuz?

Bir sonraki bölümde ComfyUI, FLUX ve Wan ile kendi bilgisayarımızda üretim yapacağız.

— Hakan Adıyaman

[← Bölüm 2](02-kod-tabanli-animasyon.md) · [Eğitim dizini](../README.md) · [Bölüm 4 →](04-yerel-uretim.md)
