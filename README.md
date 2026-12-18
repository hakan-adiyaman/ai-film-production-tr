# Sıfırdan Yapay Zekâ ile Film Üretimi

**Hakan Adıyaman tarafından hazırlanan ücretsiz Türkçe eğitim serisi.**

Bir süredir yapay zekâ ile kısa filmler ve animasyonlar üretiyorum. Bu süreçte öğrendiklerimi, kullandığım araçları, geliştirdiğim yöntemleri ve karşılaştığım problemleri burada paylaşmak istiyorum.

Amacım yalnızca birkaç yapay zekâ aracını kullanmayı öğretmek değil. Hiçbir teknik bilginiz olmasa bile bir fikri alıp baştan sona kendi filminize dönüştürebilmeniz için bir yol haritası oluşturmak.

## Eğitim serisi

| Bölüm | Makale | İçerik |
| --- | --- | --- |
| 01 | [Film üretiminin temelleri](dersler/01-temeller.md) | Üretim yöntemleri, fikir, senaryo, storyboard, prompt |
| 02 | [Kod tabanlı animasyon](dersler/02-kod-tabanli-animasyon.md) | Claude Code, Lemo-Opuscar, Remotion, FFmpeg |
| 03 | [Görsel ve sinematik video üretimi](dersler/03-gorsel-video-uretimi.md) | Karakter tutarlılığı, referanslar, kamera, video modelleri |
| 04 | [Yerel yapay zekâ üretimi](dersler/04-yerel-uretim.md) | ComfyUI, FLUX, Wan, donanım ve optimizasyon |
| 05 | [Film stüdyosu ve otomasyon](dersler/05-film-studyosu-ve-otomasyon.md) | Seslendirme, kurgu, otomasyon, maliyet ve kalite kontrolü |

## Uygulama projesi

Beş bölüm boyunca, terk edilmiş bir şehirde canlı bir çiçek bulan küçük bir robotun 30 saniyelik hikâyesini örnek alacağız.

- [Senaryo ve storyboard](ornekler/robot-filmi/README.md)
- [Sahne verisi örneği](ornekler/robot-filmi/scene_03.json)
- [Claude Code proje kuralları örneği](ornekler/robot-filmi/CLAUDE.md)
- [Kopyalanabilir üretim promptları](prompts/README.md)
- [Çalışan stüdyo: altı sahne, montaj, ses ve kalite kontrolü](ornekler/ai-film-studio/README.md)
- [ComfyUI workflow kaynakları](workflows/README.md)
- [Resmî dokümantasyon ve model kaynakları](kaynaklar/README.md)

## Hızlı başlangıç — v0.2.0

Python 3.10+ ve FFmpeg/ffprobe kuruluysa örnek filmin 30 saniyelik **teknik testini** API anahtarı, GPU veya üretim kredisi olmadan çalıştırabilirsiniz:

```bash
git clone https://github.com/hakan-adiyaman/ai-film-production-tr.git
cd ai-film-production-tr/ornekler/ai-film-studio
python film.py projects/robot-filmi
python rapor.py robot-filmi
```

Altı sahnenin geçici test videoları, 1920×1080 / 24 FPS montaj, sentetik ses, 18 karelik kontak sayfası ve üretim manifesti oluşur. Bunlar gerçek robot animasyonu değil, hattın teknik çıktılarıdır. [Sahne JSON şeması](ornekler/ai-film-studio/schemas/scene.schema.json) ve [otomatik testler](ornekler/ai-film-studio/tests/) de kullanılabilir.

## Nasıl ilerlemeli?

1. Önce ilk makaleyi okuyup kendi hikâyenizi planlayın.
2. Bilgisayarınızda kısa bir kod tabanlı animasyon deneyin.
3. Aynı sahneyi görsel ve video modelleriyle karşılaştırın.
4. Donanımınız uygunsa yerel modelleri çalıştırın.
5. Ses, kurgu, kalite kontrolü ve otomasyonla sistemi tamamlayın.

> Eğitim ücretsizdir; bazı araçlar, modeller, API'ler ve üretim hizmetleri ücretli olabilir. Donanım, model ve yazılım sürümlerine göre sonuçlar değişir. Örnek film ve benchmark sonuçları henüz burada doğrulanmış çıktı olarak paylaşılmamıştır.

## Lisans

- Bu depodaki Hakan Adıyaman'a ait özgün eğitim metinleri, açıklamalar, senaryo, storyboard, örnek promptlar ve sahne verileri: [CC BY 4.0](LICENSE-CONTENT). Paylaşabilir ve uyarlayabilirsiniz; kaynak gösterin, lisans bağlantısını ekleyin ve değişiklikleri belirtin.
- Yazılım kaynak kodu, testler, JSON şeması ve çalıştırma/CI yapılandırmaları: [MIT](LICENSE). Telif ve lisans bildirimlerini koruyun.
- Üçüncü taraf araçlar, bağlantılar, modeller, marka adları, ağırlıklar ve başka hak sahiplerine ait varlıklar bu lisansların kapsamına girmez; kendi koşulları geçerlidir.

Örnek kaynak gösterimi: Hakan Adıyaman, *Sıfırdan Yapay Zekâ ile Film Üretimi*, [GitHub](https://github.com/hakan-adiyaman/ai-film-production-tr), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); değişiklik yapıldıysa belirtin.

## İletişim

X: [@hakan_adiyaman](https://x.com/hakan_adiyaman)

— Hakan Adıyaman
