# Eksperimen, baseline, model selection

Artefak: `notebooks/AirQuality_Day45.ipynb`, `reports/run_manifest.json`, `reports/validation_selection.json`, `reports/heldout_test_metrics.json`. Eksekusi Kaggle mencatat Python 3.13.16, NumPy 2.1.3, Pandas 2.3.3, scikit-learn 1.6.1, seed 42. Hardware spesifik tidak tercatat sebagai bukti yang dapat dikutip.

| Kandidat | Val MAE | Val RMSE | Keputusan |
|---|---:|---:|---|
| persistence24 | 19.6281 | 27.7334 | Baseline wajib |
| Ridge | 17.1773 | 23.2317 | Kalah dari HGB menurut RMSE |
| HistGradientBoosting | 16.9478 | **23.0462** | Champion |

Kriteria minimum validation RMSE (tiebreaker MAE). Setelah pemilihan dibekukan, champion diuji sekali pada kronologis test dan dibandingkan persistence: MAE 15.2581 vs 16.3358; RMSE 20.4284 vs 22.8105. **Tidak ada klaim hasil Ridge di held-out test**, sebab file hasil tidak mencatatnya.

Run menghasilkan checkpoint `forecast_model.joblib`, JSON audit/desain/seleksi/test/manifest, CSV prediksi dan per-node, PNG time-series/mask/scatter, dan ZIP keluaran dengan CRC PASS. Riwayat setiap iterasi boosting, eksperimen multi-seed, confidence interval dan evaluasi eksternal **tidak disediakan**.

Naskah penelitian sumber memuat skenario hilangnya data R01–R08; notebook ini memakai **R00 natural saja**. Jangan mengklaim telah melatih pada semua skenario. Output Kaggle Save Version sebagai versi permanen perlu diverifikasi terpisah dari keberhasilan sel notebook.
