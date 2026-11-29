# Repository audit and evidence/claim matrix

Snapshot: 29 November 2026, `main` branch via GitHub connector. Exact 40-character commit SHA must be captured by `git rev-parse HEAD` for future freezing; it is not assumed here.

| Claim | Evidence | Status / risk |
|---|---|---|
| Four API endpoints implemented | `backend/main.py` | Implemented; clean machine test pending |
| React forecasting / metrics / method tabs | `frontend/src/main.jsx` | Implemented; input is manual |
| Trained HGB model and serialized checkpoint | `models/forecast_model.joblib`, `validation_selection.json` | Available; sklearn version portability risk |
| Held-out RMSE 20.4284 | `heldout_test_metrics.json` | Internal test; 88.64% modeled CAMS samples |
| 13 independent physical sensors | `dataset_audit.json` | **False**: 11 observational OpenAQ + 2 CAMS grids |
| Public deployment / live data | Frontend and backend source | Unverified / not implemented |
| Off-device backup, dataset SHA and clean restore | No inventory evidence | Unknown |

Documentation conflicts: old README describes API/UI as reserved, while implemented; old `docs/DATASET_REGISTRY.md` says BLOCKED from pre-training stage; R00 Kaggle has executed, but **data source/legal attribution is not fully verified**. OpenAQ labels in UI are generic until actual `nodes.csv` is attached; frontend sparkline is explicitly illustrative. Notebook logs Python 3.13.16, local installer uses Python 3.11. Script smoke-test exists, yet clean restore and second independent training execution have no evidence. Security/cloud production claims are prohibited.

Audited: repository tree, main README, AGENTS, license, config, backend entrypoint and requirements, React source/package, PowerShell launchers, smoke-test, saved notebook, JSON/CSV metrics, image inventory and model from provided ZIP. Raw dataset and off-device backups have not been directly inspected. Follow [quality gate](quality_gate.md).
