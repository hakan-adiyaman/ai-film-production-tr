"""Ücretsiz, altı sahnelik dry_run → QC → montaj → kontak sayfası.

python film.py projects/robot-filmi
"""
import argparse
import json
from pathlib import Path

from modules.media import MedyaHatasi, ffmpeg
from modules.quality_control import kontak_sayfasi, video_kontrol
from modules.run_log import UretimLogu, Kronometre
from modules.scene import SahneHatasi, sahne_oku
from montaj import montaj
from run import KOK, sahne_uret


def film_uret(proje_yolu, *, ses=None, zorla=False, kok=KOK):
    """Sadece sıfır maliyetli dry_run; hiçbir ücretli sağlayıcıya geçiş yapmaz."""
    proje_yolu, kok = Path(proje_yolu).resolve(), Path(kok)
    yollar = sorted((proje_yolu / "scenes").glob("scene_*.json"))
    if not yollar:
        raise SahneHatasi("scenes/ altında scene_*.json bulunamadı.")
    sahneler = [sahne_oku(yol) for yol in yollar]
    kimlikler = [s["scene_id"] for s in sahneler]
    if len(set(kimlikler)) != len(kimlikler) or any(y.stem != s["scene_id"] for y, s in zip(yollar, sahneler)):
        raise SahneHatasi("Sahne kimlikleri benzersiz olmalı ve dosya adıyla eşleşmeli.")
    if len(sahneler) > 30:
        raise SahneHatasi("Tek kontak sayfası en fazla 30 sahneyi destekler.")
    for s in sahneler:
        if s["status"] == "approved" and not zorla:
            raise SahneHatasi(f"{s['scene_id']} onaylı; korunuyor. Yeniden üretim için --zorla.")
        if any(a["provider"] != "dry_run" or a["estimated_cost"] != 0 for a in s["generation"].values()):
            raise SahneHatasi("film.py yalnızca sıfır maliyetli dry_run sahnelerini kabul eder.")
    if ses is not None and not Path(ses).is_file():
        raise MedyaHatasi("Ses dosyası bulunamadı.")
    log = UretimLogu(kok / "logs", proje_yolu.name)
    cikti = kok / "exports" / proje_yolu.name / log.calisma_id
    cikti.mkdir(parents=True, exist_ok=False)
    klipler = []
    for yol in yollar:
        kod, video = sahne_uret(yol, zorla=zorla, kok=kok)
        if kod or not video:
            raise MedyaHatasi(f"{yol.name} tamamlanamadı; montaj durduruldu.")
        klipler.append(Path(video))
    sure = sum(s["duration_seconds"] for s in sahneler)
    # Demo ses: gerçek müzik veya efekt değil; loudnorm hattını sınayan sentetik ton.
    if ses is None:
        ses = cikti / "test_tonu.wav"
        ffmpeg("-f", "lavfi", "-i", "sine=frequency=440:sample_rate=48000",
               "-t", sure, "-af", "volume=0.1", ses)
    ilk = sahneler[0]
    with Kronometre() as k:
        final = montaj(klipler, cikti / "film.mp4", ses=ses,
                       width=ilk["resolution"]["width"], height=ilk["resolution"]["height"], fps=ilk["fps"])
    qc = video_kontrol(str(final), dict(ilk, duration_seconds=sure),
                       sure_toleransi=max(0.1, len(klipler) / ilk["fps"]))
    log.yaz(scene_id="film", stage="montage", status="ok" if qc["passed"] else "qc_failed",
            output=str(final), actual_cost=0, duration_s=k.sure, qc=qc)
    if not qc["passed"]:
        raise MedyaHatasi("Final QC başarısız: " + "; ".join(qc["problems"]))
    with Kronometre() as k:
        kontak = kontak_sayfasi(klipler, cikti / "kontak.png")
    log.yaz(scene_id="film", stage="contact_sheet", status="ok", actual_cost=0,
            output=str(kontak), duration_s=k.sure)
    manifest = {"mode": "dry_run", "actual_cost": 0, "scene_order": kimlikler,
                "inputs": [str(p) for p in klipler], "audio": str(ses), "film": str(final),
                "contact_sheet": str(kontak), "frames_per_scene": 3,
                "qc": qc, "human_review_required": True}
    (cikti / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    return cikti


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("proje")
    p.add_argument("--audio", help="Test tonu yerine hazır ses miksi")
    p.add_argument("--zorla", action="store_true")
    a = p.parse_args()
    try:
        print(f"Film, kontak sayfası ve manifest: {film_uret(a.proje, ses=a.audio, zorla=a.zorla)}")
    except (MedyaHatasi, SahneHatasi, OSError, ValueError) as e:
        p.exit(1, f"HATA: {e}\n")


if __name__ == "__main__":
    main()
