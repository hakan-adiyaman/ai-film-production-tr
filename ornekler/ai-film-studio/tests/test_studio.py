"""Ücretli servis kullanmadan sahne doğrulama, bütçe ve FFmpeg demo testleri."""
import copy
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from modules.budget import Butce, ButceHatasi
from modules.run_log import UretimLogu
from modules.scene import SahneHatasi, sahne_oku

KOK = Path(__file__).resolve().parents[1]
ORNEK = KOK / "projects/robot-filmi/scenes/scene_03.json"


class SahneTesti(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.yol = Path(self.temp.name) / "scene.json"
        self.ornek = json.loads(ORNEK.read_text(encoding="utf-8"))

    def oku(self, sahne):
        self.yol.write_text(json.dumps(sahne), encoding="utf-8")
        return sahne_oku(self.yol)

    def test_gecerli_sahne(self):
        self.assertEqual(self.oku(self.ornek)["scene_id"], "scene_03")

    def test_eksik_asamalar(self):
        for gen in ({}, {"image": self.ornek["generation"]["image"]}, []):
            d = copy.deepcopy(self.ornek)
            d["generation"] = gen
            with self.subTest(gen=gen), self.assertRaises(SahneHatasi):
                self.oku(d)

    def test_gecersiz_maliyet(self):
        for maliyet in (-1, float("nan"), float("inf"), "5", True, None):
            d = copy.deepcopy(self.ornek)
            d["generation"]["image"]["estimated_cost"] = maliyet
            with self.subTest(maliyet=maliyet), self.assertRaises(SahneHatasi):
                self.oku(d)

    def test_gecersiz_teknik_ayar(self):
        for alan, deger in (("fps", 0), ("fps", -24), ("duration_seconds", 0),
                            ("resolution", {"width": 1919, "height": 1080}),
                            ("resolution", {"width": 1920, "height": -1080}),
                            ("scene_id", "../baska")):
            d = copy.deepcopy(self.ornek)
            d[alan] = deger
            with self.subTest(alan=alan, deger=deger), self.assertRaises(SahneHatasi):
                self.oku(d)

    def test_olmayan_dosya(self):
        with self.assertRaises(SahneHatasi):
            sahne_oku(self.yol)


class ButceTesti(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        base = Path(self.temp.name)
        self.log = UretimLogu(base / "logs", "robot-filmi")
        self.ayar = base / "budget.json"
        self.ayar.write_text(json.dumps({"project_limit": 200, "scene_limit": 60}))
        self.butce = Butce(self.ayar, self.log)

    def test_ucretsiz_adim(self):
        self.butce.kontrol("scene_03", 0, False)

    def test_onaysiz_ucret(self):
        with self.assertRaises(ButceHatasi):
            self.butce.kontrol("scene_03", 1, False)

    def test_sahne_limiti(self):
        self.log.yaz(scene_id="scene_03", actual_cost=50)
        with self.assertRaises(ButceHatasi):
            self.butce.kontrol("scene_03", 11, True)
        self.butce.kontrol("scene_03", 10, True)

    def test_proje_limiti(self):
        self.log.yaz(scene_id="scene_02", actual_cost=195)
        with self.assertRaises(ButceHatasi):
            self.butce.kontrol("scene_03", 6, True)
        self.butce.kontrol("scene_03", 5, True)

    def test_gecersiz_limit_ve_maliyet(self):
        for deger in (-1, float("nan"), True):
            with self.subTest(deger=deger), self.assertRaises(ButceHatasi):
                self.butce.kontrol("scene_03", deger, True)
        self.ayar.write_text('{"project_limit": -1, "scene_limit": 60}')
        with self.assertRaises(ButceHatasi):
            Butce(self.ayar, self.log)

    def test_log_kimligi_ve_maskeleme(self):
        ikinci = UretimLogu(self.log.yol.parent, "robot-filmi")
        self.assertNotEqual(self.log.calisma_id, ikinci.calisma_id)
        kayit = self.log.yaz(params={"api_key": "dummy", "seed": 42})
        self.assertEqual(kayit["params"], {"api_key": "***", "seed": 42})


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "FFmpeg/ffprobe gerekli")
class HatTesti(unittest.TestCase):
    def test_ffmpeg_dry_run_ve_onayli_sahne(self):
        with tempfile.TemporaryDirectory() as tmp:
            proje = Path(tmp) / "studio"
            shutil.copytree(KOK, proje, ignore=shutil.ignore_patterns(
                "previews", "exports", "__pycache__", "*.jsonl", "tests"
            ))
            yol = proje / ORNEK.relative_to(KOK)
            veri = json.loads(yol.read_text())
            veri.update(duration_seconds=1, resolution={"width": 320, "height": 180})

            def calistir():
                yol.write_text(json.dumps(veri), encoding="utf-8")
                return subprocess.run([sys.executable, "run.py", str(yol)], cwd=proje,
                                      capture_output=True, text=True, timeout=60)

            for _ in range(2):
                sonuc = calistir()
                self.assertEqual(sonuc.returncode, 0, sonuc.stdout + sonuc.stderr)
                self.assertIn("QC geçti", sonuc.stdout)
            videolar = list((proje / "previews").rglob("*.mp4"))
            self.assertEqual(len(videolar), 2, "Yeniden üretimde eski çıktı silinmemeli")
            log = UretimLogu(proje / "logs", "robot-filmi")
            self.assertEqual(log.harcanan(), 0)
            veri["status"] = "approved"
            sonuc = calistir()
            self.assertEqual(sonuc.returncode, 0)
            self.assertIn("onaylı; korunuyor", sonuc.stdout)
            self.assertEqual(len(list((proje / "previews").rglob("*.mp4"))), 2)


if __name__ == "__main__":
    unittest.main()
