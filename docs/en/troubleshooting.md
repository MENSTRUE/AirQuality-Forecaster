# Troubleshooting

| Symptom | Cause and response |
|---|---|
| `WinError 10061` during smoke test | Backend is not running; start uvicorn before executing smoke test in another terminal |
| Pip cancelled | Resume `pip install -r backend/requirements.txt` with the same venv; check `pip check` |
| Model loading error | Check file path, SHA-256 and sklearn 1.6.1; never use an unknown checkpoint |
| API 422 | Origin requires timezone offset and whole UTC hour; numeric values must be within 0–2000 and station 0–12 |
| UI offline | Query `/api/v1/health`; front end hardcodes 127.0.0.1:8000 |
| npm failure | Confirm Node/npm version and `frontend/package-lock.json`; use `npm ci`, do not silently regenerate lockfile |
| Different prediction | Check source station index, calendar timezone Asia/Jakarta, four lags, feature order and model hash |
| Missing Kaggle R00 | Check recorded input slug and `JKT_HOURLY_R00` hierarchy; never switch to R01–R08 silently |
| PowerShell unsigned script | Inspect source; optionally run in a separate process with `-ExecutionPolicy Bypass`, not permanent machine change |

No clean-room test logs are currently in the repository; follow [recovery runbook](recovery_runbook.md) to collect them.
