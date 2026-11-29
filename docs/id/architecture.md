# Arsitektur dan kontrak API

```mermaid
flowchart TB
 USER[Browser localhost:5173 / React] -->|GET health/stations/metrics, POST forecast| API[FastAPI localhost:8000]
 API -->|joblib.load cache| MODEL[models/forecast_model.joblib]
 API -->|read_json| REPORT[reports/heldout_test_metrics.json]
 API -->|9 fitur, predict| MODEL
 MODEL --> API
 API --> USER
```

- Entry backend: `backend.main:app` (`backend/main.py`); CORS hanya `http://localhost:5173` dan `http://127.0.0.1:5173`; GET/POST; bukan public auth gateway.
- UI: React 19, Vite 6, lucide-react. Satu React `App` dengan state `tab`, `form`, `health`, `stations`, `metrics`, `result`, `error`, `busy`; navigasi tab berbasis state (tidak ada react-router).
- Tidak ada database, akun, data streaming, WebSocket, scheduler, secrets API atau geocoding dalam code base.

## Endpoint
| Method | Path | Hasil |
|---|---|---|
| GET | `/api/v1/health` | status `ok`/`model_missing`/`model_load_error`, informasi horizon |
| GET | `/api/v1/stations` | 13 node sumber, metadata model vs observasional; nama OpenAQ generik |
| GET | `/api/v1/metrics` | ringkasan test dari JSON dan caveats |
| POST | `/api/v1/forecast` | satu prediksi, baseline, selisih, timestamp asal/target |

**POST example (PowerShell):**
```powershell
$body = @{
  station = 6
  origin_utc = '2026-08-01T00:00:00Z'
  pm25_at_origin = 38
  pm25_24h_before_origin = 44
  pm25_48h_before_origin = 32
  pm25_144h_before_origin = 41
} | ConvertTo-Json
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/api/v1/forecast -ContentType 'application/json' -Body $body
```
Angka contoh **hanya demonstrasi request**, bukan PM2.5 pengukuran pada tanggal tersebut. Agar bisa menunjukkan validitas ilmiah, gunakan observasi berizin yang telah disejajarkan.

**Validasi:** `station` bilangan bulat 0..12, empat angka 0..2000, `origin_utc` ber-offset zona waktu, sesuai jam tepat, tidak boleh lebih besar dari waktu sekarang; input gagal umumnya HTTP 422. Model hilang HTTP 503 pada forecast; exception inference HTTP 500. Health dapat mengembalikan HTTP 200 dengan status tubuh `model_missing` atau `model_load_error`.
