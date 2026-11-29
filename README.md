# Atmos — AirQuality Forecaster | Day 45 / 100

**Prakiraan titik konsentrasi PM2.5 untuk 24 jam ke depan di Greater Jakarta — prototipe penelitian.**

[Dokumentasi Indonesia](docs/id/README.md) · [English documentation](docs/en/README.md) · [Dataset card](docs/id/dataset_card.md) · [Model card](docs/id/model_card.md) · [Recovery](docs/id/recovery_runbook.md)

> **Batas klaim:** Ini bukan data kualitas udara langsung, bukan layanan AQI resmi dan bukan sistem rekomendasi kesehatan. Pengguna memasukkan riwayat PM2.5 secara manual. Metrik gabungan didominasi oleh CAMS/model, bukan sensor independen.

![Tangkapan layar Atmos](assets/Screenshot%202026-11-29%20182450.png)
*Tampilan lokal Atmos; bukti visual UI, bukan bukti akurasi model atau deployment publik.*

## Ringkasan eksekutif
Atmos memprediksi **satu nilai PM2.5 pada t+24 jam** dengan riwayat pada waktu asal (`t`) dan sebelumnya, memakai `HistGradientBoostingRegressor`. Sistem terdiri atas notebook eksperimen Kaggle, model `.joblib` yang disimpan pada GitHub, backend FastAPI, dan frontend React/Vite. Target pengguna adalah pembelajar data science, peneliti kualitas udara, dan pengelola fasilitas untuk studi, **bukan pengambilan keputusan keselamatan**.

**Pertanyaan riset:** apakah pendekatan supervised learning mengurangi error dibanding baseline *seasonal persistence* 24 jam pada data dan split yang tersedia?

## Status saat audit — 29 November 2026
| Komponen / klaim | Status | Bukti |
|---|---|---|
| Notebook Kaggle dengan output eksekusi | Tersedia | [`notebooks/AirQuality_Day45.ipynb`](notebooks/AirQuality_Day45.ipynb) |
| Checkpoint model | Tersedia | [`models/forecast_model.joblib`](models/forecast_model.joblib) |
| Backend API, frontend React, smoke-test script | Diimplementasikan | [`backend/main.py`](backend/main.py), [`frontend/src/main.jsx`](frontend/src/main.jsx), [`scripts/smoke_test.py`](scripts/smoke_test.py) |
| Berjalan lokal | Terlihat dari screenshot dan log pengguna | [`assets/`](assets/README.md); bukan pengujian mesin bersih |
| Deploy publik, API sensor live, alert produksi | Belum terverifikasi / belum diimplementasikan | Kode API memakai input manual |
| Backup kedua dan disaster-recovery test | Belum terverifikasi | [Recovery](docs/id/recovery_runbook.md) |

## Sebelum → Sekarang → Berikutnya
**Sebelum:** inventaris dataset Jakarta disiapkan, model dilatih di Kaggle pada R00 natural dengan baseline. **Sekarang:** artefak dan MVP lokal tersedia; hasil dievaluasi dengan caveat besar pada dominasi CAMS. **Berikutnya:** cek restore bersih dan hashes, evaluasi observasional eksternal, rekonsiliasi versi dependency, autentikasi bila akan dipublikasikan, dan data live hanya dengan lisensi/QA yang tepat.

## Arsitektur aktual
```mermaid
flowchart LR
  A[PM2.5 R00: OpenAQ + CAMS] --> B[Kaggle notebook: audit, lag features, split]
  B --> C[HistGradientBoosting .joblib]
  C --> D[FastAPI :8000]
  E[Pengguna: node, origin UTC, 4 nilai PM2.5] --> F[React/Vite :5173]
  F --> D
  D --> G[Satu prediksi PM2.5 t+24 & baseline]
  G --> F
  H[JSON metrik held-out] --> D
```
Tidak ada database atau layanan data sensor live dalam kode saat audit.

## Data dan metodologi
- Dataset: **Greater Jakarta hourly PM2.5 / R00 natural**, 13 node × 35.280 jam (2022-08-04 sampai 2026-08-12 UTC), terdiri atas **11 OpenAQ observasional dan 2 CAMS/grid**. `X_obs` dengan `obs_mask` merupakan target, bukan `X_true`; unit µg/m³. Observasi tersedia ~31,8% dari matriks sumber.
- Split target **kronologis**: train `[0,24696)`, val `[24696,29988)`, test `[29988,35280)`. Sampel dengan target atau salah satu dari empat lag kosong dibuang: **88.538 / 25.068 / 11.940** contoh.
- Fitur model terurut: `station`, `lag24`, `lag48`, `lag72`, `lag168`, `hour_sin`, `hour_cos`, `doy_sin`, `doy_cos`. Waktu kalender dihitung untuk target di zona `Asia/Jakarta`.
- Baseline: PM2.5 pada 24 jam sebelumnya. Model pembanding Ridge dan HistGradientBoosting; pemilihan menggunakan RMSE validasi saja, tanpa melihat test. Tidak ada future weather, classifier, kelas, atau confusion matrix untuk regresi ini.

## Hasil eksperimen (µg/m³, makin rendah makin baik)
| Model | Validation MAE | Validation RMSE | Held-out MAE | Held-out RMSE |
|---|---:|---:|---:|---:|
| Persistence-24h | 19,6281 | 27,7334 | 16,3358 | 22,8105 |
| Ridge | 17,1773 | 23,2317 | Tidak dievaluasi sebagai champion | Tidak dievaluasi sebagai champion |
| **HistGradientBoosting** | **16,9478** | **23,0462** | **15,2581** | **20,4284** |

