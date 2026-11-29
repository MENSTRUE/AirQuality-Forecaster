# Audit repositori dan matriks klaim

Audit snapshot: 29 November 2026, branch `main`; snapshot tree diambil melalui konektor GitHub. SHA commit final (40 digit) tidak ditetapkan dalam dokumen ini karena belum disimpan pada manifest; gunakan `git rev-parse HEAD` sebelum rilis atau backup.

| Klaim | Bukti | Status | Risiko |
|---|---|---|---|
| API memiliki `/health`, `/stations`, `/metrics`, `/forecast` | `backend/main.py` | Implemented | Belum diuji dalam lingkungan CI bersih |
| Frontend 3 tab dan input manual | `frontend/src/main.jsx` | Implemented | Tidak terhubung sensor live |
| Model HistGradientBoosting | `reports/validation_selection.json`, `models/forecast_model.joblib` | Artefak tersedia | Ketergantungan versi sklearn |
| Test RMSE 20,4284 | `reports/heldout_test_metrics.json` | Terverifikasi pada run internal | 88,64% CAMS |
| Notebook berisi eksekusi | `notebooks/AirQuality_Day45.ipynb` | Ada, output cell tersimpan | Clean-room rerun belum diuji |
| Data 13 sensor lapangan | `reports/dataset_audit.json`, notebook | **SALAH** | 11 OpenAQ, 2 CAMS |
| Deployment publik | Kode startup bind 127.0.0.1 | Belum terbukti | Jangan tulis public service |
| Backup kedua dan SHA raw dataset | Tidak ada manifest backup | UNKNOWN | Risiko kehilangan data |
| Test otomatis lengkap | `scripts/smoke_test.py` | Skrip tersedia | Bukti PASS dari clean clone belum ada |

## Ketidaksesuaian ditemukan
- README lama menulis `backend/` dan `frontend/` sebagai reserved, padahal source sudah ada.
- `docs/DATASET_REGISTRY.md` masih menyatakan `BLOCKED` sebelum training; ini historis, bukan status terkini training R00. Jangan hapus file sumber; penjelasan terbaru ada di dataset card.
- Python notebook tercatat 3.13.16; resep lokal sebelumnya menggunakan Python 3.11. Bukti kesetaraan lingkungan bersih belum ada.
- Node OpenAQ diberi nama generik dalam API; metadata nama situs lengkap memerlukan sumber `nodes.csv`.
- Nilai pada tampilan `38.19` merupakan input pengguna dan hasil inferensi contoh, bukan pengukuran dunia nyata yang independen.
- Grafik sparkline frontend adalah ilustrasi; jangan ditafsirkan sebagai 24 prediksi per jam.
- Repo memiliki `frontend/package-lock.json`; gunakan `npm ci` bila ingin instal reproducible.
- Git model tersedia, tetapi tidak ada informasi hak atas derivatif bobot yang telah diaudit secara legal.

## Audit yang belum dilakukan
Pemeriksaan pip/npm vulnerability, clean restore di komputer baru, SHA-256 dataset asli, asal canonical Zenodo, CI/headless E2E, pengujian seluruh stasiun, monitoring runtime, dan uji ekspor model dalam versi sklearn lainnya. Semua harus ditandai UNKNOWN, bukan PASS.

## Berkas yang diaudit
`README.md`, `README_FULLSTACK.md`, `AGENTS.md`, `LICENSE`, `.env.example`, `docs/DATA_PROVENANCE.md`, `docs/DATASET_REGISTRY.md`, notebook, `backend/main.py`, `backend/requirements.txt`, `frontend/package.json`, `frontend/src/main.jsx`, `frontend/src/style.css`, `scripts/start_*.ps1`, `scripts/smoke_test.py`, seluruh JSON/CSV laporan, daftar aset dan path checkpoint. Isi file biner model tidak dapat dibaca melalui GitHub, tetapi hash bytes `.joblib` diperiksa dari ZIP hasil yang disuplai pengguna; load lokal model telah diperlihatkan dalam proses pembuatan aplikasi, belum clean-room independent test.
