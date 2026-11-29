# Backend — FastAPI / inference engine

Implementation: [`main.py`](main.py); dependencies in [`requirements.txt`](requirements.txt). No database, scheduler, API key, streaming, or authentication exists. FastAPI is started from repository root using `python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000`. Script [`../scripts/start_backend.ps1`](../scripts/start_backend.ps1) uses project `.venv` and development `--reload`.

## API
| Method | Path | Meaning |
|---|---|---|
| GET | `/api/v1/health` | Try load checkpoint (status in JSON body; may be HTTP 200 even if model unavailable) |
| GET | `/api/v1/stations` | Source-index and CAMS vs OpenAQ metadata; generic OpenAQ labels until original metadata attached |
| GET | `/api/v1/metrics` | Reads `reports/heldout_test_metrics.json`, with limitations |
| POST | `/api/v1/forecast` | One PM2.5 target at origin+24 hours |

### Request schema (Pydantic)
`station` integer 0..12, timezone-aware and full-hour `origin_utc` no later than current UTC, `pm25_at_origin`, `pm25_24h_before_origin`, `pm25_48h_before_origin`, `pm25_144h_before_origin` each float 0..2000. See [architecture contract](../docs/id/architecture.md) for exact JSON example. Station 0–1 are modeled CAMS, other node IDs correspond to OpenAQ **source indices**, not independently verified display names.

### Processing
Load trusted `models/forecast_model.joblib` once with `@lru_cache`; compute target time and Asia/Jakarta calendar sin/cos; construct DataFrame of 9 features in trained order, call `.predict`, require finite result, clamp minimum 0.0; return point prediction, lag24 persistence, delta, timestamps, limitations. **No live source validation**: readings are user-provided. Missing model gives forecast 503; inference error 500; invalid request 422.

### Installation/testing
Windows: `py -3.11 -m venv .venv`; `& .\.venv\Scripts\python.exe -m pip install -r .\backend\requirements.txt`; run uvicorn in terminal A; `& .\.venv\Scripts\python.exe .\scripts\smoke_test.py` in B. `scikit-learn==1.6.1`, NumPy 2.1.3, Pandas 2.3.3 pinned, while fastapi/pydantic/uvicorn and joblib use ranges. Exact Python 3.11 ↔ Kaggle 3.13 runtime portability has not been cleanly proven.

### Security and troubleshooting
CORS only localhost frontend; no TLS/auth/rate limit/production logging. Keep bound 127.0.0.1. Never load untrusted joblib. Check model SHA and versions before startup; inspect `/api/v1/health` body (not HTTP code alone). For WinError10061, start backend before smoke test. See [recovery](../docs/id/recovery_runbook.md).
