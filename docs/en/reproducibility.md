# Reproducibility: without versus with retraining

**Path A: inference without retraining.** Clone GitHub repo at frozen commit, check checkpoint SHA-256 against model card, install Python 3.11 venv and backend requirements, run uvicorn at 127.0.0.1:8000, run `python scripts/smoke_test.py` from second terminal. Install UI via `npm ci` using package-lock, then `npm run build` and `npm run dev`. Record Python/sklearn/Node versions and smoke-test output.

**Path B: retraining.** Recover licensed R00 data (local → independent backup → authorized Kaggle Input → confirmed publisher). Check archive hash and hierarchy (`data.npz`, `nodes.csv`, `meta.json`), then execute `notebooks/AirQuality_Day45.ipynb` with the recorded seed and chronological split. Kaggle original ROOT is `/kaggle/input/datasets/loliwibu/airquality-forecaster-dataset`; update path if changed and log code diff. Validate outputs, model hash, prediction file, and held-out metrics before replacing checkpoint.

Notebook runtime was Python 3.13.16; prior local run used Python 3.11. Dependency/OS portability is **not certified**. Dataset SHA, independent backup, second training run and clean-room reconstruction have not been verified. Beware pickle execution on loading untrusted `.joblib`.
