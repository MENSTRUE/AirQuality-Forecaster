# Disaster recovery runbook — Atmos

Keep a frozen Git commit (`git rev-parse HEAD`), verified dataset hash, trusted model SHA-256, dependency lockfile, artifacts/metrics, license evidence and tested second backup. A local path does not count as a second backup.

- Repo: `https://github.com/MENSTRUE/AirQuality-Forecaster`.
- Model: `models/forecast_model.joblib`, 445,496 bytes, SHA-256 `bb3b2ff78f92bc32fcb57ea31ffcf8885d92632197bc351a20b951239f1ceb7b` from supplied artifact ZIP.
- Historical archive: `D:\porto\100 day\Environment_Datasets\_Day41_45_downloads\Jakarta_PM25_Observed_2022_2026_data.zip`; external second backup **unknown**.
- Kaggle input: `/kaggle/input/datasets/loliwibu/airquality-forecaster-dataset`.
- Experiment ZIP originally saved as `AirQuality_Day45_Artifacts.zip`; original local run also referenced `Environment_Datasets\Day45_AirQuality_Forecaster\experiment_artifacts`.

**Scenario A: inference restore without retraining.** Clone trusted repo, compare model hash via PowerShell, create Python venv and install backend requirements, install UI using `npm ci`, start API, run smoke test; log versions and result. If hash mismatch, stop immediately; do not load unknown `.joblib`.

**Scenario B: model loss.** Prefer trusted Git blob/commit, then verified local ZIP, then versioned Kaggle output if accessible. Retrain only after exhausting artifacts. Never make up a download URL.

**Scenario C: dataset loss.** Check working disk, independent backup (not yet verified), authorized Kaggle input, then confirmed upstream canonical source/version. Match hashes and R00 layout before training.

**Scenario D: dependency mismatch.** Restore separate venv, ensure scikit-learn 1.6.1 and compatible runtime, compare smoke results. Do not overwrite old checkpoint automatically.

**Validation:** prove clean restore by logging SHA check, HTTP health loaded, successful finite nonnegative prediction and `npm run build`; record dates and all resolved versions. Until tested, recovery status is UNKNOWN.
