# Yapay Zekâyı Kendi Bilgisayarımızda Çalıştırmak: ComfyUI, FLUX ve Wan ile Video Üretimi

*Bölüm 4 — Yerel üretim ve optimizasyon*

Sürekli içerik üretiyorsanız bir süre sonra kullandığınız yapay zekâ araçlarının maliyetleri dikkatinizi çekiyor. Başarısız üretimler de çoğu zaman kredilerinizden düşüyor.

Modeli kendi bilgisayarımıza indirip çalıştırabilir miyiz? Evet. Bu makalede yerel görsel ve video üretiminin temelini anlatacağım.

## 1. Yerel üretim ve donanım

Bulut servislerinde üretim şirketin sunucusunda, yerel üretimde ise kendi donanımımızda gerçekleşir. Böylece her üretimde bir harici API ücreti ödemeyebiliriz. Ama donanım, elektrik, depolama ve zaman maliyetimiz var.

RAM sistem belleği, VRAM ise ekran kartı belleğidir. Model ağırlıkları ve hesaplama sırasında kullanılan veriler bellekte yer kaplar. Ben kendi üretim ortamımda RTX 5080 16 GB kullanıyorum.

| VRAM | Deneme yaklaşımı |
| --- | --- |
| 4–6 GB | Küçük, optimize görsel modelleri |
| 8 GB | Görsel üretimi, kısa düşük çözünürlüklü optimize video denemeleri |
| 12 GB | Daha esnek görsel ve kısa video üretimi |
| 16 GB | FLUX ve Wan workflow'ları; uygun optimizasyonla daha büyük modelleri deneme |
| 24 GB+ | Daha yüksek bellekli modeller ve çözünürlükler için daha geniş çalışma alanı |

Bu tablo garanti veya gerçek benchmark değil. Modelin sürümü, hassasiyeti, sistem RAM'i, çözünürlük ve kare sayısı sonucu değiştirir. 32–64 GB sistem RAM'i ve model dosyaları için geniş SSD alanı faydalı olabilir.

## 2. ComfyUI nedir?

ComfyUI, yapay zekâ modellerini birbirine bağlı işlem adımlarıyla çalıştırabildiğimiz bir arayüz.

Kutuların her birine node, tamamına workflow diyoruz.

Model yükleme → metin işleme → örnekleme → VAE decode → çıktıyı kaydetme.

Normal bir üretim sitesinde bu işlemlerin büyük kısmını görmüyoruz. ComfyUI'da iş akışını görebiliyor, değiştirebiliyor ve tekrar kullanabiliyoruz.

## 3. Kurulum ve GPU kontrolü

