# AI Film Stüdyosu: modüller ve loglar

[Bölüm 5](../../dersler/05-film-studyosu-ve-otomasyon.md)'teki mimarinin çalışan en küçük hâli. Bir sahne JSON'unu okur, FFmpeg ile test görseli ve video oluşturur, sonucu kontrol eder ve her denemeyi loga yazar.

Şu an yalnızca `dry_run` sağlayıcısı var: FFmpeg ile birbirinden bağımsız test PNG ve MP4 dosyaları üretir. Ücretli servis veya GPU gerektirmeden üretim hattının iskeletini denemenizi sağlar. Gerçek yapay zekâ görseli, image-to-video bağlantısı veya animasyon üretmez; model ve seed bu sağlayıcıda yalnızca kayıt amaçlıdır. ComfyUI veya harici bir servisi `modules/generation.py` içine yeni bir sağlayıcı olarak ekleyebilirsiniz.

```text
ai-film-studio/
  run.py                  # Tek sahne üretim hattı
  rapor.py                # Logdan sahne bazında özet
  configs/budget.json     # Proje ve sahne harcama limitleri
  projects/robot-filmi/scenes/scene_03.json
  modules/
    scene.py              # Sahne JSON okuma ve doğrulama
    generation.py         # Görsel/video sağlayıcıları (dry_run)
    budget.py             # Harcama limiti ve onay kontrolü
    quality_control.py    # Süre, FPS, çözünürlük kontrolü
    run_log.py            # JSONL üretim kaydı
  logs/                   # <proje>.jsonl (depoya eklenmez)
  previews/               # Üretilen önizlemeler (depoya eklenmez)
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
python -m unittest discover -s tests -v
```

FFmpeg ve ffprobe mevcutsa ücretsiz entegrasyon testi de çalışır. Her çalışma `previews/<proje>/<sahne>/<run_id>/` altında ayrı çıktı oluşturur; önceki renderların üzerine yazılmaz.

## Bütçe kuralları

- Tahmini maliyeti olan adım `--onay` olmadan başlamaz.
- Logdaki gerçek harcama ile tahmini maliyetin toplamı proje veya sahne limitini aşacaksa adım başlamaz.
- Durdurulan adımlar `skipped_budget` olarak loglanır.

Bu kontrol tek süreçteki tahmin ve kayıtlı maliyetleri kapsar. Gerçek ücretli sağlayıcı eklenecekse tahminin aşılması, başarısız olup ücretlendirilen istekler, eşzamanlı bütçe rezervasyonu ve sağlayıcının harcama limiti ayrıca ele alınmalıdır. Şu an hiçbir gerçek ücretli sağlayıcı yoktur.

## Sınırlar

Otomatik kontrol ffprobe üzerinden süre, ortalama FPS ve çözünürlük bilgilerini doğrular. Bütün karelerin hatasız çözülebildiğini garanti etmez. Hareket kalitesi, karakter tutarlılığı ve hikâye için videoyu kendiniz izleyin.
