"""AirQuality Day 45 — evidence-aware local 24-hour PM2.5 API."""
from __future__ import annotations

import json
import math
from datetime import datetime, timedelta, timezone
from functools import lru_cache
from pathlib import Path
from zoneinfo import ZoneInfo

import joblib
import numpy as np
import pandas as pd
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, field_validator

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "models" / "forecast_model.joblib"
METRICS_PATH = ROOT / "reports" / "heldout_test_metrics.json"
MANIFEST_PATH = ROOT / "reports" / "inference_metadata.json"
FEATURES = ["station", "lag24", "lag48", "lag72", "lag168", "hour_sin", "hour_cos", "doy_sin", "doy_cos"]
# Source order is the station order from the audited JKT_HOURLY_R00 nodes.csv.
# Station 0 and 1 are CAMS grid nodes, other source nodes are OpenAQ.
STATIONS = [
    {"id": 0, "name": "Jakarta Jagakarsa — CAMS", "source": "CAMS grid (model-derived)", "test_n": 5292},
    {"id": 1, "name": "Jakarta Kebon Jeruk — CAMS", "source": "CAMS grid (model-derived)", "test_n": 5292},
    *({"id": i, "name": f"OpenAQ node {i} (source index)", "source": "OpenAQ observational", "test_n": 1356 if i == 6 else 0} for i in range(2, 13)),
]

app = FastAPI(title="AirQuality Forecaster — Day 45", version="1.0.0", description="24h-ahead PM2.5 forecast from historical readings (not official air-quality advice).")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"], allow_credentials=False, allow_methods=["GET", "POST"], allow_headers=["Content-Type"])

class ForecastRequest(BaseModel):
    station: int = Field(ge=0, le=12)
    # Origin timestamp refers to latest historical reading available.
    origin_utc: datetime
    pm25_at_origin: float = Field(ge=0, le=2000, description="PM2.5 at origin t-24")
    pm25_24h_before_origin: float = Field(ge=0, le=2000, description="PM2.5 at t-48")
    pm25_48h_before_origin: float = Field(ge=0, le=2000, description="PM2.5 at t-72")
    pm25_144h_before_origin: float = Field(ge=0, le=2000, description="PM2.5 at t-168")

    @field_validator("origin_utc")
    @classmethod
    def must_be_utc_hour(cls, value: datetime) -> datetime:
        if value.tzinfo is None or value.utcoffset() is None:
            raise ValueError("origin_utc must contain a timezone offset (e.g. 2026-08-01T00:00:00Z)")
        value = value.astimezone(timezone.utc)
        if value.minute or value.second or value.microsecond:
            raise ValueError("origin_utc must be aligned to a whole hour")
        if value > datetime.now(timezone.utc):
            raise ValueError("The origin cannot be in the future: real readings only")
        return value

@lru_cache(maxsize=1)
def get_model():
    if not MODEL_PATH.is_file():
        raise FileNotFoundError(f"Missing trained model at {MODEL_PATH}")
    # Only load the trusted local model exported by the user's own Kaggle run.
    return joblib.load(MODEL_PATH)

def read_json(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError):
        return {}

@app.get("/api/v1/health")
def health():
    if not MODEL_PATH.is_file():
        return {"status": "model_missing", "model_loaded": False, "model_path": str(MODEL_PATH), "forecast_horizon_hours": 24}
    try:
        get_model()
        ready = True
        problem = None
    except Exception as exc:
        ready = False
        problem = f"Model could not be loaded: {type(exc).__name__}: {exc}"
    return {"status": "ok" if ready else "model_load_error", "model_loaded": ready, "forecast_horizon_hours": 24, "problem": problem}

@app.get("/api/v1/stations")
def stations():
    return {"stations": STATIONS, "note": "Station names for OpenAQ indices are intentionally generic until the original nodes.csv is attached. Only indices 0, 1, and 6 have observed test metrics."}

@app.get("/api/v1/metrics")
def metrics():
    d = read_json(METRICS_PATH)
    return {"champion": d.get("champion"), "test": d.get("test"), "persistence_test": d.get("persistence24_test"), "test_n": d.get("test_samples"), "per_node": d.get("per_node", {}), "limitations": d.get("limits", []), "source": "Kaggle heldout_test_metrics.json", "note": "Aggregate test results mostly represent CAMS/model nodes, not independent field sensors."}

@app.post("/api/v1/forecast")
def forecast(req: ForecastRequest):
    try:
        model = get_model()
    except Exception as exc:
        raise HTTPException(status_code=503, detail=f"Trained model is unavailable: {type(exc).__name__}") from exc
    target_utc = req.origin_utc + timedelta(hours=24)
    local = target_utc.astimezone(ZoneInfo("Asia/Jakarta"))
    hour = local.hour
    doy = local.timetuple().tm_yday
    row = {
        "station": req.station,
        "lag24": req.pm25_at_origin,
        "lag48": req.pm25_24h_before_origin,
        "lag72": req.pm25_48h_before_origin,
        "lag168": req.pm25_144h_before_origin,
        "hour_sin": math.sin(2 * math.pi * hour / 24),
        "hour_cos": math.cos(2 * math.pi * hour / 24),
        "doy_sin": math.sin(2 * math.pi * doy / 365.25),
        "doy_cos": math.cos(2 * math.pi * doy / 365.25),
    }
    try:
        prediction = float(model.predict(pd.DataFrame([row], columns=FEATURES))[0])
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Inference failed: {type(exc).__name__}: {exc}") from exc
    if not np.isfinite(prediction):
        raise HTTPException(status_code=500, detail="Model returned a non-finite value")
    prediction = max(0.0, prediction)
    baseline = req.pm25_at_origin
    station = STATIONS[req.station]
    return {
        "station": station,
        "origin_utc": req.origin_utc.isoformat(),
        "target_utc": target_utc.isoformat(),
        "target_jakarta": local.isoformat(),
        "horizon_hours": 24,
        "prediction_pm25_ug_m3": round(prediction, 2),
        "baseline_persistence_pm25_ug_m3": round(baseline, 2),
        "difference_from_baseline": round(prediction - baseline, 2),
        "inputs_are_user_supplied": True,
        "data_source_note": "Model trained on mixed OpenAQ observational + CAMS grid data; this is a scenario forecast from user-entered historical readings.",
        "limitations": ["No live sensor integration", "Not an official AQI or health alert", "This is a 24h point forecast, not a time-series of the next 24 hourly values"],
    }
