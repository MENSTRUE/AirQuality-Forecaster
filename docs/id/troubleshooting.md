# Troubleshooting Windows / Kaggle

| Gejala | Kemungkinan | Pemeriksaan / tindakan |
|---|---|---|
| `WinError 10061` smoke test | API belum berjalan | Start uvicorn dahulu di terminal A, baru test di terminal B |
| Pip `Operation cancelled by user` | Instalasi dihentikan sebelum selesai | Jalankan ulang `& .\.venv\Scripts\python.exe -m pip install -r .\backend\requirements.txt`; `pip check` |
| HTTP 503 `model unavailable` | Checkpoint tak ada / tak dapat di-load | `Test-Path models\forecast_model.joblib`; SHA-256; versi scikit-learn |
| `No module named sklearn/fastapi` | Salah interpreter/venv | `& .\.venv\Scripts\python.exe -m pip list` |
| Frontend offline | Backend tak running, port salah | `Invoke-RestMethod http://127.0.0.1:8000/api/v1/health` |
| HTTP 422 | Origin bukan UTC-per-jam atau nilai out-of-range | Kirim ISO UTC `Z`, menit/detik 00, empat nilai 0..2000 |
| `npm ci` error | Node tidak kompatibel/lockfile bermasalah | Catat `node -v`, `npm -v`, cek `frontend/package-lock.json`; jangan hapus lockfile tanpa alasan |
| Perubahan angka prediction | Perubahan model/data/tanggal/versi sklearn | Cocokkan hash model, urutan sembilan fitur, timezone WIB dan lags |
| `notebooks` tak bisa memuat R00 | Kaggle input root/struktur berubah | Periksa path R00 serta `meta.json`, `nodes.csv`, `data.npz`, lalu update notebook sesuai bukti |
| Script PowerShell unsigned | ExecutionPolicy | Jalankan kode yang ditinjau dengan proses PowerShell khusus `-ExecutionPolicy Bypass -File`, bukan ubah kebijakan komputer permanen |
| Git `No such remote origin` | Repo baru belum connect | Cek `git remote`, gunakan `git remote add origin URL` hanya jika belum ada |

Verifikasi hasil pemulihan dengan `GET /api/v1/health`, smoke test, dan `npm run build`; jangan menilai sehat hanya dari halaman UI terbuka.