RMSE gabungan turun **10,44%** terhadap baseline pada contoh test yang memenuhi kelengkapan lag. **10.584 dari 11.940 contoh test (88,64%) berasal dari node 0–1 CAMS**, sedangkan OpenAQ node 6 menyumbang 1.356 contoh (MAE 15,7232; RMSE 19,6523). Tidak tersedia uji eksternal independen.

![Perbandingan prediksi dan target](assets/heldout_actual_vs_forecast.png)
*Scatter held-out dari notebook asli; interpretasi harus memperhatikan dominasi CAMS.*

![Deret waktu contoh hasil](assets/forecast_timeseries_example.png)
*Contoh time-series pada node test yang dipilih notebook.*

![Cakupan observasi](assets/observation_mask.png)
*Mask nilai tersedia/tidak tersedia; tidak semua node memiliki observasi sepanjang periode.*

## Instalasi cepat — Windows PowerShell
Persyaratan: Windows dengan Python 3.11 (lokal yang digunakan), Node.js/npm, Git. Artefak notebook merekam Python 3.13.16; kesetaraan hasil antar-runtime **belum diuji bersih**.

```powershell
git clone https://github.com/MENSTRUE/AirQuality-Forecaster.git
cd AirQuality-Forecaster
py -3.11 -m venv .venv
& .\.venv\Scripts\python.exe -m pip install -r .\backend\requirements.txt
cd frontend
npm ci
npm run build
cd ..
```

Jalankan pada terminal A:
```powershell
& .\.venv\Scripts\python.exe -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```
Terminal B:
```powershell
cd frontend
npm run dev
```
Buka `http://127.0.0.1:5173`; API docs: `http://127.0.0.1:8000/docs`. Terminal C setelah API hidup:
```powershell
& .\.venv\Scripts\python.exe .\scripts\smoke_test.py
```

Checkpoint kecil sudah berada di GitHub sehingga **tidak perlu training ulang** jika clone berhasil dan file tepercaya tersedia. Cek SHA-256:
```powershell
(Get-FileHash .\models\forecast_model.joblib -Algorithm SHA256).Hash
```
Nilai yang diperiksa dari artefak ZIP Kaggle yang diunggah: `bb3b2ff78f92bc32fcb57ea31ffcf8885d92632197bc351a20b951239f1ceb7b`. Hanya load `joblib` dari repo/artefak tepercaya: format pickle dapat mengeksekusi kode.

## API ringkas
`GET /api/v1/health`, `GET /api/v1/stations`, `GET /api/v1/metrics`, dan `POST /api/v1/forecast`. Request memerlukan `station` 0–12, `origin_utc` sadar zona-waktu pada jam tepat, serta empat nilai historis nonnegatif (`pm25_at_origin`, `pm25_24h_before_origin`, `pm25_48h_before_origin`, `pm25_144h_before_origin`). Backend membentuk fitur yang sama dengan notebook dan mengembalikan satu titik prediksi serta persistence. [Detail API](backend/README.md).

## Keamanan, privasi, pemulihan, batasan
Tidak ada auth, rate limit, TLS atau deployment publik yang terbukti. CORS dibatasi origin frontend lokal; nilai input manual divalidasi, tetapi **tidak diverifikasi terhadap stasiun aktual**. Tidak ada pengukuran sensor live. Dataset mentah tidak masuk repository. Restore tanpa training: clone → hash model → instal dependency → start API/UI → smoke test. Restore training: pulihkan dataset R00 dari penyimpanan sah → audit → notebook. Baca [runbook](docs/id/recovery_runbook.md), [model card](docs/id/model_card.md), [dataset card](docs/id/dataset_card.md) dan [quality gate](docs/id/quality_gate.md).

## Struktur proyek
`notebooks/` eksperimen; `models/` checkpoint; `reports/` JSON/CSV; `assets/` grafik/screenshot; `backend/`, `frontend/` aplikasi; `docs/` dokumentasi; `scripts/` launcher/test. Tidak ada `datasets/` di root. [Indeks dokumentasi](docs/README.md).

## FAQ dan non-goals
- **Apakah hasil angka pada form otomatis data Jakarta terbaru?** Tidak; itu input pengguna.
- **Apakah grafik kecil di hasil prediksi merupakan forecast per jam?** Tidak; sparkline ilustratif, prediksi hanya satu target t+24h.
- **Mengapa hasil berbeda dari baseline?** Model belajar pola dari dataset; selisih satu prediksi bukan probabilitas kepastian.
- **Apakah skor membuktikan kualitas untuk semua lokasi Jakarta?** Tidak, karena evaluasi didominasi CAMS dan site-independent validation belum ada.
- **Apakah bisa inferensi tanpa Kaggle?** Ya, menggunakan checkpoint lokal tepercaya dan environment kompatibel; cek hash terlebih dahulu.

## Lisensi dan referensi
Kode proyek: [MIT](LICENSE), tidak otomatis melisensikan dataset pihak ketiga. Paket sumber menyatakan **CC BY 4.0 dengan kewajiban atribusi upstream**; konfirmasi hak redistribusi dan halaman upstream sebelum menerbitkan ulang. Rujukan metadata penelitian mencantumkan <https://zenodo.org/records/22184702> **sebagai kandidat sumber yang masih perlu dikonfirmasi**. Input Kaggle saat eksperimen: `/kaggle/input/datasets/loliwibu/airquality-forecaster-dataset`. Dokumentasi mengikuti [standar MENSTRUE](https://github.com/MENSTRUE/documentation/blob/main/prompts/MASTER_PROMPT_DOKUMENTASI.md); [audit klaim](docs/id/audit.md).
