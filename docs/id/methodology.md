# Metodologi dan desain prediksi

Masalah: regresi PM2.5 **satu titik pada target t**, dengan forecast origin `t-24h`. Notebook menentukan `LAGS = (24,48,72,168)` terhadap indeks target, maka seluruh riwayat berasal dari **origin atau sebelumnya**. `origin_utc` di API ditambahkan `24h` untuk memperoleh target UTC.

Pipeline R00: audit tipe dan split → `mask = obs_mask & isfinite(X_obs)` → missing=NaN → untuk tiap station dan t≥168, hanya terima jika label `X_obs[t]` dan `X_obs[t-lag]` tersedia untuk seluruh lag → fitur kategori station, 4 numerik, 4 sin-cos kalender WIB → split berdasarkan t target → model fit train → pilih menurut validation RMSE → test sekali.

`FEATURES` tepat urutan `station,lag24,lag48,lag72,lag168,hour_sin,hour_cos,doy_sin,doy_cos` seperti `backend/main.py`. Waktu t diubah ke Asia/Jakarta untuk hour/day-of-year: `sin/cos(2π hour/24)` dan `sin/cos(2π dayofyear/365.25)`. `station` adalah indeks integer sesuai urutan `nodes.csv`, jangan diurutkan alfabetis.

Model Ridge menggunakan `ColumnTransformer(OneHotEncoder(handle_unknown='ignore') untuk station + StandardScaler untuk fitur lain)` dalam pipeline. Model HistGradientBoosting **dilatih pada fitur tabular langsung** tanpa scaler dan tanpa one-hot — jangan mengklaim preprocessing yang sama untuk kedua model. Baseline `y_hat(t) = X_obs[t-24]`.

Parameter dari notebook: random seed 42, Ridge alpha 20; HistGradientBoosting `max_iter=180`, `max_leaf_nodes=20`, `learning_rate=0.055`, `l2_regularization=5`, `random_state=42`. Test prediksi dijepit `max(pred,0)` agar tidak negatif. Model tidak dikalibrasi untuk interval ketidakpastian, dan tidak menghasilkan AQI.

**Tidak berlaku:** confusion matrix/per-class metrics/top-k, karena regresi satu target kontinu. Error analysis per-node tersedia pada `reports/heldout_per_node_metrics.csv`; diagnosis error pada polusi ekstrem dan external test belum tersedia.
