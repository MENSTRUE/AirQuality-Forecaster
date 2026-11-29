# Evaluasi dan interpretasi

**Sumber otoritatif:** `reports/validation_selection.json`, `reports/heldout_test_metrics.json`, `reports/heldout_per_node_metrics.csv`. Nilai berikut bukan perkiraan.

| Split | Metrik | HGB | Persistence-24h |
|---|---|---:|---:|
| Validation (n=25.068) | MAE | 16.9478 | 19.6281 |
| Validation | RMSE | 23.0462 | 27.7334 |
| Held-out chronological test (n=11.940) | MAE | 15.2581 | 16.3358 |
| Held-out | RMSE | 20.4284 | 22.8105 |

Per-source test:

| Node | Sumber | n | HGB MAE | HGB RMSE | Persistence RMSE |
|---|---|---:|---:|---:|---:|
| 0 | CAMS modeled | 5.292 | 17.2602 | 23.1342 | 25.4978 |
| 1 | CAMS modeled | 5.292 | 13.1368 | 17.5332 | 19.4838 |
| 6 | OpenAQ observed | 1.356 | 15.7232 | 19.6523 | 23.7233 |

**Koreksi penting:** 10.584/11.940 = **88,64%** modeled (bukan 84%). Perbandingan campuran tidak dapat dipindahkan sebagai performa sensor seluruh Jakarta. Test dikerjakan sekali setelah model selection menurut notebook; test yang sama tersimpan di repo sehingga percobaan pengembangan berikutnya tidak lagi blind terhadap developer.

Analisis yang tersedia: scatter actual-vs-prediction dan contoh garis prediksi; node-specific metrics. Belum ada evaluasi residual berdasarkan kuantil PM2.5, cuaca ekstrem, interval kepercayaan, uji lintas lokasi, maupun interval forecast calibration. Confusion matrix dan precision/recall tidak relevan karena bukan klasifikasi.

![Heldout scatter](../../assets/heldout_actual_vs_forecast.png)
*Gambar dari notebook, tidak memisahkan OpenAQ dan CAMS.*
