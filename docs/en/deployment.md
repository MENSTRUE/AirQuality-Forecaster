# Local deployment and production readiness

Windows PowerShell setup:
```powershell
git clone https://github.com/MENSTRUE/AirQuality-Forecaster.git
cd AirQuality-Forecaster
py -3.11 -m venv .venv
& .\.venv\Scripts\python.exe -m pip install -r .\backend\requirements.txt
cd frontend
npm ci
npm run build
cd ..
```
Run `& .\.venv\Scripts\python.exe -m uvicorn backend.main:app --host 127.0.0.1 --port 8000` in terminal A, `cd frontend; npm run dev` in B, smoke test in C. Local URLs are 127.0.0.1:8000 and :5173.

**Not production-ready:** frontend hardcodes localhost API URL; backend has no auth/rate limits/TLS, no deployment-specific CORS, no safe public load limits or CI/security evidence. `--reload` start script is for development. Public deployment requires security, privacy, third-party license, observational external validation, logging and model governance reviews. No cloud provider/deployment URL is verified.
