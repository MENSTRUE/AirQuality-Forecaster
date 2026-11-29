# Disaster Recovery Runbook — Atmos Day 45

## Inventory minimum
| Komponen | Sumber pertama | Backup kedua / status |
|---|---|---|
| Code + docs | `https://github.com/MENSTRUE/AirQuality-Forecaster` | Lokasi mirror/private backup **BELUM DIVERIFIKASI** |
| Model 445.496 bytes | `models/forecast_model.joblib` pada repository | ZIP Kaggle yang pernah diunduh `AirQuality_Day45_Artifacts.zip` (lokasi lokal dicatat di bawah); backup off-device belum diketahui |
| SHA-256 model | `bb3b2ff78f92bc32fcb57ea31ffcf8885d92632197bc351a20b951239f1ceb7b` | Wajib cocok |
| Dataset R00 | Folder `Environment_Datasets`, Kaggle input pada notebook | Backup kedua **BELUM DIVERIFIKASI** |
| Run outputs | `reports/*.json`, `reports/*.csv`, `assets/*.png` | ZIP artifact dan git |
| Python / Node versions | Notebook: 3.13.16; lokal 3.11; frontend lockfile | Versi runtime bersih BELUM DIVERIFIKASI |

## Lokasi historis pada mesin pembuat
- Project: `D:\porto\100 day\day 45`.
- Dataset: `D:\porto\100 day\Environment_Datasets\Day45_AirQuality_Forecaster` dan `_Day41_45_downloads`.
- ZIP model/hasil eksperimen: `D:\porto\100 day\Environment_Datasets\Day45_AirQuality_Forecaster\experiment_artifacts\AirQuality_Day45_Artifacts.zip` (path berdasarkan log, periksa keberadaan saat recovery).
- Kaggle run output: `AirQuality_Day45_Artifacts.zip`; penyimpanan versi Kaggle harus diperiksa jika repo model hilang.

## A. Laptop baru / inference tanpa training
```powershell
git clone https://github.com/MENSTRUE/AirQuality-Forecaster.git
cd AirQuality-Forecaster
$expected = 'bb3b2ff78f92bc32fcb57ea31ffcf8885d92632197bc351a20b951239f1ceb7b'.ToUpperInvariant()
$actual = (Get-FileHash .\models\forecast_model.joblib -Algorithm SHA256).Hash
if ($actual -ne $expected) { throw 'Model hash mismatch; STOP' }
py -3.11 -m venv .venv
& .\.venv\Scripts\python.exe -m pip install -r .\backend\requirements.txt
cd frontend
npm ci
npm run build
cd ..
```
Mulai backend pada terminal lain, lalu `& .\.venv\Scripts\python.exe .\scripts\smoke_test.py`. Jangan load checkpoint jika hash berbeda. Catat tanggal, OS, Python, sklearn dan output test sebagai bukti DR.

## B. Model hilang
Prioritas: 1) file GitHub pada commit tepercaya; 2) ZIP artifact lokal yang hash/checksum-nya dibuktikan; 3) Kaggle Outputs versi tersimpan; 4) training ulang **terakhir**. Untuk mengekstrak backup ZIP secara aman, periksa daftar entry dan isi; `Expand-Archive` ke folder TEMP, lalu hanya salin `forecast_model.joblib` dan cek hash sebelum memuat. Jangan menarik `.joblib` dari sumber tidak dikenal.

## C. Dataset hilang / training ulang
Cek folder dataset lokal → backup kedua yang terverifikasi → input Kaggle yang diotorisasi → publisher upstream resmi setelah konfirmasi URL/izin. Hitung SHA256 ZIP dan source `data.npz`; attach input pada notebook. Pertahankan R00 dan split; jalankan semua cell, bandingkan run_manifest dengan metrik historis. Simpan `timestamp`, path, hash, lisensi, dan output/commit baru.

## D. Skenario dependency rusak
Buat venv terpisah, jangan timpa environment lama. Pin `scikit-learn==1.6.1` melalui `backend/requirements.txt`; catat perubahan Python/NumPy/SciPy/Joblib bila regresi inference terjadi. Gunakan checkpoint yang di-hash; jangan fallback retraining otomatis.

## E. Pemeriksaan backup
Aturan 3-2-1 ideal: 3 salinan, 2 jenis media, 1 di luar perangkat; **belum ada bukti strategi ini diterapkan**. Uji restore ke folder kosong dan simpan log, jangan menganggap sinkronisasi = backup versi. Secrets tidak pernah masuk repo; `.env` jika kelak dibutuhkan harus dibuat ulang melalui kanal aman.
