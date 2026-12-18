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
