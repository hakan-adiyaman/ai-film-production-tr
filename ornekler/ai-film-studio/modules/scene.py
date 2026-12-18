"""Sahne JSON dosyasını okur ve üretim öncesinde alanları doğrular."""

import json
import math
import re
from pathlib import Path

ZORUNLU_ALANLAR = ["scene_id", "duration_seconds", "fps", "resolution", "status", "generation"]
GECERLI_DURUMLAR = {"draft", "pending_approval", "approved", "needs_fix"}
ASAMALAR = ("image", "video")


class SahneHatasi(ValueError):
    pass


def sayi_gecerli(deger, minimum=0):
    """Sonlu sayı (bool hariç) ve alt sınır kontrolü."""
    if type(deger) not in (int, float):
        return False
    try:
        return math.isfinite(deger) and deger >= minimum
    except OverflowError:
        return False


def kimlik_gecerli(deger):
    return isinstance(deger, str) and bool(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,127}", deger))


def sahne_oku(yol):
    yol = Path(yol)
    try:
        sahne = json.loads(yol.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as e:
        raise SahneHatasi(f"{yol}: sahne okunamadı ({e})") from e

    if not isinstance(sahne, dict):
        raise SahneHatasi(f"{yol}: sahne JSON nesnesi olmalı")
    eksik = [a for a in ZORUNLU_ALANLAR if a not in sahne]
    if eksik:
        raise SahneHatasi(f"{yol}: eksik alanlar: {', '.join(eksik)}")
    if not kimlik_gecerli(sahne["scene_id"]):
        raise SahneHatasi(f"{yol}: scene_id yalnızca harf, rakam, tire ve alt çizgi içermeli")
    if not isinstance(sahne["status"], str) or sahne["status"] not in GECERLI_DURUMLAR:
        raise SahneHatasi(f"{yol}: bilinmeyen durum")
    for alan in ("duration_seconds", "fps"):
        deger = sahne[alan]
        if not sayi_gecerli(deger) or deger <= 0:
            raise SahneHatasi(f"{yol}: {alan} pozitif ve sonlu olmalı")

    r = sahne["resolution"]
    if not isinstance(r, dict) or any(
        type(r.get(k)) is not int or r[k] <= 0 or r[k] % 2 for k in ("width", "height")
    ):
        raise SahneHatasi(f"{yol}: çözünürlük için pozitif, çift tamsayı width ve height gerekli")

    gen = sahne["generation"]
    if not isinstance(gen, dict) or set(gen) != set(ASAMALAR):
        raise SahneHatasi(f"{yol}: generation içinde image ve video adımları gerekli")
    for asama, ayar in gen.items():
        if not isinstance(ayar, dict):
            raise SahneHatasi(f"{yol}: generation.{asama} nesne olmalı")
        if not isinstance(ayar.get("provider"), str) or not ayar["provider"].strip():
            raise SahneHatasi(f"{yol}: generation.{asama} için provider gerekli")
        if not sayi_gecerli(ayar.get("estimated_cost")):
            raise SahneHatasi(f"{yol}: generation.{asama}.estimated_cost sonlu ve negatif olmayan sayı olmalı")
        if "params" in ayar and not isinstance(ayar["params"], dict):
            raise SahneHatasi(f"{yol}: generation.{asama}.params nesne olmalı")
        if "model" in ayar and not isinstance(ayar["model"], str):
            raise SahneHatasi(f"{yol}: generation.{asama}.model metin olmalı")
        if "seed" in ayar and type(ayar["seed"]) is not int:
            raise SahneHatasi(f"{yol}: generation.{asama}.seed tamsayı olmalı")
    for alan in ("character", "visual_style", "generation_method", "image_prompt", "motion_prompt", "camera"):
        if alan in sahne and not isinstance(sahne[alan], str):
            raise SahneHatasi(f"{yol}: {alan} metin olmalı")
    if "sound_effects" in sahne and (not isinstance(sahne["sound_effects"], list)
                                    or any(not isinstance(v, str) for v in sahne["sound_effects"])):
        raise SahneHatasi(f"{yol}: sound_effects metin dizisi olmalı")
    return sahne
