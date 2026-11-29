# Model card — ATMOS-D45-HGB-24H

| Properti | Bukti |
|---|---|
| Tugas | Regresi PM2.5 satu titik 24 jam ke depan |
| Arsitektur | scikit-learn `HistGradientBoostingRegressor` |
| Versi proyek | Day 45 / eksperimen notebook `REVISED V2`; model artefak tanpa tag release formal |
| Masukan | DataFrame **1×9** atau batch n×9, kolom berurutan: station,lag24,lag48,lag72,lag168,hour_sin,hour_cos,doy_sin,doy_cos |
| Nilai output | Konsentrasi µg/m³ nonnegatif (API memotong prediksi di nol); bukan klasifikasi/AQI |
| Hyperparameter | max_iter=180; max_leaf_nodes=20; learning_rate=0.055; l2_regularization=5; random_state=42 |
| Framework notebook | scikit-learn 1.6.1; Python 3.13.16; numpy 2.1.3; pandas 2.3.3 |
| Runtime lokal yang dicoba | Python 3.11 dan requirements scikit-learn 1.6.1; clean restore belum terbukti |
| Dataset | Greater Jakarta R00; mixed 11 OpenAQ + 2 CAMS; split kronologis |
| Checkpoint | [`models/forecast_model.joblib`](../../models/forecast_model.joblib) |
| Ukuran | **445.496 bytes**, berdasarkan ZIP Kaggle yang diperiksa |
| SHA-256 (berkas .joblib dari ZIP Kaggle) | `bb3b2ff78f92bc32fcb57ea31ffcf8885d92632197bc351a20b951239f1ceb7b` |
| Hosting | Ada pada repo GitHub; file langsung: `https://github.com/MENSTRUE/AirQuality-Forecaster/raw/main/models/forecast_model.joblib` — cocokkan hash setelah download |
| Training seed | 42 |
| Lisensi | Kode MIT; hak atas data asli/derivatif model memerlukan review sebelum distribusi komersial |

## Penggunaan dimaksud
Demos, studi forecasting, dan eksperimen ilmiah pada data sejenis. **Tidak ditujukan** untuk keputusan kesehatan/keselamatan, peringatan kualitas udara resmi, pelayanan publik real time, klaim performa seluruh stasiun, atau pemetaan AQI.

## Kontrak inferensi
Origin wajib UTC pada awal jam dan tidak boleh di masa depan menurut API. Target origin+24h. Empat nilai historis dibaca tepat pada origin, origin−24, origin−48, origin−144 jam; itu ekuivalen dengan lag 24,48,72,168 terhadap target. Batas validasi API masing-masing 0..2000 µg/m³; nilai dapat tetap out-of-distribution meski lolos. Kalender target dikodekan dalam WIB. Backend membentuk pandas DataFrame dengan sembilan kolom dan memanggil `predict`; bila output negatif maka 0.

## Evaluasi
Validation champion MAE **16.9478**, RMSE **23.0462**; held-out MAE **15.2581**, RMSE **20.4284**, n=11.940. Baseline test MAE 16.3358, RMSE 22.8105. Hanya satu node OpenAQ (id=6) ada di test, n=1.356, MAE 15.7232, RMSE 19.6523; n=10.584 berasal dari dua CAMS model nodes (88.64%). Tidak ada test eksternal atau ketidakpastian terkalibrasi.

## Kegagalan potensial
Nilai input rekayasa/asal, salah unit, timestamps keliru, sensor berbeda, perubahan distribusi musiman, sparsity, outlier, perbedaan versi sklearn, atau penggunaan stasiun tanpa contoh test. Input API tidak memverifikasi fakta pengukuran. Station string bukan nama stasiun valid sampai `nodes.csv` ditambahkan secara legal.

## Pemulihan tanpa training
```powershell
git clone https://github.com/MENSTRUE/AirQuality-Forecaster.git
cd AirQuality-Forecaster
(Get-FileHash .\models\forecast_model.joblib -Algorithm SHA256).Hash
py -3.11 -m venv .venv
& .\.venv\Scripts\python.exe -m pip install -r .\backend\requirements.txt
& .\.venv\Scripts\python.exe -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```
Bandingkan hash dengan nilai tabel di atas. Baca hanya checkpoint tepercaya karena `joblib` memakai deserialisasi pickle. `scripts/smoke_test.py` dijalankan pada terminal lain setelah server aktif. Status restore dari clone bersih: **belum diuji secara independen**.
