# Notebooks — training and recorded Kaggle run

`AirQuality_Day45.ipynb` (REVISED V2) is the actual executed notebook tracked in Git. It reads Kaggle dataset `/kaggle/input/datasets/loliwibu/airquality-forecaster-dataset`, searches `JKT_HOURLY_R00/data.npz` with `meta.json` and `nodes.csv`, and uses natural R00 only.

**Run order:** setup (seed=42) → source audit → plots and missingness → 24h forecasting rows → persistence/Ridge/HGB validation → frozen champion test → plots/per-node breakdown → export `.joblib`, JSON/CSV/PNG and ZIP integrity check → acceptance. The notebook contains original outputs, but a clean independent rerun is not demonstrated.

Source split `[0,24696)` train, `[24696,29988)` val, `[29988,35280)` test by target timestamp. Valid examples 88,538/25,068/11,940 after checking all four lag values and target. No `X_true` future leakage; calendar features known in advance. Python 3.13.16, NumPy 2.1.3, Pandas 2.3.3, sklearn 1.6.1 observed.

**To rerun:** recover approved dataset R00, attach in Kaggle, check exact input path or adjust root with documented diff, run cells in order, verify winner and manifest, save version, download ZIP and verify checksums. Do not silently substitute a different dataset or random-split. See [reproducibility](../docs/id/reproducibility.md) and [dataset card](../docs/id/dataset_card.md).
