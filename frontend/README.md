# Frontend — Atmos React/Vite

Stack: React 19, React DOM 19, Vite 6, Lucide icons; source `src/main.jsx`, stylesheet `src/style.css`, `index.html`, npm lockfile. Single-page React component with local `tab` state (`forecast`, `performance`, `data`). **No route navigation library, accounts, API key, database, or persistence**.

## UI workflow
- On mount/refresh: fetch `/api/v1/health`, `/api/v1/metrics`, `/api/v1/stations` from hardcoded `http://127.0.0.1:8000`.
- User selects a source node (0–12), an origin UTC full hour, and four historical PM2.5 numbers. The frontend POSTs to `/api/v1/forecast`, shows one t+24 prediction and baseline; handles busy/error/offline states.
- Performance tab shows mixed-source held-out MAE/RMSE and per-node results. Data tab documents provenance and leakage limits.
- The result sparkline is **illustrative only**, not hourly forecast points. No live station data is fetched. Screenshot evidence under `../assets/` is a UI capture, not verified public hosting.

## Setup
From repo root:
```powershell
cd frontend
npm ci
npm run dev
# Or: npm run build; npm run preview
```
`npm ci` follows `package-lock.json`. Default dev `http://127.0.0.1:5173`, preview 4173. API must be available locally at 127.0.0.1:8000. Frontend source hardcodes API URL: remote production deployment **requires a code/config change, not only a hosting click**.

## UX/test boundaries
Manual values can look realistic but still be out-of-distribution; frontend does not independently validate source provenance. Client validation is not a security boundary: backend Pydantic validates. React `useEffect` refreshes API info once and on button; no automated e2e suite was found, only backend smoke test. Verify screenshot, responsive layout, accessibility and browser behavior separately before public launch.

## Troubleshooting
If `API OFFLINE`, check `/api/v1/health` and port; if node data absent, check `/stations`; if build fails, check Node/npm and lockfile; if input rejected, ensure ISO UTC origin and valid numbers. No service worker/offline mode is implemented. See [architecture](../docs/id/architecture.md).
