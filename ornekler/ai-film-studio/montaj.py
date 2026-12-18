"""Sıralı klipleri ortak formata dönüştürür, birleştirir, ses ekler.

python montaj.py sahne01.mp4 sahne02.mp4 --output film.mp4 --audio ses.wav
"""
import argparse
import math
import tempfile
from pathlib import Path

from modules.media import MedyaHatasi, ffmpeg, probe


def montaj(videolar, cikti, *, ses=None, width=1920, height=1080, fps=24):
    """Görüntüleri sırayla birleştir; kaynak seslerini değil, verilen ses katmanını kullan."""
    videolar = [Path(v).resolve() for v in videolar]
    cikti = Path(cikti).resolve()
    if not videolar or any(not v.is_file() for v in videolar):
        raise MedyaHatasi("En az bir geçerli video gerekli; eksik klip var.")
    if cikti.exists() or cikti.suffix.lower() != ".mp4":
        raise MedyaHatasi("Yeni bir .mp4 çıktı yolu gerekli; eski çıktı korunur.")
    if any(type(v) is not int or v <= 0 or v % 2 for v in (width, height)) or not math.isfinite(fps) or fps <= 0:
        raise MedyaHatasi("Çözünürlük pozitif çift tamsayı, FPS pozitif olmalı.")
    if ses is not None and not Path(ses).is_file():
        raise MedyaHatasi("Ses dosyası bulunamadı.")
    cikti.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="montaj-", dir=cikti.parent) as temp:
        tmp = Path(temp)
        normal = []
        for i, v in enumerate(videolar):
            hedef = tmp / f"clip_{i:04}.mp4"
            ffmpeg("-i", v, "-map", "0:v:0", "-an",
                   "-vf", f"scale={width}:{height}:force_original_aspect_ratio=decrease:force_divisible_by=2,"
                          f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2,setsar=1,fps={fps},format=yuv420p",
                   "-c:v", "libx264", "-threads", "2", "-preset", "veryfast", "-crf", "20", hedef)
            normal.append(hedef)
        liste = tmp / "concat.txt"
        liste.write_text("".join(f"file '{p.name}'\n" for p in normal), encoding="utf-8")
        birlesik = tmp / "joined.mp4"
        ffmpeg("-f", "concat", "-safe", "1", "-i", liste, "-c:v", "copy", "-an", birlesik)
        sure = float(probe(birlesik)["format"]["duration"])
        if not math.isfinite(sure) or sure <= 0:
            raise MedyaHatasi("Birleşik video süresi geçersiz.")
        if ses is None:
            ses_girdi = ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"]
            filtre = f"atrim=duration={sure}"
        else:
            ses_girdi = ["-i", Path(ses).resolve()]
            # Tek geçişli loudnorm: hedef, kesin ölçüm garantisi değildir.
            filtre = f"apad,atrim=duration={sure},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000"
        final = tmp / "final.mp4"
        ffmpeg("-i", birlesik, *ses_girdi, "-map", "0:v:0", "-map", "1:a:0",
               "-af", filtre, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
               "-ar", "48000", "-ac", "2", "-t", sure, "-movflags", "+faststart", final)
        veri = probe(final)
        if not any(a["codec_type"] == "audio" for a in veri["streams"]):
            raise MedyaHatasi("Final ses akışı eksik.")
        # Sonuç tamamlanmadan hedefe yazılmaz; mevcut dosyaların üzerine yazılmaz.
        with cikti.open("xb") as f, final.open("rb") as g:
            import shutil
            shutil.copyfileobj(g, f)
    return cikti


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("videolar", nargs="+", help="Film sırasındaki klipler")
    p.add_argument("--output", required=True)
    p.add_argument("--audio", help="Hazır miks (müzik/efekt/konuşma); yoksa sessiz ses akışı")
    p.add_argument("--width", type=int, default=1920)
    p.add_argument("--height", type=int, default=1080)
    p.add_argument("--fps", type=float, default=24)
    a = p.parse_args()
    try:
        print(montaj(a.videolar, a.output, ses=a.audio, width=a.width, height=a.height, fps=a.fps))
    except (MedyaHatasi, OSError, ValueError) as e:
        p.exit(1, f"HATA: {e}\n")


if __name__ == "__main__":
    main()
