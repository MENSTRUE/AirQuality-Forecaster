# AirQuality Forecaster

**Day 45 / 100 Days of Projects**

A machine learning project for forecasting PM2.5 concentrations
24 hours ahead using historical air quality time-series data
from the Greater Jakarta region.

## Problem

Changes in air quality can affect decisions about outdoor
activities and facility operations.

This project investigates whether statistical and machine
learning models can improve upon a seasonal persistence
forecast for the next 24 hours.

## Dataset

The source is the Greater Jakarta hourly PM2.5 dataset,
covering August 2022 to August 2026.

The original R00 scenario contains:

- 11 OpenAQ observational station nodes
- 2 CAMS model/grid nodes
- Hourly PM2.5 values
- Natural missing observations
- Chronological train/validation/test boundaries

The source combines observations and model-derived data.
They must not be represented as 13 independent physical sensors.

Raw datasets are not included in this repository.

## Forecasting Task

Predict PM2.5 at time t using only information available
at or before the forecast origin, t - 24 hours.

Features:
- Historical PM2.5 lag values
- Station/node identifier
- Calendar features

No future observed PM2.5 values or future measured weather
are used as model inputs.

## Models

- Seasonal persistence (24 hours)
- Ridge Regression
- HistGradientBoostingRegressor

The champion is selected using validation RMSE.

## Results

Selected model: HistGradientBoostingRegressor

| Metric | Model | Persistence |
|---|---:|---:|
| Test MAE (ug/m3) | 15.26 | 16.34 |
| Test RMSE (ug/m3) | 20.43 | 22.81 |

Held-out test examples: 11,940.

Important: The reported aggregate test metrics are dominated
by two CAMS model/grid nodes. They must not be described as
independent field-sensor forecasting accuracy.

The observational OpenAQ test subset is limited.

## Project Structure

- notebooks/ - Kaggle notebook source
- models/ - Exported trained model
- reports/ - Evaluation and experiment metadata
- assets/ - Charts and visualizations
- backend/ - Reserved for API implementation
- frontend/ - Reserved for the user interface
- docs/ - Data provenance and project documentation
- scripts/ - Utility and reproducibility scripts

## Limitations

- Mixed observational and modeled source data
- Missing PM2.5 observations
- Incomplete observational station coverage in test
- No external field validation
- No future weather forecasts used
- Not an official public-health prediction service

## Reproducibility

The original training experiment was performed in Kaggle.

Review reports/run_manifest.json and
reports/inference_metadata.json for the recorded experiment
configuration and inference contract.

## Data and Licensing

Source data rights belong to their respective providers.
See docs/DATA_PROVENANCE.md.

The MIT License in this repository applies to the original
project source code, not the third-party datasets.

## Author

MENSTRUE

GitHub: https://github.com/MENSTRUE

## License

MIT License - project code only.
