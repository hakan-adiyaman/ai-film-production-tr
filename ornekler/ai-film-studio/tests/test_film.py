"""Montaj, kontak sayfası, uçtan uca film ve JSON şeması testleri."""
import copy
import json
import shutil
import tempfile
import unittest
from pathlib import Path

from film import film_uret
from modules.media import MedyaHatasi, ffmpeg, probe
from modules.quality_control import kontak_sayfasi
from modules.run_log import UretimLogu
from modules.scene import SahneHatasi, sahne_oku
from montaj import montaj

KOK = Path(__file__).resolve().parents[1]
ORNEKLER = KOK / "projects/robot-filmi/scenes"

try:
    from jsonschema import Draft202012Validator
except ImportError:
    Draft202012Validator = None


class ProjeTesti(unittest.TestCase):
    def test_alti_sahne_otuz_saniye(self):
        sahneler = [sahne_oku(p) for p in sorted(ORNEKLER.glob("*.json"))]
        self.assertEqual([s["scene_id"] for s in sahneler], [f"scene_{i:02}" for i in range(1, 7)])
        self.assertEqual(sum(s["duration_seconds"] for s in sahneler), 30)
        self.assertTrue(all(a["provider"] == "dry_run" and a["estimated_cost"] == 0
                            for s in sahneler for a in s["generation"].values()))

    @unittest.skipUnless(Draft202012Validator, "Şema testi için jsonschema gerekli")
    def test_json_schema(self):
        schema = json.loads((KOK / "schemas/scene.schema.json").read_text())
        Draft202012Validator.check_schema(schema)
        validator = Draft202012Validator(schema)
        for p in ORNEKLER.glob("*.json"):
            validator.validate(sahne_oku(p))
        veri = sahne_oku(ORNEKLER / "scene_03.json")
        for alan, deger in (("scene_id", "../scene"), ("fps", 0), ("status", "unknown"),
                            ("resolution", {"width": 321, "height": 180}), ("generation", {}),
                            ("sound_effects", "wind")):
            d = copy.deepcopy(veri)
            d[alan] = deger
            with self.subTest(alan=alan):
                self.assertFalse(validator.is_valid(d))

    def test_ucretli_ve_onayli_sahne_baslamadan_durur(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            scenes = root / "robot-filmi/scenes"
            scenes.mkdir(parents=True)
            yol = scenes / "scene_03.json"
            veri = sahne_oku(ORNEKLER / yol.name)
            veri["generation"]["video"]["estimated_cost"] = 1
            yol.write_text(json.dumps(veri))
            with self.assertRaises(SahneHatasi):
                film_uret(scenes.parent, kok=root)
            veri["generation"]["video"]["estimated_cost"] = 0
            veri["status"] = "approved"
            yol.write_text(json.dumps(veri))
            with self.assertRaises(SahneHatasi):
                film_uret(scenes.parent, kok=root)
            self.assertFalse((root / "exports").exists())


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "FFmpeg/ffprobe gerekli")
class MontajTesti(unittest.TestCase):
    def test_farkli_formatlar_ve_ses(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            a, b, ses = p / "a.mp4", p / "b.mp4", p / "ses.wav"
            for yol, kaynak in [(a, "color=c=red:s=160x120:r=15"), (b, "color=c=blue:s=320x180:r=30")]:
                ffmpeg("-f", "lavfi", "-i", kaynak, "-t", "1", "-c:v", "libx264", "-threads", "2", yol)
            ffmpeg("-f", "lavfi", "-i", "sine=frequency=440", "-t", "0.5", ses)
            final = montaj([a, b], p / "final.mp4", ses=ses, width=320, height=180)
            bilgi = probe(final)
            v = next(s for s in bilgi["streams"] if s["codec_type"] == "video")
            audio = next(s for s in bilgi["streams"] if s["codec_type"] == "audio")
            self.assertEqual((v["width"], v["height"], v["avg_frame_rate"]), (320, 180, "24/1"))
            self.assertAlmostEqual(float(bilgi["format"]["duration"]), 2, delta=0.1)
            self.assertAlmostEqual(float(audio["duration"]), 2, delta=0.1)
            self.assertEqual(audio["sample_rate"], "48000")
            self.assertEqual(audio["channels"], 2)
            # Sıralamayı gerçek decoded piksel rengiyle kontrol et.
            import subprocess
            for t, baskin in [("0.5", 0), ("1.5", 2)]:
                rgb = subprocess.check_output(["ffmpeg", "-v", "error", "-ss", t, "-i", str(final),
                                               "-frames:v", "1", "-vf", "scale=1:1",
                                               "-f", "rawvideo", "-pix_fmt", "rgb24", "-threads", "1", "-"])
                self.assertEqual(max(range(3), key=lambda i: rgb[i]), baskin)
            with self.assertRaises(MedyaHatasi):
                montaj([a], final)
            with self.assertRaises(MedyaHatasi):
                montaj([p / "missing.mp4"], p / "missing-final.mp4")
            png = kontak_sayfasi([a, b], p / "kontak.png")
            img = probe(png)["streams"][0]
            self.assertEqual((img["width"], img["height"]), (976, 372))
            sessiz = montaj([a], p / "sessiz.mp4", width=320, height=180)
            self.assertTrue(any(s["codec_type"] == "audio" for s in probe(sessiz)["streams"]))

    def test_tam_hat_kucuk_cozunurluk(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            scenes = root / "projects/robot-filmi/scenes"
            scenes.mkdir(parents=True)
            shutil.copytree(KOK / "configs", root / "configs")
            for src in ORNEKLER.glob("*.json"):
                veri = sahne_oku(src)
                veri["resolution"] = {"width": 320, "height": 180}
                veri["duration_seconds"] = 1
                (scenes / src.name).write_text(json.dumps(veri))
            cikti = film_uret(scenes.parent, kok=root)
            manifest = json.loads((cikti / "manifest.json").read_text())
            self.assertEqual(manifest["actual_cost"], 0)
            self.assertEqual(len(manifest["scene_order"]), 6)
            self.assertEqual(manifest["qc"]["measured"]["duration"], 6)
            self.assertTrue(manifest["qc"]["passed"])
            self.assertTrue((cikti / "kontak.png").is_file())
            log = UretimLogu(root / "logs", "robot-filmi")
            self.assertEqual(log.harcanan(), 0)
            self.assertEqual(sum(k["stage"] == "video" and k["status"] == "ok" for k in log.kayitlar()), 6)


if __name__ == "__main__":
    unittest.main()
