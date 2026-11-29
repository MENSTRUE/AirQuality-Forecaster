"""Run from project root: python scripts/smoke_test.py"""
import json
import urllib.request
from datetime import datetime, timezone, timedelta

BASE = 'http://127.0.0.1:8000'

def get(path):
    return json.load(urllib.request.urlopen(BASE + path, timeout=10))

health = get('/api/v1/health')
assert health['status'] == 'ok', health
print('[PASS] health', health)
metrics = get('/api/v1/metrics')
assert metrics['test_n'] == 11940, metrics
print('[PASS] metrics', metrics['test'])
stations = get('/api/v1/stations')
assert len(stations['stations']) == 13
print('[PASS] stations', len(stations['stations']))
origin = (datetime.now(timezone.utc) - timedelta(hours=48)).replace(minute=0,second=0,microsecond=0)
body = dict(station=6,origin_utc=origin.isoformat(),pm25_at_origin=38,pm25_24h_before_origin=44,pm25_48h_before_origin=32,pm25_144h_before_origin=41)
req = urllib.request.Request(BASE+'/api/v1/forecast',data=json.dumps(body).encode(),headers={'Content-Type':'application/json'},method='POST')
with urllib.request.urlopen(req,timeout=15) as r:
    response=json.load(r)
assert response['prediction_pm25_ug_m3'] >= 0
assert response['baseline_persistence_pm25_ug_m3'] == 38
print('[PASS] real model prediction',response['prediction_pm25_ug_m3'],'ug/m3')
