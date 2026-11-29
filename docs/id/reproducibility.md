# Reproducibility: inference versus training ulang

## Dua jalur mandiri

### Jalur A — **Jalankan inference tanpa training**
1. Clone repo pada commit yang disimpan (`git rev-parse HEAD` dan simpan pada backup manifest).
2. Periksa checkpoint `models/forecast_model.joblib` dengan SHA-256 pada model card.
3. Buat Python 3.11 venv, instal `backend/requirements.txt`. Pin scikit-learn notebook: 1.6.1; environment Kaggle tercatat Python 3.13.16, runtime lokal 3.11 berbeda dan belum diuji bersih.
4. Jalankan API di 127.0.0.1:8000 dan `scripts/smoke_test.py` **pada terminal berbeda**; pastikan `health.status == ok` dan `forecast` mengembalikan nilai finite nonnegative.
5. Install UI dari lockfile via `npm ci`, jalankan `npm run dev` atau `npm run build` untuk cek build.

### Jalur B — **Latih ulang dari data**
1. Dapatkan dataset lengkap melalui sumber/backup sah, bukan hanya checkpoint.
2. Verifikasi ZIP hash yang dihitung dari file sendiri dan manifest versi; contoh `Get-FileHash '...zip' -Algorithm SHA256`.
3. Di Kaggle attach dataset R00 dengan hierarki dan path yang cocok. Notebook mengasumsikan `/kaggle/input/datasets/loliwibu/airquality-forecaster-dataset`; jika slug berubah, ubah root notebook dan catat diff.
4. Run all `notebooks/AirQuality_Day45.ipynb` dengan seed=42; jaga split dan nama fitur; ekspor `forecast_model.joblib`, laporan, serta CRC ZIP.
5. Bandingkan manifest dan metrik, dokumentasikan perubahan versi library dan perbedaan angka; GPU tidak wajib untuk HGB sklearn.
6. Jangan menimpa model asli sebelum backup dan evaluasi sesuai baseline.

## Keutuhan
```
- Input: 13 nodes × 35280 h, observed coverage 31.80%
- Valid supervised rows: train 88538 / val 25068 / test 11940
- Champion: HistGradientBoostingRegressor
- Feature order: station, lag24, lag48, lag72, lag168, hour_sin, hour_cos, doy_sin, doy_cos
```
Lakukan `pip freeze > reports/requirements_runtime_LOCAL.txt` **sebagai berkas audit lokal dahulu**; jangan commit otomatis tanpa menilai keterkaitannya. Semua dependency frontend tercatat `frontend/package-lock.json`. Checkpoint pickle berbahaya bila bersumber tidak tepercaya. Bersihkan cache hanya setelah backup.

## Hal yang belum direproduksi
Tidak tersedia log instalasi dari clean VM, hardware profile tersertifikasi, SHA256 dataset raw, pencocokan hasil run kedua, atau uji cross-platform. Hasil dari satu notebook **bukan** reproducibility guarantee.
