# Scripts — Windows developer workflow

| File | Function |
|---|---|
| [`start_backend.ps1`](start_backend.ps1) | Start project `.venv` uvicorn on 127.0.0.1:8000 with dev reload |
| [`start_frontend.ps1`](start_frontend.ps1) | Start `npm.cmd run dev` in frontend on 127.0.0.1:5173 |
| [`start_all.ps1`](start_all.ps1) | Spawn two PowerShell windows for backend/UI; local development only |
| [`smoke_test.py`](smoke_test.py) | Check health, 13 stations, test_n=11940, one request to trained model |
| [`requirements.txt`](requirements.txt) | Notebook-style Python dependencies; **backend uses `backend/requirements.txt`** |

**Sequence:** install backend venv and frontend `npm ci`; start backend, ensure model loads; start frontend, then smoke test separately. Running smoke test before API starts produces `WinError 10061`. Script checks that result is finite/nonnegative (does not validate accuracy on real observations). For secure environments avoid execution-policy changes machine-wide; inspect shell scripts before running. These scripts are not production deployment automation.
