# Panduan eksekusi lokal dan kesiapan deployment

**Terbukti ada source startup lokal; bukan deployment cloud publik.**

Windows PowerShell:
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
Terminal backend:
```powershell
& .\.venv\Scripts\python.exe -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```
Terminal frontend:
```powershell
cd frontend
npm run dev
```
Terminal smoke-test:
```powershell
& .\.venv\Scripts\python.exe .\scripts\smoke_test.py
```

`start_all.ps1` membuka dua proses PowerShell dengan execution-policy Bypass (per-process). Untuk deployment publik **JANGAN gunakan** uvicorn `--reload`, CORS hardcoded localhost, input tanpa autentikasi/rate limit, akses raw input tak terbatas, atau model pickle tanpa kontrol supply chain. Perlu HTTPS/reverse proxy, logging yang melindungi PII, threat model, resource limits, health/readiness 503 semantics, CI tests, model license check, domain evaluation, and deployment-specific CORS/config. Tidak ada bukti bahwa semua ini telah selesai.

Frontend menggunakan API hardcoded `http://127.0.0.1:8000`, jadi build default tidak cocok langsung untuk client jarak jauh. Deployment Vercel/Hugging Face/Render/Docker **belum diverifikasi**. `.env.example` berisi `DATASET_ROOT` opsional dan backend tidak memakainya untuk input API saat ini. Jangan buat secret dummy seolah dipakai.
