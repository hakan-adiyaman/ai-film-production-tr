# AI Film Stüdyosu v0.2.0: altı sahneden finale

[Bölüm 5](../../dersler/05-film-studyosu-ve-otomasyon.md)'teki mimarinin çalışan en küçük hâli. Bir veya birden çok sahne JSON'unu okur, FFmpeg ile test görselleri ve videoları oluşturur, sonucu kontrol eder ve her denemeyi loga yazar. Film hattı klipleri birleştirir, hazır sesi ekler ve insan incelemesi için kontak sayfası üretir.

Şu an yalnızca `dry_run` sağlayıcısı var: FFmpeg ile birbirinden bağımsız test PNG ve MP4 dosyaları üretir. Ücretli servis veya GPU gerektirmeden üretim hattının iskeletini denemenizi sağlar. Gerçek yapay zekâ görseli, image-to-video bağlantısı veya animasyon üretmez; model ve seed bu sağlayıcıda yalnızca kayıt amaçlıdır. ComfyUI veya harici bir servisi `modules/generation.py` içine yeni bir sağlayıcı olarak ekleyebilirsiniz.

```text
ai-film-studio/
  run.py                  # Tek sahne üretim hattı
  film.py                 # Altı sahneyi üreten ücretsiz film hattı
  montaj.py               # Normalizasyon, birleştirme ve ses
  schemas/scene.schema.json # Sahne JSON şeması
  rapor.py                # Logdan sahne bazında özet
  configs/budget.json     # Proje ve sahne harcama limitleri
  projects/robot-filmi/scenes/ # scene_01.json ... scene_06.json
  modules/
    scene.py              # Sahne JSON okuma ve doğrulama
    generation.py         # Görsel/video sağlayıcıları (dry_run)
    budget.py             # Harcama limiti ve onay kontrolü
    quality_control.py    # Süre, FPS, çözünürlük ve kontak sayfası
    media.py              # FFmpeg ve ffprobe yardımcıları
    run_log.py            # JSONL üretim kaydı
  logs/                   # <proje>.jsonl (depoya eklenmez)
  previews/               # Üretilen önizlemeler (depoya eklenmez)
  exports/                # Film, kontak sayfası ve manifest
```

## Gereksinimler

Python 3.10+, FFmpeg ve ffprobe. Ek Python paketi gerekmez.

## Kullanım

```bash
cd ornekler/ai-film-studio
python run.py projects/robot-filmi/scenes/scene_03.json
python rapor.py robot-filmi
```

| Seçenek | Ne yapar |
| --- | --- |
| `--onay` | Tahmini maliyeti 0'dan büyük adımlara izin verir. Onay yoksa ücretli adım başlamaz. |
| `--zorla` | `approved` durumundaki sahneyi yeniden üretir. Varsayılan olarak onaylı sahneler korunur. |

## Tam film: 30 saniyelik ücretsiz teknik test

```bash
python film.py projects/robot-filmi
python rapor.py robot-filmi
```

Varsayılan olarak altı adet 5 saniyelik test klibi kullanılır. Sahneler dosya adına göre sıralanır ve her sahnenin yeni, QC'den geçmiş video yolu montaja aktarılır. Ücretli sağlayıcı içeren veya onaylanmış sahne varsa film hattı başlamaz (onaylanmış sahne için açıkça `--zorla` verilebilir; ücretli sağlayıcı yine kabul edilmez).

Her çalışma `exports/robot-filmi/<run_id>/` altında şunları üretir:

- `film.mp4`: ilk sahnenin çözünürlüğü ve FPS'i, H.264/yuv420p + AAC, yaklaşık 30 saniye.
- `kontak.png`: her satır bir sahne, her satırda zamana göre sıralı üç kare. Dosya sırası manifestteki `scene_order` alanına karşılık gelir.
- `test_tonu.wav`: loudnorm ve ses hattını denemek için üretilen sentetik 440 Hz ton; gerçek müzik veya ses efekti değildir.
- `manifest.json`: klip sırası, kullanılan dosyalar, maliyet ve final QC sonucu.

