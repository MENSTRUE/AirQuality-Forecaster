# Quality gate dokumentasi dan pemulihan (29 November 2026)

| Pemeriksaan | Status | Bukti / blocker |
|---|---|---|
| Struktur repo dan source utama | PASS | GitHub tree main + backend/frontend/scripts/notebook/reports |
| Nama/arsitektur model + fitur | PASS | `backend/main.py`, notebook, model card |
| SHA-256 model | PASS (artefak ZIP) | Dibaca dari ZIP yang diberikan pengguna; cek ulang clone nanti |
| Metrik validation/test sesuai JSON | PASS | `reports/validation_selection.json`, `reports/heldout_test_metrics.json` |
| Screenshot dan grafik repo ada | PASS | Daftar tree `assets/`, relative link diaudit terhadap snapshot |
| Dataset mixed-source dijelaskan | PASS | `dataset_audit.json`, notebook, dataset card |
| Dataset license upstream dan canonical URL | UNKNOWN | README sumber menyebut CC BY 4.0; upstream canonical belum dikonfirmasi |
| Raw dataset SHA-256 + backup kedua | UNKNOWN | Tidak tercatat |
| Keamanan server publik | FAIL (jika produksi) | Auth/rate limit/TLS/konfigurasi cloud belum ada; lokal saja |
| Clean-room inference restore | UNKNOWN | Perlu fresh clone dan smoke test di environment baru |
| Clean-room training repeat | UNKNOWN | Perlu dataset izin, notebook run ulang, output comparison |
| Independent site-based external evaluation | UNKNOWN | Belum ada |
| Semua command Windows telah dijalankan ulang | UNKNOWN | Dokumen diperiksa sintaks; uji mesin pengguna dibutuhkan |
| Dependency audit & CI | UNKNOWN | Belum ada pip/npm audit/CI bukti |
| Git staged diff direview sebelum commit | PENDING | Installer tidak auto-commit |

**Release gate:** dokumentasi siap di-review sebagai paket; **tidak** ada klaim sistem production-ready, recovery-tested atau independently validated. Uji restore sebelum menyatakan reproducible/recoverable.
