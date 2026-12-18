"""Harcama sınırını kod seviyesinde uygular.

CLAUDE.md'deki "bütçeyi aşma" kuralı bir istektir; bu modül ise
sınır aşılacaksa ücretli üretimi gerçekten başlatmaz.
"""

import json
from pathlib import Path

from .scene import sayi_gecerli


class ButceHatasi(RuntimeError):
    pass


class Butce:
    def __init__(self, ayar_yolu, log):
        try:
            ayar = json.loads(Path(ayar_yolu).read_text(encoding="utf-8"))
            if not isinstance(ayar, dict):
                raise ValueError("bütçe ayarı nesne olmalı")
            for alan in ("project_limit", "scene_limit"):
                if not sayi_gecerli(ayar.get(alan)):
                    raise ValueError(f"{alan} sonlu ve negatif olmayan sayı olmalı")
        except (OSError, ValueError) as e:
            raise ButceHatasi(f"Bütçe yapılandırması geçersiz: {e}") from e
        self.proje_limiti = ayar["project_limit"]
        self.sahne_limiti = ayar["scene_limit"]
        self.birim = ayar.get("unit", "kredi")
        self.log = log

    def kontrol(self, scene_id, tahmini_maliyet, onay_var):
        """Ücretli bir adımdan önce çağrılır; uygun değilse ButceHatasi fırlatır."""
        if not sayi_gecerli(tahmini_maliyet):
            raise ButceHatasi("Tahmini maliyet sonlu ve negatif olmayan sayı olmalı")
        if tahmini_maliyet == 0:
            return
        if not onay_var:
            raise ButceHatasi(
                f"{scene_id}: tahmini {tahmini_maliyet} {self.birim} ücretli üretim için "
                f"onay yok (--onay ile çalıştırın)"
            )
        proje = self.log.harcanan()
        sahne = self.log.harcanan(scene_id)
        if proje + tahmini_maliyet > self.proje_limiti:
            raise ButceHatasi(
                f"Proje limiti aşılır: {proje} + {tahmini_maliyet} > {self.proje_limiti} {self.birim}"
            )
        if sahne + tahmini_maliyet > self.sahne_limiti:
            raise ButceHatasi(
                f"{scene_id}: sahne limiti aşılır: {sahne} + {tahmini_maliyet} > {self.sahne_limiti} {self.birim}"
            )
