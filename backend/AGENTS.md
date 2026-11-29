# Backend-specific engineering rules

Follow root [AGENTS](../AGENTS.md). Keep nine-column feature contract synchronized with Kaggle and frontend. Do not load arbitrary user-supplied joblib models. Validate whole-hour UTC timestamps and nonnegative PM2.5 inputs. Do not treat health HTTP 200 as readiness unless body says `model_loaded=true`. Preserve local-only CORS/host unless security review and user explicitly request production deployment. Update backend README, endpoint tests and API docs whenever schema changes. Never claim a manually supplied forecast represents live sensor values.
