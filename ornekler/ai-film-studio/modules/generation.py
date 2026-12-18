"""Görsel ve video üretim sağlayıcıları.

Her sağlayıcı aynı arayüzü uygular: uret(asama, sahne, ayar, cikti_klasoru)
ve {"output": dosya_yolu, "actual_cost": sayı, "model_version": metin} döndürür.

Şu an yalnızca "dry_run" sağlayıcısı var: FFmpeg ile test görüntüsü
oluşturur, ücret ödemeden bütün hattı denemeye yarar. ComfyUI veya
harici bir servis eklemek için yeni bir sınıf yazıp SAGLAYICILAR'a ekleyin.
"""

import subprocess
from pathlib import Path


class UretimHatasi(RuntimeError):
    pass


class DryRunSaglayici:
    ad = "dry_run"

    def uret(self, asama, sahne, ayar, cikti_klasoru):
        cikti_klasoru = Path(cikti_klasoru)
        cikti_klasoru.mkdir(parents=True, exist_ok=True)
        w, h = sahne["resolution"]["width"], sahne["resolution"]["height"]
        sid = sahne["scene_id"]

        if asama == "image":
            cikti = cikti_klasoru / f"{sid}_image.png"
            komut = ["ffmpeg", "-n", "-loglevel", "error", "-f", "lavfi",
                     "-i", f"testsrc2=size={w}x{h}", "-frames:v", "1", str(cikti)]
        elif asama == "video":
            cikti = cikti_klasoru / f"{sid}_video.mp4"
            komut = ["ffmpeg", "-n", "-loglevel", "error", "-f", "lavfi",
                     "-i", f"testsrc2=size={w}x{h}:rate={sahne['fps']}",
                     "-t", str(sahne["duration_seconds"]),
                     "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p", str(cikti)]
        else:
            raise UretimHatasi(f"dry_run '{asama}' aşamasını desteklemiyor")

        try:
            sonuc = subprocess.run(komut, capture_output=True, text=True)
        except OSError as e:
            raise UretimHatasi(f"FFmpeg çalıştırılamadı: {e}") from e
        if sonuc.returncode != 0:
            raise UretimHatasi(sonuc.stderr.strip() or "ffmpeg hatası")
        return {"output": str(cikti), "actual_cost": 0, "model_version": "ffmpeg-testsrc2"}


SAGLAYICILAR = {DryRunSaglayici.ad: DryRunSaglayici()}


def saglayici_al(ad):
    if ad not in SAGLAYICILAR:
        raise UretimHatasi(f"Tanımsız sağlayıcı: {ad} (mevcut: {', '.join(SAGLAYICILAR)})")
    return SAGLAYICILAR[ad]
