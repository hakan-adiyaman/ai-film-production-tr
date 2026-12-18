"""FFmpeg yardımcıları; kabuk çalıştırmaz ve hataları görünür kılar."""
import json
import subprocess


class MedyaHatasi(RuntimeError):
    pass


def calistir(*komut):
    try:
        sonuc = subprocess.run([str(k) for k in komut], capture_output=True, text=True)
    except OSError as e:
        raise MedyaHatasi(f"{komut[0]} çalıştırılamadı: {e}") from e
    if sonuc.returncode:
        raise MedyaHatasi(sonuc.stderr.strip() or f"{komut[0]} başarısız")
    return sonuc.stdout


def ffmpeg(*args):
    return calistir("ffmpeg", "-nostdin", "-n", "-v", "error",
                    "-filter_threads", "2", "-filter_complex_threads", "2", *args)


def probe(yol):
    return json.loads(calistir("ffprobe", "-v", "error", "-show_streams",
                              "-show_format", "-of", "json", yol))
