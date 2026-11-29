# Evaluation

Evaluation unit is a fully observed target+lag example, not an independent sensor. The notebook chooses a winner on **validation RMSE**, then evaluates held-out chronological test once.

| Metric (µg/m³) | HGB validation | Persistence validation | HGB held-out | Persistence held-out |
|---|---:|---:|---:|---:|
| MAE | 16.9478 | 19.6281 | 15.2581 | 16.3358 |
| RMSE | 23.0462 | 27.7334 | 20.4284 | 22.8105 |

Test per node:
| ID | Source | Test n | HGB MAE | HGB RMSE | Persistence RMSE |
|---|---|---:|---:|---:|---:|
| 0 | CAMS grid | 5,292 | 17.2602 | 23.1342 | 25.4978 |
| 1 | CAMS grid | 5,292 | 13.1368 | 17.5332 | 19.4838 |
| 6 | OpenAQ | 1,356 | 15.7232 | 19.6523 | 23.7233 |

88.64% of test examples are CAMS values. The overall score cannot support a 13-independent-monitor performance claim. Only complete observations enter metrics (selection bias). Site-disjoint external test, residual by high pollution, and calibrated uncertainty are unavailable. Precision/recall, classes and confusion matrices do not apply to this regression task.

![Original held-out scatter](../../assets/heldout_actual_vs_forecast.png)
*Mixed-source held-out plot; not exclusively measured OpenAQ data.*
