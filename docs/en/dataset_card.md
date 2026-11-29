# Dataset card — Greater Jakarta Hourly PM2.5 / R00

| Property | Evidence |
|---|---|
| Package | Greater Jakarta PM2.5/TALON, attributed in source README to Alfan Presekal, Universitas Indonesia |
| Base inputs | OpenAQ observational readings (11 nodes); CAMS gridded/model values (2 nodes); context sourced from ERA5/NASA FIRMS in package |
| Candidate record | https://zenodo.org/records/22184702 — canonical publisher/version **not confirmed** |
| Kaggle Input used in notebook | `/kaggle/input/datasets/loliwibu/airquality-forecaster-dataset` |
| Scenario | R00 natural; artificial missingness scenarios excluded from this run |
| Period | 2022-08-04 through 2026-08-12, hourly UTC |
| Matrix | 13 nodes × 35,280 timestamps, 145,849 available entries (31.80%) |
| Target / unit | Continuous PM2.5 (µg/m³), available `X_obs & obs_mask`; not a class label |
| Supervised examples | 88,538 train / 25,068 validation / 11,940 test after complete-target-and-lag filtering |
| Packaged license | Dataset README says CC BY 4.0 with upstream attribution; legal redistribution rights not fully independently checked |
| Raw ZIP SHA-256, source revision, independent backup | Unverified |

Historical local archive: `D:\porto\100 day\Environment_Datasets\_Day41_45_downloads\Jakarta_PM25_Observed_2022_2026_data.zip`; prepared upload ZIP under `...\Day45_AirQuality_Forecaster\Day45_Jakarta_PM25_OpenAQ_Observed_Kaggle.zip`; Kaggle notebook nevertheless ran on recorded `loliwibu/airquality-forecaster-dataset` hierarchy, which should not silently be relabeled as the later prepared dataset.

Train/validation/test target indices: `[0,24696)`, `[24696,29988)`, `[29988,35280)`. Only target and 24/48/72/168 hour historical lags that are finite enter supervised evaluation. Source/site independence and cross-source duplicate absence have not been established. Test coverage is dominated by CAMS. No future weather features or `X_true` are used. Data cannot be recovered from trained checkpoint.

**Recovery precedence:** local archive with hash → independently verified second backup → authorized Kaggle input → canonical publisher after license/version verification. Record hash, retrieval date, archive version, license attribution, and backup device; do not commit raw dataset to GitHub.
