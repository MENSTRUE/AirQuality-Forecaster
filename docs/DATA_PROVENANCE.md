# Dataset Provenance

## Source

Greater Jakarta hourly PM2.5 dataset.

Upstream sources documented in the dataset:
- OpenAQ observational measurements
- CAMS atmospheric reanalysis/model products
- ERA5 meteorological reanalysis
- NASA FIRMS fire activity

## Dataset selection

Scenario: JKT_HOURLY_R00

Natural missingness is retained. Artificial missingness
scenarios are not treated as independent training samples.

## Important distinction

OpenAQ provides observational station data.

CAMS provides gridded/model-derived values.

Training and evaluation must preserve this distinction.

## License

The source package documents CC BY 4.0 and upstream
attribution requirements.

The source dataset license is separate from the MIT
software license of this repository.

The full original dataset and its licensing documentation
are not redistributed here.

## Evaluation caveat

Aggregate held-out metrics are dominated by modeled
CAMS nodes. They are not a field-only evaluation.
