# Model card — ATMOS-D45-HGB-24H

- **Task:** one-point 24-hour ahead PM2.5 regression, µg/m³; nonnegative postprocessing.
- **Estimator:** scikit-learn `HistGradientBoostingRegressor`; 180 iterations, 20 max leaf nodes, 0.055 learning rate, L2 regularization 5, seed 42.
- **Input:** pandas DataFrame `(n,9)` with ordered `station, lag24, lag48, lag72, lag168, hour_sin, hour_cos, doy_sin, doy_cos`; 0..12 stations, four historical values, Jakarta time-of-target calendar encodings.
- **Forecast origin:** target minus 24 hours; backend expects timezone-aware hourly UTC origin, then uses origin/origin−24/origin−48/origin−144h values.
- **Data:** R00, mixed OpenAQ observational + CAMS modeled; no independent site test.
- **Notebook runtime:** Python 3.13.16, sklearn 1.6.1; Python 3.11 local compatibility must be tested on a clean environment.
- **Checkpoint:** `models/forecast_model.joblib`, 445,496 bytes, SHA-256 `bb3b2ff78f92bc32fcb57ea31ffcf8885d92632197bc351a20b951239f1ceb7b` (computed from original user-provided Kaggle artifact ZIP).
- **Download:** `https://github.com/MENSTRUE/AirQuality-Forecaster/raw/main/models/forecast_model.joblib`; verify file hash before use; use `git clone` as preferred source.
- **Validation:** MAE 16.9478 / RMSE 23.0462; **held-out:** MAE 15.2581 / RMSE 20.4284, 11,940 examples.
- **Physical observation only:** node 6, n=1,356, RMSE 19.6523. Two CAMS nodes account for 88.64% of overall held-out examples.
- **Rights:** MIT applies to original code; external dataset/model redistribution rights require checking upstream licensing.

Intended for research demos and analysis; **not** live pollution forecasting, official AQI, safety-critical alerts or independently field-validated Jakarta forecasts. Invalid origins (future/unaligned/no timezone), missing checkpoint, incompatible sklearn, out-of-domain readings, and wrong station mapping are known failure modes. Forecasts are single values, not the following 24 hourly points. No calibrated confidence interval exists.

Recovery without retraining: clone trusted repository, verify SHA-256 with PowerShell `Get-FileHash`, create Python 3.11 environment, install backend requirements, start uvicorn localhost, run `scripts/smoke_test.py` in second terminal. Never deserialize an untrusted joblib/pickle. Clean-room recovery is not yet certified.
