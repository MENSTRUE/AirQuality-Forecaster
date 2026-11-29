# System architecture and API

React/Vite front end (`frontend/src/main.jsx`) uses `http://127.0.0.1:8000` to call FastAPI (`backend/main.py`). A cached joblib model is loaded from `models/forecast_model.joblib`; metrics are read from `reports/heldout_test_metrics.json`. There is no database, auth, live API provider, WebSocket or external deployment in reviewed sources.

```mermaid
flowchart LR
 Browser[React 5173] -->|GET/POST| FastAPI[FastAPI 8000]
 FastAPI --> Model[joblib HGB]
 FastAPI --> Metrics[heldout_test_metrics.json]
 Model --> FastAPI
 FastAPI --> Browser
```

| Endpoint | Contract |
|---|---|
| GET `/api/v1/health` | `status`, `model_loaded`, horizon; HTTP 200 may still mean model missing |
| GET `/api/v1/stations` | 13 node IDs and source, generic OpenAQ names |
| GET `/api/v1/metrics` | JSON held-out, per-node breakdown and caveats |
| POST `/api/v1/forecast` | station id, UTC hourly origin, 4 nonnegative historical values → one t+24 PM2.5 estimate plus persistence |

Request example (illustrative, **not** sensor measurements):
```powershell
$body = @{ station=6; origin_utc='2026-08-01T00:00:00Z'; pm25_at_origin=38; pm25_24h_before_origin=44; pm25_48h_before_origin=32; pm25_144h_before_origin=41 } | ConvertTo-Json
Invoke-RestMethod http://127.0.0.1:8000/api/v1/forecast -Method Post -ContentType 'application/json' -Body $body
```

Request validators require station in 0–12, historical values 0–2000 µg/m³, timezone-aware and whole-hour UTC origin not in the future. Errors typically 422 (validation), 503 (missing model), 500 (prediction failure). Frontend has three tabs and illustrative sparkline: **not a time series of predicted hourly values**. CORS allows localhost frontend; this is not production authorization.
