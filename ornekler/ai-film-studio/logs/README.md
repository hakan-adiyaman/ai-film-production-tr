# Üretim logları

Her proje için `logs/<proje>.jsonl` dosyası oluşur. Her satır bir denemedir.

| Alan | Anlamı |
| --- | --- |
| `ts`, `run_id` | Zaman ve çalıştırma kimliği |
| `scene_id`, `stage` | Sahne ve aşama (`image`, `video`, `qc`) |
| `provider`, `model`, `model_version` | Hangi servis ve model sürümüyle üretildi |
| `seed`, `params` | Tekrar üretim için ayarlar |
| `estimated_cost`, `actual_cost` | Tahmini ve gerçek maliyet |
| `duration_s` | Üretim süresi |
| `status` | `ok`, `error`, `qc_failed`, `skipped_budget`, `skipped_approved` |
| `error`, `output`, `qc` | Hata mesajı, çıktı dosyası, kalite kontrol sonucu |

Adında `key`, `token`, `secret`, `password` veya `auth` geçen parametreler loga `***` olarak yazılır. Serbest metinler ve sağlayıcı hata mesajları ayrıca güvenli hale getirilmelidir; gizli değerleri loga göndermeyin.

Özet için: `python rapor.py <proje>`

Log dosyaları kişisel üretim verisi olduğu için depoya eklenmez (`.gitignore`).
