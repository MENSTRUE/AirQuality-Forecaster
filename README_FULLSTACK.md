# Atmos — Day 45 Full-stack application

FastAPI backend + React/Vite frontend connected to the **actual** saved Day 45 HistGradientBoosting model (`models/forecast_model.joblib`). No live OpenAQ API, no credentials, no fabricated sensor inputs.

## Windows quick start

Run `INSTALL_DAY45_FULLSTACK.ps1` from PowerShell with its current-session ExecutionPolicy approved if necessary. It installs frontend/backend files into `D:\porto\100 day\day 45` and preserves the existing artifacts. Then run the `scripts\start_backend.ps1` in one PowerShell terminal and `scripts\start_frontend.ps1` in another. Or use `scripts\start_all.ps1` to open two terminal windows.

Frontend http://127.0.0.1:5173 ; API http://127.0.0.1:8000/docs . Requires Node 20+ and Python 3.10+ (Python 3.13 preferred because the Kaggle model was saved on 3.13.16). The virtualenv locks scikit-learn==1.6.1; prefer matching original training environment for model reproducibility.

## Actual inference contract

A 24-hour ahead **point** forecast of PM2.5 at target time `t`, with forecast origin `t-24h`. Four input readings correspond to target time offsets 24, 48, 72 and 168 hours (so origin, origin−24h, origin−48h, origin−144h). Calendar features computed from target date in Asia/Jakarta. No future weather or target measurements are used. Inputs are entered manually.

## Scientific caveat

Saved model was evaluated on mixed CAMS grid and OpenAQ observational nodes. Held-out metric dominated by CAMS (10,584 of 11,940 samples). Predictions for other stations lack test coverage. Neither forecast nor UI is official air-quality or public-health advice. Input stations 2–12 are identified by source index rather than unverified location names.

## Check

After backend starts: `python scripts\smoke_test.py`. Smoke test checks health, model, metrics, and real prediction.

Dataset stays under `Environment_Datasets`. The MIT license applies only to original code, not upstream source dataset, third-party dependencies or downloaded fonts.
