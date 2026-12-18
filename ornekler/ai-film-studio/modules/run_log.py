"""Üretim kayıtları (logs/<proje>.jsonl).

Her deneme tek satırlık bir JSON kaydıdır: hangi sahne, hangi aşama,
hangi model ve sürüm, seed, maliyet, süre, sonuç ve hata.
Bu kayıtlar maliyet ve hata analizinin kaynağıdır.
"""

import json
import time
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

from .scene import kimlik_gecerli

GIZLI_ANAHTAR_PARCALARI = ("key", "token", "secret", "password", "auth")


def _temizle(veri):
    """Adı bilinen gizli alanları maskeler; serbest metinler için garanti vermez."""
    if isinstance(veri, dict):
        return {
            k: ("***" if any(p in k.lower() for p in GIZLI_ANAHTAR_PARCALARI) else _temizle(v))
            for k, v in veri.items()
        }
    if isinstance(veri, list):
        return [_temizle(v) for v in veri]
    return veri


class UretimLogu:
    def __init__(self, log_klasoru, proje):
        if not kimlik_gecerli(proje):
            raise ValueError("Proje adı harf, rakam, tire ve alt çizgiden oluşmalı")
        self.yol = Path(log_klasoru) / f"{proje}.jsonl"
        self.yol.parent.mkdir(parents=True, exist_ok=True)
        self.proje = proje
        self.calisma_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "-" + uuid4().hex[:12]

    def yaz(self, **kayit):
        kayit = _temizle(kayit)
        satir = {
            "ts": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "run_id": self.calisma_id,
            "project": self.proje,
            **kayit,
        }
        with self.yol.open("a", encoding="utf-8") as f:
            f.write(json.dumps(satir, ensure_ascii=False) + "\n")
        return satir

    def kayitlar(self):
        if not self.yol.exists():
            return []
        with self.yol.open(encoding="utf-8") as f:
            return [json.loads(s) for s in f if s.strip()]

    def harcanan(self, scene_id=None):
        return sum(
            k.get("actual_cost") or 0
            for k in self.kayitlar()
            if scene_id is None or k.get("scene_id") == scene_id
        )


class Kronometre:
    def __enter__(self):
        self.bas = time.monotonic()
        return self

    def __exit__(self, *a):
        self.sure = round(time.monotonic() - self.bas, 2)
