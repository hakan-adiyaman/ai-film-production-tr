"""Üretim logundan sahne bazında özet çıkarır: deneme, hata, maliyet, süre.

Kullanım:
    python rapor.py robot-filmi
"""

import sys
from collections import defaultdict
from pathlib import Path

from modules.run_log import UretimLogu

KOK = Path(__file__).resolve().parent


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 1
    try:
        log = UretimLogu(KOK / "logs", sys.argv[1])
    except ValueError as e:
        print(f"HATA: {e}")
        return 1
    kayitlar = log.kayitlar()
    if not kayitlar:
        print(f"Kayıt yok: {log.yol}")
        return 0

    ozet = defaultdict(lambda: {"deneme": 0, "hata": 0, "qc_hata": 0, "durdurulan": 0, "maliyet": 0, "sure": 0.0})
    for k in kayitlar:
        s = ozet[k.get("scene_id", "?")]
        if k.get("stage") in ("image", "video") and k.get("status") in ("ok", "error"):
            s["deneme"] += 1
        if k.get("status") == "skipped_budget":
            s["durdurulan"] += 1
        if k.get("status") == "error":
            s["hata"] += 1
        if k.get("status") == "qc_failed":
            s["qc_hata"] += 1
        s["maliyet"] += k.get("actual_cost") or 0
        s["sure"] += k.get("duration_s") or 0

    print(f"{'Sahne':<12}{'Deneme':>8}{'Hata':>6}{'QC hata':>9}{'Bütçe dur.':>12}{'Maliyet':>9}{'Süre (sn)':>11}")
    for sid, s in sorted(ozet.items()):
        print(f"{sid:<12}{s['deneme']:>8}{s['hata']:>6}{s['qc_hata']:>9}{s['durdurulan']:>12}{s['maliyet']:>9}{s['sure']:>11.1f}")
    print(f"\nToplam maliyet: {log.harcanan()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
