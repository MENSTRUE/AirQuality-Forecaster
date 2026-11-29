# Limitations and claim boundaries

Allowed statement: a research prototype performs one 24-hour-ahead PM2.5 point estimate from manually entered historical readings; held-out mixed-source RMSE 20.4284 µg/m³ versus persistence 22.8105. It is **not** 13 independent field stations, live AQI, health advice, 24 hourly forecasts, calibrated certainty or validated public deployment.

88.64% of held-out cases come from two CAMS modeled grid nodes. An OpenAQ test subset has 1,356 cases from node 6; other stations lack independently evaluated future coverage. Missing-data complete-case filtering can bias results. External site/out-of-time validation, extreme-event residual checks and calibrated uncertainty are absent. Data rights and exact canonical source revision remain to be checked.

Manual input may be unrelated to the training distribution even if within 0..2000 numeric bounds. Backend lacks auth/rate limits; deserializing untrusted joblib is dangerous. A Py3.13 Kaggle model used from Py3.11 local environment requires compatibility verification. Training another model on test-observed data would invalidate blind-test interpretation.

Roadmap: P0 verified backup/checksum/clean restore and source license; P1 independent OpenAQ field test, input provenance and quality gates; P2 only if requested, real licensed data provider, interval estimates, secure public service.