Kendi hazırlanmış ses miksinizi kullanmak için `python film.py projects/robot-filmi --audio ses.wav` çalıştırın. Montaj kaynak kliplerin seslerini atar, hazır miksin süresini filme uyarlar (kısa ise sessizlikle uzatır), tek geçişli loudnorm ile -14 LUFS hedefler ve AAC ses üretir. Ses/müzik/efektleri önce kendiniz mikslemelisiniz; ölçülen LUFS değerinin hedefe tam eşit olduğu garanti edilmez. Test tonu hiçbir AI kredisi harcamaz.

### Mevcut video dosyalarını birleştirme

```bash
python montaj.py sahne01.mp4 sahne02.mp4 --output final.mp4 --audio ses.wav
```

Klipler yeniden kodlanarak ortak çözünürlük/FPS, kare piksel oranı ve piksel biçimine getirilir; farklı en-boy oranlarında siyah dolgu ile kırpma önlenir. Varsayılan 1920×1080 / 24 FPS ayarını `--width`, `--height`, `--fps` ile değiştirebilirsiniz. Ses verilmezse sessiz AAC akışı eklenir. Var olan çıktıların üzerine yazılmaz.

### Sahne JSON şeması

[schemas/scene.schema.json](schemas/scene.schema.json) zorunlu alanları, türleri ve desteklenen durumları tarif eder. Python doğrulayıcı üretimden önce çalışır (sonlu sayı, tam sayı piksel boyutları ve güvenli dosya kimliği gibi ek kontroller). Editörünüzde JSON Schema doğrulamasını açarak kendi JSON dosyanızı hazırlayabilirsiniz.

## Sahne JSON'una eklenen alanlar

```json
"generation": {
  "image": {"provider": "dry_run", "model": "test-pattern", "seed": 42, "estimated_cost": 0},
  "video": {"provider": "dry_run", "model": "test-pattern", "seed": 42, "estimated_cost": 0}
}
```

Model, seed ve tahmini maliyet sahneyle birlikte saklanır. Böylece hangi sahnenin hangi koşullarda üretildiği ve ne kadara mal olduğu sonradan izlenebilir.

## Otomatik testler

```bash
python -m pip install jsonschema==4.26.0  # yalnızca şema testi için
python -m unittest discover -s tests -v
```

FFmpeg ve ffprobe mevcutsa ücretsiz entegrasyon testleri de çalışır. GitHub Actions her push ve pull request'te testleri ve tam 30 saniyelik dry_run hattını çalıştırır. CI çıktıları 7 gün süreyle test artefaktları olarak saklanır. Üretim için jsonschema kurulumu gerekmez. Her çalışma `previews/<proje>/<sahne>/<run_id>/` altında ayrı çıktı oluşturur; önceki renderların üzerine yazılmaz.

## Bütçe kuralları

- Tahmini maliyeti olan adım `--onay` olmadan başlamaz.
- Logdaki gerçek harcama ile tahmini maliyetin toplamı proje veya sahne limitini aşacaksa adım başlamaz.
- Durdurulan adımlar `skipped_budget` olarak loglanır.

Bu kontrol tek süreçteki tahmin ve kayıtlı maliyetleri kapsar. Gerçek ücretli sağlayıcı eklenecekse tahminin aşılması, başarısız olup ücretlendirilen istekler, eşzamanlı bütçe rezervasyonu ve sağlayıcının harcama limiti ayrıca ele alınmalıdır. Şu an hiçbir gerçek ücretli sağlayıcı yoktur.

## Doğrulanmış teknik test

v0.2.0 geliştirme ortamında FFmpeg test desenleriyle yapılan kontrol: altı sahne, 30.000 saniye, 1920×1080, 24 FPS, H.264 ve 48 kHz stereo AAC; sentetik sesin ölçülen entegre loudness değeri -14.05 LUFS. 17 otomatik test geçti, üretim kredisi 0. Bu yalnızca test hattının doğrulamasıdır; gerçek AI modeli kalitesi, maliyeti veya hız benchmark'ı değildir.

## Sınırlar

Otomatik kontrol ffprobe üzerinden süre, ortalama FPS ve çözünürlük bilgilerini doğrular. Bütün karelerin hatasız çözülebildiğini garanti etmez. Hareket kalitesi, karakter tutarlılığı ve hikâye için videoyu kendiniz izleyin. Kontak sayfası örnek kareleri karşılaştırmak içindir; her kareyi veya hareketi doğrulamaz. Gerçek ComfyUI workflow'u, gerçek animasyon ve model benchmark'ları henüz yoktur.
