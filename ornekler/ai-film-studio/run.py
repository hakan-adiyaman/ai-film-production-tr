"""Bir sahneyi baştan sona üretir: görsel → video → kalite kontrolü.

Kullanım:
    python run.py projects/robot-filmi/scenes/scene_03.json
    python run.py projects/robot-filmi/scenes/scene_03.json --onay   # ücretli adımlara izin
    python run.py projects/robot-filmi/scenes/scene_03.json --zorla  # onaylı sahneyi yeniden üret
"""

import argparse
import sys
from pathlib import Path

from modules.budget import Butce, ButceHatasi
from modules.generation import UretimHatasi, saglayici_al
from modules.quality_control import video_kontrol
from modules.run_log import Kronometre, UretimLogu
from modules.scene import SahneHatasi, sahne_oku

KOK = Path(__file__).resolve().parent
ASAMALAR = ["image", "video"]


def main():
    p = argparse.ArgumentParser(description="Tek sahne üretim hattı")
    p.add_argument("sahne")
    p.add_argument("--onay", action="store_true", help="Ücretli üretim adımlarına onay ver")
    p.add_argument("--zorla", action="store_true", help="Onaylı (approved) sahneyi yine de üret")
    args = p.parse_args()

    kod, _ = sahne_uret(args.sahne, onay=args.onay, zorla=args.zorla)
    return kod


def sahne_uret(sahne_yolu, *, onay=False, zorla=False, kok=KOK):
    """Tek sahne: (çıkış kodu, başarılı QC'den geçen kesin video yolu)."""
    kok = Path(kok)
    sahne_yolu = Path(sahne_yolu).resolve()
    proje = sahne_yolu.parent.parent.name
    try:
        log = UretimLogu(kok / "logs", proje)
    except ValueError as e:
        print(f"HATA: {e}")
        return 1, None

    try:
        sahne = sahne_oku(sahne_yolu)
    except SahneHatasi as e:
        log.yaz(scene_id=sahne_yolu.stem, stage="load", status="error", error=str(e))
        print(f"HATA: {e}")
        return 1, None

    sid = sahne["scene_id"]
    if sahne["status"] == "approved" and not zorla:
        log.yaz(scene_id=sid, stage="all", status="skipped_approved")
        print(f"{sid} onaylı; korunuyor (yeniden üretmek için --zorla).")
        return 0, None

    try:
        butce = Butce(kok / "configs" / "budget.json", log)
    except ButceHatasi as e:
        log.yaz(scene_id=sid, stage="budget", status="error", error=str(e))
        print(f"HATA: {e}")
        return 2, None
    # Her deneme ayrı dizinde; önceki renderlar korunur.
    cikti_klasoru = kok / "previews" / proje / sid / log.calisma_id
    video_yolu = None

    for asama in ASAMALAR:
        ayar = sahne["generation"][asama]
        tahmini = ayar["estimated_cost"]
        ortak = dict(
            scene_id=sid, stage=asama, provider=ayar["provider"], model=ayar.get("model"),
            seed=ayar.get("seed"), params=ayar.get("params", {}), estimated_cost=tahmini,
        )
        try:
            butce.kontrol(sid, tahmini, onay)
        except ButceHatasi as e:
            log.yaz(**ortak, status="skipped_budget", actual_cost=0, error=str(e))
            print(f"DURDU [{asama}]: {e}")
            return 2, None

        try:
            with Kronometre() as k:
                sonuc = saglayici_al(ayar["provider"]).uret(asama, sahne, ayar, cikti_klasoru)
        except UretimHatasi as e:
            log.yaz(**ortak, status="error", actual_cost=0, duration_s=k.sure, error=str(e))
            print(f"HATA [{asama}]: {e}")
            return 3, None

        log.yaz(**ortak, status="ok", actual_cost=sonuc["actual_cost"],
                model_version=sonuc.get("model_version"), duration_s=k.sure, output=sonuc["output"])
        print(f"OK [{asama}] {sonuc['output']} ({k.sure} sn, {sonuc['actual_cost']} {butce.birim})")
        if asama == "video":
            video_yolu = sonuc["output"]

    if video_yolu:
        qc = video_kontrol(video_yolu, sahne)
        log.yaz(scene_id=sid, stage="qc", status="ok" if qc["passed"] else "qc_failed",
                output=video_yolu, qc=qc)
        if qc["passed"]:
            print(f"QC geçti: {qc['measured']}. Hareket ve karakter için insan incelemesi gerekli.")
        else:
            print("QC sorunları:\n  - " + "\n  - ".join(qc["problems"]))
            return 4, None
    return 0, video_yolu


if __name__ == "__main__":
    sys.exit(main())
