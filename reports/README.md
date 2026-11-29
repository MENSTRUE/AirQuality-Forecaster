# Reports — experiment evidence

Authoritative numerical source files:

| File | Purpose |
|---|---|
| `dataset_audit.json` | Scenario, shape, observation coverage, source/node split |
| `forecast_design.json` | Target horizon, feature order, lag requirements, sample counts |
| `validation_selection.json` | Baseline/Ridge/HGB validation and champion rule |
| `heldout_test_metrics.json` | Winner vs persistence on chronological test, per-node metrics/limits |
| `heldout_per_node_metrics.csv` | Tabular per-node diagnostic; only 0,1,6 test nodes |
| `heldout_test_predictions.csv` | Recorded per-example target, prediction, timestamps |
| `inference_metadata.json` | Inference schema, provenance reference, versions |
| `run_manifest.json` | Seed, counts, versions and metric ledger |

Validation uses 25,068 complete examples, test uses 11,940. Aggregate test RMSE 20.4284; baseline 22.8105; 88.64% of test cases CAMS nodes. These files represent **one recorded notebook experiment**, not independent production validation. Do not substitute rounded README values for JSON when auditing; use original values and per-node results. Plots reside in [`../assets/`](../assets/README.md), checkpoint in [`../models/`](../models/README.md). Raw dataset is intentionally excluded from repository.

For future experiments write new versioned run manifests rather than silently overwriting historical evidence. Calculate artifact SHA and record Git commit and Kaggle version, hardware/software versions and data source revisions.
