# Model registry — Day 45

| Key | Value |
|---|---|
| Model ID | ATMOS-D45-HGB-24H |
| File | [`forecast_model.joblib`](forecast_model.joblib) |
| SHA256 | `bb3b2ff78f92bc32fcb57ea31ffcf8885d92632197bc351a20b951239f1ceb7b` (supplied Kaggle ZIP bytes) |
| Size | 445,496 bytes |
| Origin | `notebooks/AirQuality_Day45.ipynb`; trained Kaggle output 2026-11-24 |
| Estimator | HistGradientBoostingRegressor (sklearn 1.6.1) |
| Input | pandas DataFrame n×9 ordered `station,lag24,lag48,lag72,lag168,hour_sin,hour_cos,doy_sin,doy_cos` |
| Output | PM2.5 target t+24, µg/m³, nonnegative at API |
| Evaluation | validation RMSE 23.0462; held-out mixed RMSE 20.4284, n 11,940 |
| Download | `https://github.com/MENSTRUE/AirQuality-Forecaster/raw/main/models/forecast_model.joblib` (hash must match) |
| Backup second site | Unverified |

The class model is regression, **no class mapping** or threshold except nonnegative clamp. It does not use future weather or synthetic labels. Refer to [model card](../docs/id/model_card.md), [evaluation](../docs/id/evaluation.md), [recovery](../docs/id/recovery_runbook.md). **Only deserialize trusted joblib files**. Check `Get-FileHash .\models\forecast_model.joblib -Algorithm SHA256` and Python/sklearn compatibility; do not overwrite checkpoint without hash, reproducibility audit and backups.
