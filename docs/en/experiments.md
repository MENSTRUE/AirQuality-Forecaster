# Experiments and champion selection

Sources: executed notebook `notebooks/AirQuality_Day45.ipynb`, `reports/run_manifest.json`, `reports/validation_selection.json`, and held-out JSON. Notebook records seed 42, Python 3.13.16, NumPy 2.1.3, Pandas 2.3.3, scikit-learn 1.6.1. Hardware provenance not recorded.

| Candidate | Validation MAE | Validation RMSE |
|---|---:|---:|
| persistence24 | 19.6281 | 27.7334 |
| Ridge | 17.1773 | 23.2317 |
| HistGradientBoosting **selected** | 16.9478 | **23.0462** |

Selection rule: lowest validation RMSE, MAE tie breaker; test not considered in selection. Selected HGB held-out: MAE 15.2581, RMSE 20.4284 versus persistence MAE 16.3358, RMSE 22.8105 (n=11,940). The Ridge held-out test was not reported and must not be invented.

Notebook outputs include `.joblib`, JSON manifests, CSV predictions/per-node results, PNGs and a CRC-checked ZIP. No independent retraining, multi-seed confidence intervals, extreme-pollution benchmark or official public-health validation is demonstrated. Synthetic missingness scenarios R01-R08 were not included as independent training samples in this experiment.