Yeni başlayanlar [ComfyUI Desktop](https://www.comfy.org/download) ile başlayabilir. Windows/NVIDIA kullanıcıları [resmî portable paketleri](https://github.com/Comfy-Org/ComfyUI/releases) de kullanabilir.

Arşivi yeterli boş alan bulunan dizine çıkarın, NVIDIA donanımınıza uygun paketin başlatma komutunu (çoğu pakette run_nvidia_gpu.bat) çalıştırın. Yerel arayüz varsayılan olarak http://127.0.0.1:8188 adresinde açılabilir.

AMD ve Apple Silicon kullanıcıları donanım uyumluluğuna göre [resmî dokümantasyonu](https://docs.comfy.org) takip etmeli.

NVIDIA tarafında CUDA ve PyTorch uyumluluğu önemli. Özellikle RTX 50 serisi gibi yeni mimariler için uygun derlemeler kullanmak gerekiyor.

```bash
nvidia-smi
python -c "import torch; print(torch.__version__); print(torch.cuda.is_available())"
```

Python komutunu ComfyUI'ın kendi Python ortamında çalıştırın; portable paketin gömülü Python'u farklı olabilir. True çıkması CUDA erişiminin görüldüğünü gösterir ama modelin tamamının sorunsuz çalışacağını garanti etmez.

Çalışan bir sistemi sırf yeni sürüm çıktı diye rastgele güncellemeyin. Paket ve custom node uyumsuzluklarına neden olabilir.

## 4. Model dosyalarını tanıyalım

ComfyUI/models içerisinde:

- checkpoints: birden fazla model bileşenini içerebilen checkpoint dosyaları.
- diffusion_models: ana üretim modeli.
- text_encoders: metni modelin anlayacağı temsil alanına aktarır.
- vae: görüntü ile latent temsil arasındaki dönüşümler.
- loras: belirli özellik ve karakterleri hedefleyen ek ağırlıklar.
- controlnet: yapısal kontrol için uyumlu model dosyaları.
- upscale_models: çözünürlük artırma modelleri.

Her dosyayı checkpoints dizinine atmayın. Kullandığınız workflow'un dokümantasyonuna bakın.

Hugging Face ve model geliştiricisinin GitHub deposu gibi güvenilir kaynakları tercih edin. Safetensors bazı pickle tabanlı yükleme risklerini azaltır; çalıştırılabilir script ve custom node'ları yine kontrol edin.

## 5. İlk görsel workflow'u

Basit bir checkpoint workflow'unda Load Checkpoint, CLIP Text Encode, Empty Latent Image, KSampler, VAE Decode ve Save Image gibi node'lar görebiliriz. Her model ailesinin bağlantıları aynı değildir.

İlk aşamada çalışan bir resmî şablon kullanıp hangi adımın ne yaptığını anlamak daha kolay.

### FLUX.1 Schnell

Black Forest Labs'in FLUX ailesinden Schnell ile başlayalım. Sebebi mutlaka en güçlü model olması değil; az örnekleme adımıyla üretim ve erişilebilir hazır workflow seçenekleri.

[FLUX resmî ComfyUI rehberi](https://docs.comfy.org/tutorials/flux/flux-1-text-to-image)

Template Library'de FLUX.1 Schnell FP8 şablonunu arayın. Rehberdeki all-in-one sürümü kullanılıyorsa flux1-schnell-fp8.safetensors dosyasını models/checkpoints dizinine koyun. Ayrı bileşen kullanılan workflow'larda dosya ve klasör yapısı farklıdır.

Modeli Load Checkpoint node'unda seçin; Schnell için resmî workflow'da önerilen örnekleme ayarlarıyla (örneğin 4 steps) başlayın.

> A small round-headed robot with two glowing blue eyes, a compact rusty metal body, short mechanical arms and legs, and three parallel scratches on its chest. Abandoned city, cracked concrete, a tiny yellow flower. Hand-drawn cinematic 2D animation, subtle paper texture, muted gray and brown colors, soft natural light.

Run düğmesine basın. Tamamen yerel node'lar kullanıyorsanız üretim kendi bilgisayarınızda gerçekleşir.

## 6. FP16, BF16, FP8, GGUF ve temel ayarlar

FP16/BF16 16 bit, FP8 8 bit kayan nokta sayı biçimleridir. GGUF farklı quantization seçenekleri barındırabilen bir model dosya formatıdır. Daha düşük hassasiyet veya quantization bellek kullanımını azaltabilir ancak kalite ve hız etkileri donanıma göre değişir.

GGUF için uygun loader ve bazen custom node gerekir.

- **Seed:** Rastgelelik başlangıcı.
- **Steps:** Örnekleme adımı sayısı. Fazlası her zaman daha iyi değil.
- **CFG:** Desteklenen yöntemlerde metinsel koşullandırmanın etkisi; model içi guidance ile aynı olmayabilir.
- **Sampler / Scheduler:** Örnekleme yöntemi ve zamanlama düzeni.

Önce çalışan workflow, sonra tek tek değişen ayarlar. Aynı anda beş değer değişirse hangi değişiklik etkili oldu anlamak zor.

Karakter tutarlılığı için uyumlu referans modelleri, img2img, IP-Adapter, LoRA, ControlNet ve Inpainting değerlendirilebilir.

## 7. Wan ile video üretimi

Wan 2.2'nin örnek model ailesi:

- TI2V-5B: Metin ve görselden video.
- I2V-A14B: Daha büyük görselden video sürümü.
- T2V-A14B: Daha büyük metinden video sürümü.

14B sürümlerinde high-noise ve low-noise uzman ağırlıkları bulunur. Bellek ihtiyacı artabilir.

İlk kez deneyecek biri için 5B modelini öneriyorum. ComfyUI dokümantasyonunda yerleşik offloading ile 8 GB VRAM üzerinde çalışabilmesine ilişkin örnekler bulunsa da her ayarda çalışacağı garantisi yok.

## 8. Wan 2.2 5B kurulumu

Template Library üzerinden Wan2.2 5B Video Generation workflow'unu açın.

[Resmî workflow ve model dosyaları](https://docs.comfy.org/tutorials/video/wan/wan2_2) · [ComfyUI model deposu](https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged)

Örnek 5B workflow için:

| Dosya | Klasör |
| --- | --- |
| wan2.2_ti2v_5B_fp16.safetensors | models/diffusion_models/ |
| umt5_xxl_fp8_e4m3fn_scaled.safetensors | models/text_encoders/ |
| wan2.2_vae.safetensors | models/vae/ |

Dosya adlarını mevcut şablonun dokümantasyonuyla karşılaştırın. Load Diffusion Model, Load CLIP ve Load VAE node'larında doğru dosyalar seçili olmalı. Gerekirse ComfyUI'ı yeniden başlatın.

## 9. İlk yerel video

FLUX ile oluşturduğumuz robot görselini Load Image node'una yükleyin. Görsel giriş kolunu workflow'un talimatına göre etkinleştirin.

İlk test için ihtiyatlı başlangıç değerleri:

- 640 × 384 çözünürlük
- 73 kare
- 24 FPS çıktı
- Batch size 1
- Diğer ayarlar resmî workflow'un varsayılanı

> The small robot slowly turns its head toward the yellow flower. Its blue eyes gently brighten. The flower moves slightly in the wind. Static camera. Preserve the character design, proportions, colors and hand-drawn style. Natural motion.

Negatif prompt alanı varsa:

> Extra limbs, disconnected joints, changing character design, flickering, unstable background, unnatural motion.

24 FPS ile 73 kare yaklaşık 3 saniye. Wan gibi modellerde 4n+1 kare uzunlukları kullanılabilir: 49 ≈ 2 sn, 73 ≈ 3 sn, 121 ≈ 5 sn. Uzunluk doğrulamasını workflow'unuzda kontrol edin.

İlk amaç 1080p uzun bir video değil, sistemi çalıştırmak.

## 10. VRAM optimizasyonu

CUDA out of memory hatası aldığınızda önce çözünürlüğü ve kare sayısını azaltın. Batch size 1 olsun. VRAM kullanan diğer programları kapatın. Uyumlu düşük hassasiyetli modeli veya daha küçük modeli deneyin.

**Offloading** bazı model bileşenlerinin sistem RAM'inde tutulup gerektiğinde GPU'ya aktarılması. Daha büyük modeli çalıştırmaya yardımcı olabilir fakat veri aktarımı nedeniyle yavaşlayabilir.

Modeli çalıştırabilmek ile hızlı çalıştırabilmek aynı şey değil.

İhtiyatlı ayar denemeleri:

- 8 GB: 512 × 320 veya 640 × 384, 49–73 kare.
- 12 GB: 640 × 384 veya 768 × 448, 73–121 kare.
- 16 GB: 832 × 480, ardından daha yüksek çözünürlük; uygun optimize modellerle 14B testleri.
- 24 GB+: Daha geniş çalışma alanı, fakat her büyük modelin sığması garanti değil.

Bunlar kendi donanımınızda denenecek başlangıç değerleri, ölçülmüş performans sonucu değil.

## 11. Custom node, upscale ve interpolasyon

Custom node'lar farklı geliştiricilerin yazdığı Python kodları olabilir. Yalnızca ihtiyaç duyduğunuz, kaynağı güvenilir paketleri kurun. Çalışan kurulumunuzu yedekleyin.

Upscale videonun çözünürlüğünü yükseltir. Interpolation mevcut kareler arasına yeni kareler üretir (örneğin RIFE ile 24 FPS'ten 48 FPS'e). Bunlar temel karakter ve hareket hatalarını sihirli biçimde çözmez; yeni artefaktlar da oluşturabilir.

## 12. Workflow ve Claude Code entegrasyonu

Çalışan workflow'ları JSON olarak kaydedin. Modeller ve node sürümlerini not edin. Görsel üretimi, düzenleme, video ve upscale için ayrı workflow'lar daha kolay yönetilebilir.

ComfyUI yerel sunucusuna programatik istek gönderebiliriz. Önce UI'da çalışan workflow'u API formatında dışa aktarın; normal workflow JSON ile API formatı farklı olabilir.

Claude Code'a şu görev verilebilir:

> Çalışan ComfyUI sunucusunu ve FLUX/Wan API formatındaki workflow'ları analiz et. Mevcut kurulumu değiştirme. Python ile prompt, seed ve başlangıç görselini değiştirebilen; üretimi kuyruğa ekleyen, sonucu takip eden, çıktıyı ilgili sahne klasörüne kaydeden, süre ve hata raporu tutan modül hazırla. Harici API kullanma. Önce planı sun, onaydan sonra kısa bir testle doğrula.

## 13. Gerçek maliyet, benchmark ve lisans

400 watt ortalama toplam güç tüketen bir bilgisayar 10 saat üretimde yaklaşık 4 kWh elektrik tüketir. Kendi birim fiyatınızla çarpabilirsiniz. Donanım maliyeti ve zaman da hesaba dahil.

Test kayıtlarında model, çözünürlük, kare, üretim süresi, maksimum VRAM/RAM, başarısız deneme, kullanılabilir çıktı ve tahmini elektrik tüketimi yer alsın.

FLUX.1 Schnell Apache 2.0 lisansıyla yayımlanmıştır. FLUX.1 Dev model ağırlıklarının farklı koşulları vardır; üretilen çıktının lisansı ile modelin kullanım koşullarını ayırın. Resmî Wan 2.2 sürümlerinin ve üçüncü taraf modellerin lisanslarını kontrol edin.

## Bugünün uygulaması

ComfyUI'ı kurun. FLUX ile robot görselini oluşturun. Wan 5B ile üç saniyelik hareket deneyin. Üretim sürenizi, VRAM kullanımınızı ve hataları kaydedin. Aynı sahneyi farklı çözünürlükte karşılaştırın.

Bir sonraki bölümde ses, montaj ve otomasyonla bütün bu araçları bir araya getireceğiz.

— Hakan Adıyaman

[← Bölüm 3](03-gorsel-video-uretimi.md) · [Eğitim dizini](../README.md) · [Bölüm 5 →](05-film-studyosu-ve-otomasyon.md)
