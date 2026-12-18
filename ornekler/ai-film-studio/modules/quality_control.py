"""Programatik kalite kontrolü: süre, FPS, çözünürlük, dosyanın açılabilirliği.

Hareket kalitesi, karakter tutarlılığı ve hikâye bu kontrollerin
kapsamında değildir; onlar için insan incelemesi gerekir.
"""

import json
import math
import subprocess


def video_kontrol(yol, sahne, sure_toleransi=0.1):
    try:
        sonuc = subprocess.run(
            ["ffprobe", "-v", "error", "-select_streams", "v:0",
             "-show_entries", "stream=width,height,avg_frame_rate:format=duration",
             "-of", "json", yol],
            capture_output=True, text=True,
        )
    except OSError as e:
        return {"passed": False, "problems": [f"ffprobe çalıştırılamadı: {e}"]}
    if sonuc.returncode != 0:
        return {"passed": False, "problems": [f"Dosya açılamadı: {sonuc.stderr.strip()}"]}

    try:
        veri = json.loads(sonuc.stdout)
        akis = veri["streams"][0]
        pay, payda = akis["avg_frame_rate"].split("/")
        fps = float(pay) / float(payda)
        sure = float(veri["format"]["duration"])
        if not math.isfinite(fps) or fps <= 0 or not math.isfinite(sure) or sure <= 0:
            raise ValueError("geçersiz FPS/süre")
    except (ValueError, KeyError, IndexError, TypeError, ZeroDivisionError) as e:
        return {"passed": False, "problems": [f"Video bilgileri okunamadı: {e}"]}

    sorunlar = []
    beklenen = sahne["resolution"]
    if (akis.get("width"), akis.get("height")) != (beklenen["width"], beklenen["height"]):
        sorunlar.append(f"Çözünürlük {akis.get('width')}x{akis.get('height')}, beklenen {beklenen['width']}x{beklenen['height']}")
    if abs(fps - sahne["fps"]) > 0.01:
        sorunlar.append(f"FPS {fps:.2f}, beklenen {sahne['fps']}")
    if abs(sure - sahne["duration_seconds"]) > sure_toleransi:
        sorunlar.append(f"Süre {sure:.2f} sn, beklenen {sahne['duration_seconds']} sn")

    return {
        "passed": not sorunlar,
        "problems": sorunlar,
        "measured": {"width": akis.get("width"), "height": akis.get("height"), "fps": round(fps, 3), "duration": round(sure, 3)},
    }


def kontak_sayfasi(videolar, cikti, *, kare_sayisi=3):
    """Her klipten eşit aralıklı örnekler; her satır bir sahne, sütunlar zaman sırası."""
    from pathlib import Path
    import tempfile
    from .media import MedyaHatasi, ffmpeg, probe

    videolar = [Path(v).resolve() for v in videolar]
    cikti = Path(cikti).resolve()
    if not videolar or not 1 <= kare_sayisi <= 10 or len(videolar) > 30:
        raise MedyaHatasi("1–30 klip ve sahne başına 1–10 kare gerekli.")
    if cikti.exists() or cikti.suffix.lower() != ".png":
        raise MedyaHatasi("Yeni bir .png çıktı yolu gerekli.")
    cikti.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="kontak-", dir=cikti.parent) as temp:
        tmp = Path(temp)
        for i, video in enumerate(videolar):
            sure = float(probe(video)["format"]["duration"])
            if not math.isfinite(sure) or sure <= 0:
                raise MedyaHatasi(f"Video süresi geçersiz: {video}")
            for j in range(kare_sayisi):
                # Ortadaki örnekler: başlangıç/bitiş kesimlerinin hemen üzerine düşmez.
                t = sure * (j + 0.5) / kare_sayisi
                kare = tmp / f"frame_{i*kare_sayisi+j:04}.png"
                ffmpeg("-ss", f"{t:.6f}", "-i", video, "-map", "0:v:0", "-frames:v", "1",
                       "-vf", "scale=320:180:force_original_aspect_ratio=decrease:force_divisible_by=2,"
                              "pad=320:180:(ow-iw)/2:(oh-ih)/2,setsar=1", "-threads", "1", kare)
                if not kare.is_file():
                    raise MedyaHatasi(f"Kare alınamadı: {video}, {t:.2f} sn")
        ffmpeg("-framerate", "1", "-start_number", "0", "-i", tmp / "frame_%04d.png",
               "-vf", f"tile={kare_sayisi}x{len(videolar)}:padding=4:margin=4:color=black",
               "-frames:v", "1", "-threads", "1", cikti)
    if not cikti.is_file():
        raise MedyaHatasi("Kontak sayfası oluşturulamadı.")
    return cikti
